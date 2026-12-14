# ADI: Merry Christmas 2026, the gift tag

One real top-down shot: a present is set down and a note is stuck on it, signed by ADI. See SCRIPT.md.

```bash
./fetch-media.sh          # footage, font, symbol bitmap, the composited plate (tools/tag_plate.py), music
python3 formats/build.py  # writes index.html (16:9), formats/vertical.html (9:16), formats/portrait.html (4:5)
./grade.sh                # the warm grade, through the HyperFrames CLI
./render-all.sh           # renders/
```
