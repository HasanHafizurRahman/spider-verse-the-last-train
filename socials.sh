set -e
for f in $(seq 0 29); do printf "file 'segments/v%02d.mp4'\n" "$f"; done > reel.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i reel.txt -i reelmix.wav -c:v copy -af volume=-1.28dB -c:a aac -b:a 256k -movflags +faststart -metadata title="The Last Train • 60 second vertical cut" The_Last_Train_Two_Beats_Reel.mp4
bash teaser.sh
