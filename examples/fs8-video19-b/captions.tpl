<template>
  <style>
    #root { position: absolute; inset: 0; }
    .grp { position: absolute; left: 0; right: 0; top: 0; bottom: 0; overflow: visible; }
    .in {
      position: absolute; left: 150px; right: 150px; top: 1086px; text-align: center;
      font-family: "Inter"; font-weight: 700; font-size: 50px; line-height: 1.2; letter-spacing: -0.015em;
      color: #fff; text-wrap: balance; opacity: 0;
      text-shadow: 0 2px 18px rgba(0,0,0,.5), 0 1px 3px rgba(0,0,0,.35);
    }
    .w { opacity: .38; }
    .slot { position: absolute; left: 0; right: 0; top: 1160px; height: 260px; }
    .sw, .vw {
      position: absolute; left: 0; right: 0; top: 0; text-align: center; opacity: 0;
      font-family: "Inter"; font-weight: 700; font-size: 112px; line-height: 1.0; letter-spacing: -0.04em; color: #fff;
      text-shadow: 0 4px 30px rgba(0,0,0,.5), 0 2px 4px rgba(0,0,0,.25);
    }
    .void { position: absolute; left: 0; right: 0; top: 1160px; }
    .vw { font-size: 124px; }
    #g15v1 { top: 136px; }
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
%GROUPS%
  </div>
  <script>
  const tl = gsap.timeline({ paused: true });
%JS%
  window.__timelines["captions"] = tl;
  </script>
</template>
