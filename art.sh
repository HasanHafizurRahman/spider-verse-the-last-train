set -e
"${VIDEO_PYTHON:-python3}" keyart.py
for pair in 'key Cover' 'cast Cast'; do
 set -- $pair
 ffmpeg -y -v error -i "$1.png" -q:v 2 -pix_fmt yuvj444p -frames:v 1 "The_Last_Train_Second_$2.jpg"
done
