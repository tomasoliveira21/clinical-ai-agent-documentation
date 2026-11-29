"""Explicit download step; inference uses local paths only. Apple Silicon, Python3.12+."""
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path

MODELS = {'whisper-small': 'mlx-community/whisper-small-mlx',
          'whisper-large-v3-turbo': 'mlx-community/whisper-large-v3-turbo',
          'clinical-filter-7b': 'mlx-community/Qwen2.5-7B-Instruct-4bit'}

if __name__ == '__main__':
    from huggingface_hub import HfApi, snapshot_download
    parser=argparse.ArgumentParser(description=__doc__)
    root=Path(__file__).resolve().parent
    parser.add_argument('--model-dir',type=Path,default=root/'source-cache/models')
    parser.add_argument('--manifest',type=Path,default=root/'data/local-models.json')
    args=parser.parse_args();manifest={'runtime':'MLX on Apple Silicon','downloaded_on':date.today().isoformat(),'models':{}}
    existing=json.loads(args.manifest.read_text()) if args.manifest.exists() else {}
    for key,repo in MODELS.items():
        prior=existing.get('models',{}).get(key,{})
        revision=prior.get('revision') if prior.get('repo_id')==repo else None
        if not revision:revision=HfApi().model_info(repo).sha
        target=args.model_dir/key
        snapshot_download(repo_id=repo,revision=revision,local_dir=target,ignore_patterns=['*.md','.gitattributes'])
        files={str(p.relative_to(target)):p.stat().st_size for p in target.rglob('*') if p.is_file() and '.cache' not in p.parts}
        manifest['models'][key]={'repo_id':repo,'revision':revision,'folder':key,'files':files}
        weights=next((target/n for n in ('weights.safetensors','weights.npz','model.safetensors') if (target/n).exists()))
        digest=sha256()
        with weights.open('rb') as stream:
            for block in iter(lambda:stream.read(8*1024*1024),b''):digest.update(block)
        if prior.get('weights_sha256') and digest.hexdigest()!=prior['weights_sha256']:raise ValueError('Model weights checksum mismatch: '+key)
        manifest['models'][key]['weights_sha256']=digest.hexdigest()
        print(key,revision,sum(files.values()),flush=True)
    args.manifest.parent.mkdir(parents=True,exist_ok=True)
    args.manifest.write_text(json.dumps(manifest,indent=2)+'\n')
