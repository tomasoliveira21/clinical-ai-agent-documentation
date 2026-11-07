"""Rebuild the authored, two-voice synthetic consultation on macOS (no API).
Use the local PoC venv containing imageio-ffmpeg. Changes to system voices/ffmpeg may change audio bytes.
"""
import argparse, hashlib, json, subprocess, tempfile, wave
from datetime import date
from pathlib import Path
import imageio_ffmpeg


def run(command):subprocess.run(command,check=True,capture_output=True,timeout=180)
def read_pcm(path):
    with wave.open(str(path),'rb') as w:
        assert (w.getnchannels(),w.getframerate(),w.getsampwidth())==(1,16000,2)
        return w.readframes(w.getnframes())
def write_pcm(path,data):
    with wave.open(str(path),'wb') as w:w.setparams((1,2,16000,0,'NONE','not compressed'));w.writeframes(data)


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--dialogue',type=Path,default=Path(__file__).with_name('dialogue.json'));parser.add_argument('--output-dir',type=Path,default=Path(__file__).parent);args=parser.parse_args()
    doc=json.loads(args.dialogue.read_text());dest=args.output_dir;dest.mkdir(parents=True,exist_ok=True)
    executable=imageio_ffmpeg.get_ffmpeg_exe();voices={'médico':{'voice':'Joana','pitch':1.04},'doente':{'voice':'Joana','pitch':0.86}}
    target=float(doc['target_duration_seconds']);timeline=[];all_pcm=bytearray();sample_rate=16000
    with tempfile.TemporaryDirectory(prefix='consultation-tts-') as folder:
        temp=Path(folder)
        for i,turn in enumerate(doc['turns'],1):
            text=temp/'speech.txt';aiff=temp/'turn.aiff';wav=temp/'turn.wav';text.write_text(turn['text'])
            settings=voices[turn['speaker']]
            run(['/usr/bin/say','-v',settings['voice'],'-r','155','-f',str(text),'-o',str(aiff)])
            pitch=settings['pitch'];filters=f'asetrate=24000*{pitch},aresample=16000,atempo={1/pitch},highpass=f=70,alimiter=limit=0.9'
            # Normalize input sample rate before pitch processing; mono speech remains at 16 kHz.
            run([executable,'-v','error','-i',str(aiff),'-af',f'aresample=24000,{filters}','-ac','1','-ar','16000','-c:a','pcm_s16le','-y',str(wav)])
            pcm=read_pcm(wav);start=len(all_pcm)/(2*sample_rate);all_pcm.extend(pcm);end=len(all_pcm)/(2*sample_rate)
            timeline.append({**turn,'start_seconds_unscaled':start,'end_seconds_unscaled':end})
            gap=2.8 if turn['chapter']=='avaliacao' and turn['speaker']=='médico' else 0.7
            if i<len(doc['turns']):all_pcm.extend(bytes(round(gap*sample_rate)*2))
            if i%8==0 or i==len(doc['turns']):print(f'{i}/{len(doc["turns"])} turns synthesized',flush=True)
        unscaled=len(all_pcm)/(2*sample_rate);tempo=unscaled/target
        if not 0.75<=tempo<=1.3:raise ValueError(f'Tempo correction {tempo:.3f} would be unnatural; revise the dialogue length.')
        raw=temp/'joined.wav';adjusted=temp/'adjusted.wav';write_pcm(raw,all_pcm)
        run([executable,'-v','error','-i',str(raw),'-af',f'atempo={tempo},loudnorm=I=-18:TP=-2:LRA=7','-ar','16000','-ac','1','-c:a','pcm_s16le','-y',str(adjusted)])
        pcm=read_pcm(adjusted);target_bytes=round(target*sample_rate)*2
        # Resampler rounding only: trim/pad a few milliseconds, never add minutes of silence.
        if abs(len(pcm)-target_bytes)>sample_rate*2:raise ValueError('Unexpected tempo rounding larger than one second.')
        pcm=(pcm+bytes(max(0,target_bytes-len(pcm))))[:target_bytes];write_pcm(adjusted,pcm)
        output=dest/'consulta-v01-10min-pt-pt.mp3'
        run([executable,'-v','error','-i',str(adjusted),'-c:a','libmp3lame','-b:a','64k','-metadata','title=Consulta fictícia V01 — 10 minutos','-metadata','artist=Vozes sintéticas; demonstração académica','-y',str(output)])
        for turn in timeline:
            turn['start_seconds']=round(turn.pop('start_seconds_unscaled')/tempo,3);turn['end_seconds']=round(turn.pop('end_seconds_unscaled')/tempo,3)
        (dest/'timeline.json').write_text(json.dumps({'duration_seconds':target,'timing_method':'Authored synthesis boundaries after global tempo scaling; not ASR or automatic diarization.','turns':timeline},ensure_ascii=False,indent=2)+'\n')
        def stamp(s):return f'{int(s)//60:02}:{int(s)%60:02}'
        lines=['# Guião da consulta sintética V01 — 10 minutos','','Diálogo de autoria em PT-PT para desenvolvimento; não é uma consulta real.','','Os tempos são fronteiras da síntese, não uma estimativa automática dos intervenientes.','']
        for turn in timeline:lines.extend([f'**{stamp(turn["start_seconds"])}–{stamp(turn["end_seconds"])} · {turn["speaker"].capitalize()} · {turn["id"]}**','',turn['text'],''])
        (dest/'guiao.md').write_text('\n'.join(lines)+'\n')
        metadata={'generated_on':date.today().isoformat(),'file':output.name,'sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'bytes':output.stat().st_size,'duration_seconds_pcm':target,'format':'MP3, mono, 16 kHz, 64 kbps','turn_count':len(timeline),'word_count':sum(len(t['text'].split()) for t in timeline),'synthetic':True,'language':'pt-PT','engine':'macOS say, Joana, 155 words/min; ffmpeg pitch/tempo and loudness processing','voices':voices,'unscaled_duration_seconds':round(unscaled,3),'global_tempo_factor':round(tempo,6),'voice_note':'Two distinct synthetic timbres derived from the installed Joana pt-PT voice, not two human speakers or voice clones.','clinical_scope':doc['provenance'],'reproduction_note':'The supplied MP3 is the fixed test input. Regeneration requires the same system voice; bytes may differ across macOS/ffmpeg versions.'}
        (dest/'manifest.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n');print(json.dumps(metadata,ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':main()
