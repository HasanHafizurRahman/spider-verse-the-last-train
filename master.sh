#!/usr/bin/env bash
set -euo pipefail
N=The_Last_Train_Two_Beats
for f in $(seq 0 48 4128); do printf "file 'segments/w1920_%04d.mp4'\n" "$f"; done > stream.txt
ffmpeg -y -nostdin -loglevel error -f concat -safe 0 -i stream.txt -i master.wav -i One_More_Second.en.srt -i Full_Cast.en.srt -map 0:v:0 -map 1:a:0 -map 2:s:0 -map 3:s:0 -c:v copy -af 'volume=1.22dB' -c:a aac -b:a 320k -c:s mov_text -metadata:s:s:0 language=eng -metadata:s:s:0 handler_name="English lyrics" -disposition:s:0 default -metadata:s:s:1 language=eng -metadata:s:s:1 handler_name="English dialogue and lyrics" -disposition:s:1 0 -metadata:s:a:0 language=eng -metadata title="The Last Train | Two Beats" -metadata comment="Unofficial animated fan film. An original a cappella song with synthetic vocals, dialogue and sound design." -movflags +faststart "$N.mp4"
