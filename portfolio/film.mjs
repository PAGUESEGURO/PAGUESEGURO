// Data Storytelling, by Lemo-Opuscar. Real activity, dates in UTC.
import { createCanvas } from "@napi-rs/canvas";
import { readFileSync, writeFileSync } from "node:fs";
import { once } from "node:events";
import { spawn } from "node:child_process";

const dir = "public/media/";
const days = JSON.parse(readFileSync(dir + "dias.json"));
const canvas = createCanvas(1280, 720);
const ctx = canvas.getContext("2d");
const ink = "#222426",
  blue = "#20499D",
  red = "#C03026",
  paper = "#FFF5DF";
const fps = 24;
const v = spawn(
  "ffmpeg",
  [
    "-y",
    "-loglevel",
    "error",
    "-f",
    "rawvideo",
    "-pix_fmt",
    "rgba",
    "-s",
    "1280x720",
    "-r",
    String(fps),
    "-i",
    "-",
    "-an",
    "-vcodec",
    "libx264",
    "-threads",
    "4",
    "-pix_fmt",
    "yuv420p",
    "-crf",
    "18",
    "-movflags",
    "+faststart",
    dir + "ritmo.mp4",
  ],
  { stdio: ["pipe", "ignore", "inherit"] },
);
function label(str, x, y, size, color = ink, bold = false) {
  ctx.fillStyle = color;
  ctx.font = `${bold ? "bold " : ""}${size}px Arial,sans-serif`;
  ctx.fillText(str, x, y);
}
function line(x, y, x2, y2, color, width = 1) {
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.lineCap = "round";
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x2, y2);
  ctx.stroke();
}
let total = 0;
const points = days.map(([date, count], i) => ({
  x: 130 + i * 201,
  y: 550 - (total += count) * 14,
  date: date.slice(5).split("-").reverse().join("/"),
  count,
  total,
}));
const ease = (t) => t * t * (3 - 2 * t);
function draw(time) {
  ctx.fillStyle = paper;
  ctx.fillRect(0, 0, 1280, 720);
  for (let x = 30; x < 1280; x += 24)
    for (let y = 16; y < 720; y += 24) {
      ctx.fillStyle = "#DBD2C0";
      ctx.fillRect(x, y, 2, 2);
    }
  label(
    "PERFIL   /   PAGUESEGURO                                     GITHUB      ·      2026",
    68,
    57,
    20,
    blue,
    true,
  );
  label("O ritmo dos commits", 65, 127, 61, ink, true);
  for (let j = 0; j <= 30; j += 5) {
    const y = 550 - j * 14;
    if (j === 30) continue;
    line(85, y, 1200, y, "#D5CABB", 1.6);
    label(String(j), 44, y + 6, 17);
  }
  let running = 0;
  for (const [i, p] of points.entries()) {
    const prev = points[i - 1] || { x: 86, y: 550, total: 0 };
    const t = ease(Math.min(1, Math.max(0, (time - i * 1.45 - 0.5) / 0.89)));
    label(p.date, p.x - 33, 600, 25, ink, true);
    if (t === 0) break;
    const x = prev.x + (p.x - prev.x) * t,
      y = prev.y + (p.y - prev.y) * t;
    line(prev.x, prev.y, x, y, blue, 6);
    line(prev.x, prev.y + 1.8, x + 1, y + 3, "#5B6EAC", 1.1);
    ctx.fillStyle = red;
    ctx.beginPath();
    ctx.arc(x, y, 9, 0, Math.PI * 2);
    ctx.fill();
    running = Math.round(prev.total + (p.total - prev.total) * t);
    if (t > 0.92) {
      label("+" + p.count, p.x - 17, p.y - 22, 26, red, true);
      line(p.x - 14, p.y - 15, p.x + 15, p.y - 17, red, 2);
    }
  }
  label(String(running).padStart(2, "0"), 965, 103, 67, blue, true);
  label("commits", 1059, 99, 26, blue);
  label("Acumulado por dia ativo  ·  UTC", 66, 677, 22);
  label("Fonte   github.com/PAGUESEGURO/PAGUESEGURO    @8240a99", 568, 677, 21);
}
for (let i = 0; i < fps * 11; i++) {
  draw(i / fps);
  if (!v.stdin.write(canvas.data())) await once(v.stdin, "drain");
}
v.stdin.end();
const [code] = await once(v, "exit");
if (code) throw new Error("FFmpeg encerrou com código " + code);
writeFileSync(dir + "ritmo.jpg", canvas.toBuffer("image/jpeg", 93));
