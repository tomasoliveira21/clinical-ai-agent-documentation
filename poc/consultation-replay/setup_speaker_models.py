"""Download and verify the ONNX assets used by local speaker diarization."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import tarfile
from urllib.request import urlopen

from speaker_diarization import CAMPLUS

ROOT = Path(__file__).resolve().parent
RELEASES = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/'
ASSETS = {
    'speaker-segmentation.onnx': (
        'speaker-segmentation-models/sherpa-onnx-pyannote-segmentation-3-0.tar.bz2',
        'sherpa-onnx-pyannote-segmentation-3-0/model.onnx',
        '220ad67ca923bef2fa91f2390c786097bf305bceb5e261d4af67b38e938e1079',
    ),
    CAMPLUS: (
        'speaker-recongition-models/3dspeaker_speech_campplus_sv_zh_en_16k-common_advanced.onnx',
        None,
        '53cab20ba8f2eb2f6e2d89ecc18e88ef3222169b61b4419cbc13666744a4574b',
    ),
}


def install(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name, (source, member, digest) in ASSETS.items():
        path = folder / name
        if path.is_file() and sha256(path.read_bytes()).hexdigest() == digest:
            continue
        with urlopen(RELEASES + source, timeout=90) as response:
            contents = response.read()
        if member:
            with tarfile.open(fileobj=BytesIO(contents), mode='r:bz2') as archive:
                contents = archive.extractfile(member).read()
        if sha256(contents).hexdigest() != digest:
            raise ValueError('Checksum inválido: ' + name)
        temporary = path.with_suffix('.part')
        temporary.write_bytes(contents)
        temporary.replace(path)


if __name__ == '__main__':
    install(ROOT / 'source-cache' / 'models')
