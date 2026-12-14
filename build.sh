#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export VIDEO_PYTHON=${VIDEO_PYTHON:-python3}
export SOUND_PYTHON=${SOUND_PYTHON:-python3}
export OPENBLAS_NUM_THREADS=1
mkdir -p still segments audio
bash compile
if [ ! -s bench.png ] || [ "${REBUILD_BENCH:-0}" = "1" ]; then
 blender --background --factory-startup --python-exit-code 1 -P carriage.py
fi
"$SOUND_PYTHON" voices.py
"$SOUND_PYTHON" effects.py
"$SOUND_PYTHON" captions.py
bash art.sh
bash thumbnail.sh
bash portrait.sh
for w in vocal dialogue effects; do ffmpeg -loglevel error -y -i "$w.wav" -sample_fmt s32 -c:a flac "audio/$w.flac"; done
"$VIDEO_PYTHON" render.py 1920 0 87
bash master.sh
"$SOUND_PYTHON" trailer.py
"$SOUND_PYTHON" remix.py
"$VIDEO_PYTHON" vertical.py all
bash socials.sh
