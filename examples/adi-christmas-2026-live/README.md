# ADI: Merry Christmas 2026 (live action)

12s greeting cut from real stock footage. Script and timing: `SCRIPT.md`. The earlier all-motion version is `../adi-christmas-2026`.

1. `./fetch-media.sh`: downloads the Mixkit footage and music and trims them into `assets/` (licensed media is not in git). Copy the Staff fonts from the ADI font kit into `assets/fonts/`.
2. `python3 formats/build.py`: writes `index.html` (16:9), `formats/vertical.html` (9:16) and `formats/portrait.html` (4:5) from one shot table. Change shots, timings or vertical crops there.
3. `./grade.sh`: applies the warm grade to every shot through `hyperframes media-treatment`.
4. `./render-all.sh`: renders both MP4s and the 4:5 PNG into `renders/`.

`compositions/greeting.html` holds the held line, the burgundy wash, the ADI star, the headline and the logo. Its copy is in variables.
