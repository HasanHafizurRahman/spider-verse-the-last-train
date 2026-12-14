set -e
"${VIDEO_PYTHON:-python3}" portrait.py
ffmpeg -y -loglevel error -i portrait.png -q:v 1 -pix_fmt yuvj444p -frames:v 1 The_Last_Train_Two_Beats_Cover.jpg
