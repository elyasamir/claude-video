#!/bin/bash
# suara + muzik (menunduk bawah suara) + bunyi -> assets/final-mix.wav
cd "$(dirname "$0")/.."
ffmpeg -v error -y -i assets/vo/vo.mp3 -i assets/sfx/muzik.wav -i assets/sfx/bunyi.wav -filter_complex "[0]aresample=48000,adelay=300:all=1,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=71,asplit[v][k];[1]volume=-3dB[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=450[md];[2]volume=-2dB[s];[v][md][s]amix=inputs=3:normalize=0:duration=first,atrim=0:71,volume=1.0dB,alimiter=limit=0.8:level=false[o]" -map "[o]" -ar 48000 -ac 2 assets/final-mix.wav
