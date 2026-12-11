# ADI: Merry Christmas 2026 (one shot)

A 9s greeting: one camera move along a lit tree that finds an ADI ornament hanging among the real ones, then the ADI wordmark, then "Merry Christmas 2026". See `SCRIPT.md`.

```bash
./fetch-media.sh                 # footage + music (Mixkit, free license); copy Staff fonts into assets/fonts/
.venv/bin/python tools/track.py 2340 790 4.0   # optional: re-track the hanging point (needs opencv)
python3 formats/build.py && ./grade.sh
npx hyperframes check
./render-all.sh                  # renders/adi-christmas-2026-16x9.mp4, -9x16.mp4, -4x5.png
```

Copy is in variables on `compositions/greeting.html` (word1, word2, year, subline). Staff font files in the shared kit are trial builds: swap in licensed files before any paid placement.
