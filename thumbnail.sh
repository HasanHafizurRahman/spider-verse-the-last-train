set -e
"${VIDEO_PYTHON:-python3}" cover.py
ffmpeg -y -loglevel error -i opening.png -q:v 1 -pix_fmt yuvj444p -frames:v 1 The_Last_Train_Full_Cast_Cover.jpg
