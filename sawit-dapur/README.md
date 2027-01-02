# Perjalanan Sebiji Sawit: Dari Ladang ke Dapur

Dokumentari 3D 71 saat, 1080x1920, 24fps. Fakta dan sumber: `research/riset-dan-skrip.pdf`.

1. `python3 tools/asr.py` : masa setiap perkataan dalam `assets/vo/vo.mp3`
2. `work/mula.json` : masa mula setiap babak
3. `python3 tools/sfx.py && bash tools/mix.sh` : muzik dan bunyi (dijana sendiri), kemudian campuran
4. `cd 3d && BAHAGIAN=0/4 node render.cjs <folder> 1080 1920 frames` (ulang untuk 1/4, 2/4, 3/4)
5. `python3 tools/sambung.py <folder>` : `assets/dapur-3d.mp4` (tidak disimpan dalam git, terlalu besar)
6. `python3 tools/build.py` lalu `npx hyperframes@0.9.49 render`
