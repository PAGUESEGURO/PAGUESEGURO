import React, { useEffect, useRef, useState } from "react";
import { createFrame, clearFrame, createFx, composite, hex } from "pixelfx";
import * as aurora from "pixelfx/fx/weather/aurora";

const gold = {
  palette: [
    "#281615",
    "#452311",
    "#693E1C",
    "#845C24",
    "#E7A947",
    "#FBD889",
    "#FFFBC7",
  ],
  upper: [
    "#170F15",
    "#2B1527",
    "#492521",
    "#8A4835",
    "#B17349",
    "#E6A05F",
    "#FFF4BA",
  ],
};
export default function Aurora() {
  const canvas = useRef(null);
  const [warm, setWarm] = useState(false);
  useEffect(() => {
    const ctx = canvas.current.getContext("2d", { alpha: false });
    const frame = createFrame(320, 180),
      image = ctx.createImageData(320, 180);
    const fx = createFx(aurora, { x: 160, y: 180, ...(warm ? gold : {}) });
    let prev = performance.now(),
      raf;
    function draw(now) {
      if (now - prev >= 33) {
        fx.update(Math.min(0.1, (now - prev) / 1000));
        prev = now;
        clearFrame(frame);
        fx.draw(frame);
        composite(frame, image.data, hex("#0A0F20"));
        ctx.putImageData(image, 0, 0);
      }
      raf = requestAnimationFrame(draw);
    }
    draw(prev);
    return () => cancelAnimationFrame(raf);
  }, [warm]);
  return (
    <div className="simulation">
      <canvas
        ref={canvas}
        width={320}
        height={180}
        aria-label="Aurora boreal em pixel art"
      />
      <button onClick={() => setWarm((w) => !w)}>
        {warm ? "Paleta original" : "Paleta dourada"}
      </button>
    </div>
  );
}
