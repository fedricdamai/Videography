// Classic script: sets window.ADI_CFG before any scene code runs.
// Every timing, colour and layout number for picture and sound. tools/make_audio.py reads the
// JSON between the CONFIG markers, so the sound lands on the same frames as the picture.
// CONFIG-START
window.ADI_CFG = {
  "duration": 10.0,
  "t": {
    "gather0": 2.2, "gather1": 4.2, "solid0": 4.05, "land": 4.25, "sheen": 4.35, "camEnd": 5.0,
    "word": 5.0, "head": 5.8, "sub": 6.4, "fade0": 4.1, "fade1": 4.9, "preroll": 2.5
  },
  "camera": { "height": 3.0, "pitchDeg": 10.3, "fov0": 34.0, "fov1": 30.0 },
  "symbol": { "distance": 700.0, "screenX": 613.0, "screenY": 380.0, "screenH": 300.0 },
  "embers": { "count": 1500, "field": 0.26, "trail": 1, "trailDt": 0.03, "halfWidth": 650.0, "halfDepth": 380.0, "top": 330.0, "rise": 7.0, "wind": 2.0 },
  "colors": {
    "burgundy": "#3E000D", "night": "#14010A", "horizon": "#4C0B1B", "pearl": "#FFFDFA",
    "orange": "#FF710A", "ember": "#FF8A3A", "kitOrange": "#FE7109", "kitBlue": "#003BFF"
  }
};
// CONFIG-END
