import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Heart Catcher & 3-Level Love Maze ♡",
    page_icon="💖",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.0rem;
            padding-bottom: 1rem;
            max-width: 580px;
        }
        div[data-testid="stRadio"] > div {
            justify-content: center;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

mode = st.radio(
    "Choose Game",
    ["💖 Little Heart Catcher", "🧩 3-Level Love Maze"],
    horizontal=True,
    label_visibility="collapsed",
)

html_heart_catcher = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  * { box-sizing: border-box; user-select: none; -webkit-tap-highlight-color: transparent; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    background: transparent;
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  }
  canvas {
    border-radius: 22px;
    box-shadow: 0 12px 30px rgba(255, 77, 141, 0.22);
    cursor: pointer;
    max-width: 100%;
    height: auto;
  }
</style>
</head>
<body>
<canvas id="gameCanvas" width="520" height="640"></canvas>

<script>
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const W = canvas.width;
const H = canvas.height;
const TARGET_HEARTS = 25;

const FINAL_MESSAGE = "ur literally my favourite person UGHHHHH why are u so cool 😡😡 my pookie wookie scrunkly little goofball i wanna bite ur facee eyoeioeoe i lobe u so muchhieie";

const BG_COLOR = "#FFF0F5";
const CARD_BG = "#FFFFFF";
const PINK_DARK = "#FF4D8D";
const PINK_SOFT = "#FF85B3";
const PINK_PALE = "#FFC2D9";
const TEXT_COLOR = "#5C162E";
const ACCENT_GOLD = "#FFB703";

let tick = 0;
let score = 0;
let combo = 0;
let lastCatchTick = -999;
let shakeTimer = 0;
let endTick = 0;
let state = "start";
let endTimer = null;

function randRange(min, max) { return Math.random() * (max - min) + min; }
function randInt(min, max) { return Math.floor(randRange(min, max + 1)); }
function choice(arr) { return arr[Math.floor(Math.random() * arr.length)]; }

function getPhase() {
  if (score < 8) return 1;
  if (score < 17) return 2;
  return 3;
}

function wrapText(text, maxWidth) {
  const words = text.split(" ");
  const lines = [];
  let current = "";
  for (const word of words) {
    const test = current ? current + " " + word : word;
    if (ctx.measureText(test).width <= maxWidth) {
      current = test;
    } else {
      if (current) lines.push(current);
      current = word;
    }
  }
  if (current) lines.push(current);
  return lines;
}

class FloatingHeart {
  constructor() { this.reset(true); }
  reset(initial = false) {
    this.x = randRange(25, W - 25);
    this.y = initial ? randRange(40, H + 40) : H + 25;
    this.speed = randRange(1.0, 2.2);
    this.size = randRange(12, 20);
    this.color = choice([PINK_SOFT, PINK_PALE, "#FF9EBB", "#FFD6E5"]);
    this.phase = randRange(0, Math.PI * 2);
    this.drift = randRange(0.6, 1.5);
  }
  update() {
    this.y -= this.speed;
    this.x += Math.sin(tick * 0.04 + this.phase) * this.drift * 0.35;
    if (this.y < -30) this.reset(false);
  }
  draw() {
    const pulse = 1.0 + 0.14 * Math.sin(tick * 0.08 + this.phase);
    const sz = Math.max(9, Math.round(this.size * pulse));
    ctx.save();
    ctx.fillStyle = this.color;
    ctx.font = "bold " + sz + "px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("♥", this.x, this.y);
    ctx.restore();
  }
}

class CatchableHeart {
  constructor() {
    this.color = choice(["#FF3377", "#FF5C93", "#E63973"]);
    this.relocate();
  }
  relocate() {
    const phase = getPhase();
    this.age = 0;
    this.radius = phase === 1 ? 26 : phase === 2 ? 22 : 19;
    this.maxAge = phase === 1 ? 115 : phase === 2 ? 85 : 68;
    this.x = randInt(65, W - 65);
    this.y = randInt(160, H - 90);
    const speed = phase === 1 ? 0.6 : phase === 2 ? 2.1 : 3.4;
    const angle = randRange(0, Math.PI * 2);
    this.vx = Math.cos(angle) * speed;
    this.vy = Math.sin(angle) * speed;
  }
  update() {
    this.age += 1;
    this.x += this.vx;
    this.y += this.vy;
    const minX = 55, maxX = W - 55, minY = 150, maxY = H - 65;
    if (this.x < minX) { this.x = minX; this.vx *= -1; }
    if (this.x > maxX) { this.x = maxX; this.vx *= -1; }
    if (this.y < minY) { this.y = minY; this.vy *= -1; }
    if (this.y > maxY) { this.y = maxY; this.vy *= -1; }
    if (this.age >= this.maxAge) { combo = 0; this.relocate(); }
  }
  contains(px, py) { return Math.hypot(px - this.x, py - this.y) <= this.radius + 14; }
  draw() {
    const beat = 1.0 + 0.14 * Math.sin(this.age * 0.22);
    const r = this.radius * beat;
    const fontSz = Math.round(r * 1.35);
    const lifeRatio = Math.max(0, 1 - this.age / this.maxAge);
    ctx.save();
    ctx.strokeStyle = "rgba(255, 77, 141, 0.35)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(this.x, this.y, r + 9, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * lifeRatio);
    ctx.stroke();

    ctx.fillStyle = "#FFE3EE";
    ctx.beginPath();
    ctx.arc(this.x, this.y, r + 4, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = this.color;
    ctx.font = "bold " + fontSz + "px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("❤", this.x, this.y + 1);
    ctx.restore();
  }
}

class DecoyHeart {
  constructor() { this.radius = 20; this.relocate(); }
  relocate() {
    this.age = 0;
    this.maxAge = randInt(95, 135);
    this.x = randInt(65, W - 65);
    this.y = randInt(160, H - 90);
    const angle = randRange(0, Math.PI * 2);
    const spd = randRange(1.8, 3.0);
    this.vx = Math.cos(angle) * spd;
    this.vy = Math.sin(angle) * spd;
  }
  update() {
    this.age += 1;
    this.x += this.vx;
    this.y += this.vy;
    const minX = 55, maxX = W - 55, minY = 150, maxY = H - 65;
    if (this.x < minX) { this.x = minX; this.vx *= -1; }
    if (this.x > maxX) { this.x = maxX; this.vx *= -1; }
    if (this.y < minY) { this.y = minY; this.vy *= -1; }
    if (this.y > maxY) { this.y = maxY; this.vy *= -1; }
    if (this.age >= this.maxAge) this.relocate();
  }
  contains(px, py) { return Math.hypot(px - this.x, py - this.y) <= this.radius + 10; }
  draw() {
    const wobble = Math.sin(this.age * 0.25) * 0.15;
    ctx.save();
    ctx.translate(this.x, this.y);
    ctx.rotate(wobble);
    ctx.fillStyle = "rgba(120, 90, 110, 0.12)";
    ctx.beginPath();
    ctx.arc(0, 0, this.radius + 3, 0, Math.PI * 2);
    ctx.fill();
    ctx.font = "26px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("💔", 0, 1);
    ctx.restore();
  }
}

class SparkleBurst {
  constructor(x, y, symbols, colors) {
    const syms = symbols || ["✦", "♥", "♡", "✧"];
    const cols = colors || [PINK_DARK, PINK_SOFT, ACCENT_GOLD, "#FF70A6"];
    this.particles = [];
    for (let i = 0; i < 9; i++) {
      const angle = ((Math.PI * 2) / 9) * i + randRange(-0.2, 0.2);
      const speed = randRange(2.2, 5.0);
      this.particles.push({
        x, y,
        vx: Math.cos(angle) * speed,
        vy: Math.sin(angle) * speed,
        sym: choice(syms),
        color: choice(cols),
        size: randInt(13, 19),
      });
    }
    this.life = 26;
  }
  update() {
    this.life -= 1;
    for (const p of this.particles) {
      p.x += p.vx; p.y += p.vy; p.vx *= 0.94; p.vy *= 0.94;
    }
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.max(0, this.life / 26);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    for (const p of this.particles) {
      ctx.fillStyle = p.color;
      ctx.font = "bold " + p.size + "px Helvetica, Arial, sans-serif";
      ctx.fillText(p.sym, p.x, p.y);
    }
    ctx.restore();
  }
}

class FloatingPopText {
  constructor(x, y, text, color) {
    this.x = x; this.y = y; this.text = text; this.color = color; this.life = 32;
  }
  update() { this.y -= 1.2; this.life -= 1; return this.life > 0; }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.max(0, this.life / 32);
    ctx.fillStyle = this.color;
    ctx.font = "bold 16px Helvetica, Arial, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(this.text, this.x, this.y);
    ctx.restore();
  }
}

class FinaleKiss {
  constructor(x, y) {
    this.x = x !== undefined && x !== null ? x : randRange(35, W - 35);
    this.y = y !== undefined && y !== null ? y : randRange(40, H - 40);
    this.vy = randRange(0.7, 1.7);
    this.phase = randRange(0, Math.PI * 2);
    this.isMwah = Math.random() < 0.35;
    this.sym = choice(["💋", "😘", "💕", "💖", "🥰"]);
    this.size = randInt(20, 30);
    this.angle = randRange(-0.25, 0.25);
    this.life = 90;
  }
  update() {
    this.y -= this.vy;
    this.x += Math.sin(tick * 0.06 + this.phase) * 0.85;
    this.life -= 1;
    return this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.min(1, this.life / 25);
    ctx.translate(this.x, this.y);
    ctx.rotate(this.angle);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    if (this.isMwah) {
      ctx.fillStyle = PINK_DARK;
      ctx.font = "900 17px Helvetica, Arial, sans-serif";
      ctx.fillText("MWAH!", 0, 0);
    } else {
      ctx.font = this.size + "px Helvetica, Arial, sans-serif";
      ctx.fillText(this.sym, 0, 0);
    }
    ctx.restore();
  }
}

const bgHearts = Array.from({ length: 24 }, () => new FloatingHeart());
let bursts = [], popTexts = [], finaleKisses = [], targetHeart = null, decoys = [];

const startBtn = { x1: W / 2 - 95, y1: 395, x2: W / 2 + 95, y2: 443 };
const replayBtn = { x1: W / 2 - 90, y1: 500, x2: W / 2 + 90, y2: 546 };

function drawRoundRect(x, y, w, h, r, fill, stroke, lineWidth) {
  ctx.save();
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lineWidth || 2; ctx.stroke(); }
  ctx.restore();
}

function syncDecoys() {
  const phase = getPhase();
  const desired = phase === 1 ? 0 : phase === 2 ? 1 : 2;
  while (decoys.length < desired) decoys.push(new DecoyHeart());
}

function startGame() {
  if (endTimer) { clearTimeout(endTimer); endTimer = null; }
  state = "playing"; score = 0; combo = 0; decoys = []; finaleKisses = [];
  targetHeart = new CatchableHeart();
}

function showEndScreen() {
  state = "won"; endTick = 0; targetHeart = null; decoys = [];
  for (let i = 0; i < 6; i++) bursts.push(new SparkleBurst(randInt(80, W - 80), randInt(100, H - 100), ["💖", "💋", "😘", "♥"]));
  for (let i = 0; i < 16; i++) finaleKisses.push(new FinaleKiss());
}

function getCanvasPos(evt) {
  const rect = canvas.getBoundingClientRect();
  return { x: (evt.clientX - rect.left) * (W / rect.width), y: (evt.clientY - rect.top) * (H / rect.height) };
}
function inside(pt, box) { return pt.x >= box.x1 && pt.x <= box.x2 && pt.y >= box.y1 && pt.y <= box.y2; }

canvas.addEventListener("pointerdown", function(evt) {
  const pt = getCanvasPos(evt);
  if (state === "start") {
    if (inside(pt, startBtn)) { bursts.push(new SparkleBurst(pt.x, pt.y)); startGame(); }
  } else if (state === "playing" && targetHeart) {
    if (targetHeart.contains(pt.x, pt.y)) {
      score += 1;
      combo = (tick - lastCatchTick <= 65) ? combo + 1 : 1;
      lastCatchTick = tick;
      bursts.push(new SparkleBurst(targetHeart.x, targetHeart.y));
      popTexts.push(new FloatingPopText(targetHeart.x, targetHeart.y - 18, combo >= 3 ? "+1 ♥ (" + combo + "x streak!)" : "+1 ♥", PINK_DARK));
      if (score >= TARGET_HEARTS) {
        targetHeart = null; decoys = [];
        endTimer = setTimeout(showEndScreen, 280);
      } else {
        syncDecoys(); targetHeart.relocate();
      }
      return;
    }
    for (const d of decoys) {
      if (d.contains(pt.x, pt.y)) {
        score = Math.max(0, score - 1); combo = 0; shakeTimer = 14;
        bursts.push(new SparkleBurst(d.x, d.y, ["💔", "×", "•"], ["#7A4458", "#A36A80"]));
        popTexts.push(new FloatingPopText(d.x, d.y - 16, "Oops! -1 ♥", "#8A2846"));
        d.relocate();
        break;
      }
    }
  } else if (state === "won") {
    if (inside(pt, replayBtn)) { bursts.push(new SparkleBurst(pt.x, pt.y)); startGame(); }
    else { bursts.push(new SparkleBurst(pt.x, pt.y, ["💋", "😘", "💖", "♥"])); finaleKisses.push(new FinaleKiss(pt.x, pt.y)); }
  }
});

function drawStartScreen() {
  drawRoundRect(50, 135, W - 100, 340, 22, CARD_BG, PINK_PALE, 3);
  ctx.save(); ctx.textAlign = "center"; ctx.textBaseline = "middle";
  const beat = 1 + 0.1 * Math.sin(tick * 0.1);
  ctx.fillStyle = PINK_DARK; ctx.font = "bold " + Math.round(52 * beat) + "px Helvetica, Arial, sans-serif"; ctx.fillText("♡", W / 2, 198);
  ctx.fillStyle = TEXT_COLOR; ctx.font = "bold 22px Helvetica, Arial, sans-serif"; ctx.fillText("Catch the Little Hearts", W / 2, 260);
  ctx.fillStyle = "#8A3B56"; ctx.font = "14px Helvetica, Arial, sans-serif";
  ctx.fillText("Catch " + TARGET_HEARTS + " moving hearts to unlock", W / 2, 302);
  ctx.fillText("your secret love note!", W / 2, 323);
  ctx.fillStyle = PINK_DARK; ctx.font = "bold 13px Helvetica, Arial, sans-serif";
  ctx.fillText("Watch out for 💔 decoys — they steal a heart!", W / 2, 356);
  ctx.restore();

  drawRoundRect(startBtn.x1, startBtn.y1, startBtn.x2 - startBtn.x1, startBtn.y2 - startBtn.y1, 13, PINK_DARK);
  ctx.save(); ctx.fillStyle = "#FFFFFF"; ctx.font = "bold 15px Helvetica, Arial, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText("Start Challenge ♥", W / 2, (startBtn.y1 + startBtn.y2) / 2); ctx.restore();
}

function drawPlayingScreen() {
  const phase = getPhase();
  const phaseLabel = phase === 1 ? "Level 1 · Sweet" : phase === 2 ? "Level 2 · Tricky" : "Level 3 · Speedy!";
  drawRoundRect(30, 20, W - 60, 62, 16, CARD_BG, PINK_PALE, 2);
  ctx.save(); ctx.textBaseline = "middle";
  ctx.fillStyle = TEXT_COLOR; ctx.font = "bold 15px Helvetica, Arial, sans-serif"; ctx.textAlign = "left";
  ctx.fillText("Hearts: " + score + " / " + TARGET_HEARTS, 52, 51);
  ctx.fillStyle = PINK_DARK; ctx.font = "bold 13px Helvetica, Arial, sans-serif"; ctx.textAlign = "right";
  ctx.fillText(phaseLabel, W - 52, 51); ctx.restore();

  const bx1 = 55, by1 = 95, bw = W - 110, bh = 16;
  drawRoundRect(bx1, by1, bw, bh, 8, "#FFE3EE", PINK_PALE, 1);
  const ratio = Math.min(1, score / TARGET_HEARTS);
  if (ratio > 0) drawRoundRect(bx1, by1, Math.max(12, bw * ratio), bh, 8, PINK_DARK);

  for (const d of decoys) d.draw();
  if (targetHeart) targetHeart.draw();
}

function drawEndScreen() {
  endTick += 1;
  drawRoundRect(34, 72, W - 68, 488, 24, CARD_BG, PINK_DARK, 3);
  const beat = 1.0 + 0.14 * Math.sin(endTick * 0.13);
  ctx.save(); ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.font = Math.round(50 * beat) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("💖", W / 2, 142);

  drawRoundRect(W / 2 - 92, 190, 184, 26, 13, "#FFE3EE");
  ctx.fillStyle = PINK_DARK; ctx.font = "bold 11px Helvetica, Arial, sans-serif";
  ctx.fillText("25 / 25 HEARTS UNLOCKED", W / 2, 203);

  ctx.fillStyle = PINK_DARK; ctx.font = "bold 17px Helvetica, Arial, sans-serif";
  const lines = wrapText(FINAL_MESSAGE, W - 115);
  const startY = 246 + Math.sin(endTick * 0.08) * 3;
  lines.forEach((line, idx) => ctx.fillText(line, W / 2, startY + idx * 24));

  const afterMsgY = startY + lines.length * 24 + 12;
  ctx.font = "22px Helvetica, Arial, sans-serif"; ctx.fillText("💋 MWAH! 😘", W / 2, afterMsgY);
  ctx.fillStyle = TEXT_COLOR; ctx.font = "12px Helvetica, Arial, sans-serif";
  ctx.fillText("Tap anywhere for extra kisses & MWAH ♡", W / 2, afterMsgY + 30);
  ctx.restore();

  drawRoundRect(replayBtn.x1, replayBtn.y1, replayBtn.x2 - replayBtn.x1, replayBtn.y2 - replayBtn.y1, 13, PINK_SOFT);
  ctx.save(); ctx.fillStyle = "#FFFFFF"; ctx.font = "bold 14px Helvetica, Arial, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText("Play Again ♡", W / 2, (replayBtn.y1 + replayBtn.y2) / 2); ctx.restore();
}

function loop() {
  tick += 1;
  ctx.save();
  if (shakeTimer > 0) { shakeTimer -= 1; ctx.translate(randRange(-5, 5), randRange(-5, 5)); }
  ctx.fillStyle = BG_COLOR; ctx.fillRect(0, 0, W, H);
  for (const h of bgHearts) { h.update(); h.draw(); }

  if (state === "start") drawStartScreen();
  else if (state === "playing") {
    if (targetHeart) targetHeart.update();
    for (const d of decoys) d.update();
    drawPlayingScreen();
  } else if (state === "won") {
    drawEndScreen();
    if (tick % 16 === 0) finaleKisses.push(new FinaleKiss());
    if (tick % 32 === 0) bursts.push(new SparkleBurst(randInt(60, W - 60), randInt(80, H - 80), ["💖", "💋", "😘", "♥"]));
  }

  finaleKisses = finaleKisses.filter((k) => { const ok = k.update(); k.draw(); return ok; });
  bursts = bursts.filter((b) => { const ok = b.update(); b.draw(); return ok; });
  popTexts = popTexts.filter((t) => { const ok = t.update(); t.draw(); return ok; });
  ctx.restore();
  requestAnimationFrame(loop);
}

loop();
</script>
</body>
</html>
"""

html_maze_game = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  * { box-sizing: border-box; user-select: none; -webkit-tap-highlight-color: transparent; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    background: transparent;
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  }
  canvas {
    border-radius: 22px;
    box-shadow: 0 12px 30px rgba(255, 77, 141, 0.22);
    cursor: pointer;
    max-width: 100%;
    height: auto;
  }
</style>
</head>
<body>
<canvas id="mazeCanvas" width="520" height="650"></canvas>
<script>
const canvas = document.getElementById("mazeCanvas");
const ctx = canvas.getContext("2d");
const W = canvas.width, H = canvas.height;

const LEVELS = [
  { name: "Level 1 · Easy (9×9)", rows: 9, cols: 9, hearts: 3 },
  { name: "Level 2 · Medium (13×13)", rows: 13, cols: 13, hearts: 5 },
  { name: "Level 3 · Hard (17×17)", rows: 17, cols: 17, hearts: 7 },
];
const WIN_MSG = "MWAH MWAH MWAH!! u beat all 3 maze levels my sweet little pookie 💋😘 sending endless smooches!";

let state = "select", lvlIdx = 0, grid = [], player = { r: 0, c: 0 }, goal = { r: 0, c: 0 };
let bonusHearts = [], caught = 0, steps = 0, tick = 0, winTick = 0, kisses = [];

const box = { x: 34, y: 112, w: W - 68, h: 416 };
const lvlBtns = [
  { idx: 0, label: "Easy · 9×9 Maze", sub: "Level 1", y1: 245, y2: 305 },
  { idx: 1, label: "Medium · 13×13 Maze", sub: "Level 2", y1: 320, y2: 380 },
  { idx: 2, label: "Hard · 17×17 Maze", sub: "Level 3", y1: 395, y2: 455 },
];
const nextBtn = { x1: W / 2 - 100, y1: 405, x2: W / 2 + 100, y2: 453 };
const againBtn = { x1: W / 2 - 105, y1: 525, x2: W / 2 + 105, y2: 571 };
const pad = {
  up:    { x1: W / 2 - 26, y1: 544, x2: W / 2 + 26, y2: 578, sym: "▲" },
  down:  { x1: W / 2 - 26, y1: 606, x2: W / 2 + 26, y2: 640, sym: "▼" },
  left:  { x1: W / 2 - 84, y1: 576, x2: W / 2 - 30, y2: 610, sym: "◀" },
  right: { x1: W / 2 + 30, y1: 576, x2: W / 2 + 84, y2: 610, sym: "▶" },
};

const randRange = (a, b) => Math.random() * (b - a) + a;
const randInt = (a, b) => Math.floor(randRange(a, b + 1));
const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
const hit = (pt, b) => pt.x >= b.x1 && pt.x <= b.x2 && pt.y >= b.y1 && pt.y <= b.y2;

function roundRect(x, y, w, h, r, fill, stroke, lw = 2) {
  ctx.save();
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
  ctx.restore();
}

function wrapLines(str, maxW) {
  const out = [];
  let line = "";
  for (const w of str.split(" ")) {
    const t = line ? line + " " + w : w;
    if (ctx.measureText(t).width <= maxW) line = t;
    else { if (line) out.push(line); line = w; }
  }
  if (line) out.push(line);
  return out;
}

class KissItem {
  constructor(x, y) {
    this.x = x !== undefined ? x : randRange(24, W - 24);
    this.y = y !== undefined ? y : randRange(24, H - 24);
    this.vy = randRange(0.7, 1.7);
    this.phase = randRange(0, Math.PI * 2);
    this.isMw = Math.random() < 0.4;
    this.emoji = pick(["💋", "😘", "💕", "💖", "🥰"]);
    this.sz = randInt(20, 32);
    this.rot = randRange(-0.25, 0.25);
    this.life = 95;
  }
  update() {
    this.y -= this.vy;
    this.x += Math.sin(tick * 0.06 + this.phase) * 0.8;
    return --this.life > 0;
  }
  draw() {
    ctx.save();
    ctx.globalAlpha = Math.min(1, this.life / 28);
    ctx.translate(this.x, this.y);
    ctx.rotate(this.rot);
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    if (this.isMw) {
      ctx.fillStyle = "#FF4D8D";
      ctx.font = "900 17px Helvetica, Arial, sans-serif";
      ctx.fillText("MWAH!", 0, 0);
    } else {
      ctx.font = this.sz + "px Helvetica, Arial, sans-serif";
      ctx.fillText(this.emoji, 0, 0);
    }
    ctx.restore();
  }
}

function buildMaze(rows, cols) {
  const cells = Array.from({ length: rows }, (_, r) =>
    Array.from({ length: cols }, (_, c) => ({ r, c, top: true, right: true, bottom: true, left: true, visited: false }))
  );
  const stack = [cells[0][0]];
  cells[0][0].visited = true;
  while (stack.length) {
    const cur = stack[stack.length - 1], opts = [];
    if (cur.r > 0 && !cells[cur.r - 1][cur.c].visited) opts.push({ cell: cells[cur.r - 1][cur.c], d: "top" });
    if (cur.c < cols - 1 && !cells[cur.r][cur.c + 1].visited) opts.push({ cell: cells[cur.r][cur.c + 1], d: "right" });
    if (cur.r < rows - 1 && !cells[cur.r + 1][cur.c].visited) opts.push({ cell: cells[cur.r + 1][cur.c], d: "bottom" });
    if (cur.c > 0 && !cells[cur.r][cur.c - 1].visited) opts.push({ cell: cells[cur.r][cur.c - 1], d: "left" });
    if (opts.length) {
      const p = pick(opts), nxt = p.cell;
      if (p.d === "top") { cur.top = false; nxt.bottom = false; }
      if (p.d === "right") { cur.right = false; nxt.left = false; }
      if (p.d === "bottom") { cur.bottom = false; nxt.top = false; }
      if (p.d === "left") { cur.left = false; nxt.right = false; }
      nxt.visited = true;
      stack.push(nxt);
    } else stack.pop();
  }
  return cells;
}

function centerOf(r, c) {
  const cfg = LEVELS[lvlIdx];
  const cw = box.w / cfg.cols, ch = box.h / cfg.rows;
  return { x: box.x + (c + 0.5) * cw, y: box.y + (r + 0.5) * ch, cw, ch };
}

function startLevel(i) {
  lvlIdx = i;
  const cfg = LEVELS[i];
  grid = buildMaze(cfg.rows, cfg.cols);
  player = { r: 0, c: 0 };
  goal = { r: cfg.rows - 1, c: cfg.cols - 1 };
  steps = 0; caught = 0; bonusHearts = [];
  const pool = [];
  for (let r = 0; r < cfg.rows; r++)
    for (let c = 0; c < cfg.cols; c++)
      if (!((r === 0 && c === 0) || (r === goal.r && c === goal.c))) pool.push({ r, c });
  pool.sort(() => Math.random() - 0.5);
  for (let k = 0; k < Math.min(cfg.hearts, pool.length); k++)
    bonusHearts.push({ r: pool[k].r, c: pool[k].c, got: false });
  state = "playing";
}

function movePlayer(dr, dc) {
  if (state !== "playing") return;
  const cfg = LEVELS[lvlIdx], cell = grid[player.r][player.c];
  if ((dr === -1 && cell.top) || (dr === 1 && cell.bottom) || (dc === -1 && cell.left) || (dc === 1 && cell.right)) return;
  const nr = player.r + dr, nc = player.c + dc;
  if (nr < 0 || nr >= cfg.rows || nc < 0 || nc >= cfg.cols) return;
  player = { r: nr, c: nc };
  steps += 1;
  for (const bh of bonusHearts) if (!bh.got && bh.r === nr && bh.c === nc) { bh.got = true; caught += 1; }
  if (nr === goal.r && nc === goal.c) {
    if (lvlIdx < LEVELS.length - 1) state = "level_done";
    else {
      state = "won"; winTick = 0; kisses = [];
      for (let k = 0; k < 26; k++) kisses.push(new KissItem());
    }
  }
}

window.addEventListener("keydown", (e) => {
  if (state !== "playing") return;
  if (["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","w","a","s","d","W","A","S","D"].includes(e.key)) e.preventDefault();
  if (e.key === "ArrowUp" || e.key === "w" || e.key === "W") movePlayer(-1, 0);
  if (e.key === "ArrowDown" || e.key === "s" || e.key === "S") movePlayer(1, 0);
  if (e.key === "ArrowLeft" || e.key === "a" || e.key === "A") movePlayer(0, -1);
  if (e.key === "ArrowRight" || e.key === "d" || e.key === "D") movePlayer(0, 1);
});

canvas.addEventListener("pointerdown", (evt) => {
  const rect = canvas.getBoundingClientRect();
  const pt = { x: (evt.clientX - rect.left) * (W / rect.width), y: (evt.clientY - rect.top) * (H / rect.height) };
  if (state === "select") {
    for (const b of lvlBtns) if (pt.x >= 48 && pt.x <= W - 48 && pt.y >= b.y1 && pt.y <= b.y2) { startLevel(b.idx); return; }
  } else if (state === "playing") {
    if (hit(pt, pad.up)) movePlayer(-1, 0);
    else if (hit(pt, pad.down)) movePlayer(1, 0);
    else if (hit(pt, pad.left)) movePlayer(0, -1);
    else if (hit(pt, pad.right)) movePlayer(0, 1);
  } else if (state === "level_done") {
    if (hit(pt, nextBtn)) startLevel(lvlIdx + 1);
  } else if (state === "won") {
    if (hit(pt, againBtn)) state = "select";
    else { kisses.push(new KissItem(pt.x, pt.y)); kisses.push(new KissItem(pt.x + randRange(-20, 20), pt.y + randRange(-20, 20))); }
  }
});

function drawSelect() {
  roundRect(34, 76, W - 68, 420, 22, "#FFFFFF", "#FFC2D9", 3);
  ctx.save(); ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.font = "42px Helvetica, Arial, sans-serif"; ctx.fillText("🧩💋", W / 2, 128);
  ctx.fillStyle = "#5C162E"; ctx.font = "bold 22px Helvetica, Arial, sans-serif"; ctx.fillText("3-Level Love Maze", W / 2, 178);
  ctx.fillStyle = "#8A3B56"; ctx.font = "13px Helvetica, Arial, sans-serif"; ctx.fillText("Beat Easy, Medium & Hard for kisses & MWAH!", W / 2, 208);
  ctx.restore();
  for (const b of lvlBtns) {
    roundRect(48, b.y1, W - 96, b.y2 - b.y1, 14, "#FFF6FA", "#FF85B3", 2);
    ctx.save(); ctx.textBaseline = "middle";
    ctx.fillStyle = "#5C162E"; ctx.font = "bold 15px Helvetica, Arial, sans-serif"; ctx.textAlign = "left"; ctx.fillText(b.label, 66, (b.y1 + b.y2) / 2);
    ctx.fillStyle = "#FF4D8D"; ctx.font = "bold 12px Helvetica, Arial, sans-serif"; ctx.textAlign = "right"; ctx.fillText(b.sub, W - 66, (b.y1 + b.y2) / 2);
    ctx.restore();
  }
}

function drawPlaying() {
  const cfg = LEVELS[lvlIdx];
  roundRect(24, 16, W - 48, 82, 16, "#FFFFFF", "#FFC2D9", 2);
  ctx.save(); ctx.textBaseline = "middle";
  ctx.fillStyle = "#FF4D8D"; ctx.font = "bold 14px Helvetica, Arial, sans-serif"; ctx.textAlign = "left"; ctx.fillText(cfg.name, 42, 42);
  ctx.fillStyle = "#5C162E"; ctx.font = "bold 13px Helvetica, Arial, sans-serif"; ctx.textAlign = "right"; ctx.fillText("♥ " + caught + "/" + cfg.hearts + " · Steps: " + steps, W - 42, 42);
  ctx.fillStyle = "#8A3B56"; ctx.font = "12px Helvetica, Arial, sans-serif"; ctx.textAlign = "center"; ctx.fillText("Arrow keys / WASD or buttons below to reach 💖", W / 2, 74);
  ctx.restore();

  roundRect(box.x - 4, box.y - 4, box.w + 8, box.h + 8, 16, "#FFF8FB", "#FFC2D9", 2);
  const cw = box.w / cfg.cols, ch = box.h / cfg.rows;
  ctx.save(); ctx.strokeStyle = "#FF4D8D"; ctx.lineWidth = lvlIdx === 0 ? 3.5 : lvlIdx === 1 ? 2.8 : 2.2; ctx.lineCap = "round";
  for (let r = 0; r < cfg.rows; r++) for (let c = 0; c < cfg.cols; c++) {
    const cell = grid[r][c], x1 = box.x + c * cw, y1 = box.y + r * ch, x2 = x1 + cw, y2 = y1 + ch;
    ctx.beginPath();
    if (cell.top) { ctx.moveTo(x1, y1); ctx.lineTo(x2, y1); }
    if (cell.right) { ctx.moveTo(x2, y1); ctx.lineTo(x2, y2); }
    if (cell.bottom) { ctx.moveTo(x1, y2); ctx.lineTo(x2, y2); }
    if (cell.left) { ctx.moveTo(x1, y1); ctx.lineTo(x1, y2); }
    ctx.stroke();
  }
  ctx.textAlign = "center"; ctx.textBaseline = "middle";
  for (const bh of bonusHearts) if (!bh.got) {
    const ctr = centerOf(bh.r, bh.c);
    ctx.font = Math.max(12, Math.round(Math.min(cw, ch) * 0.5)) + "px Helvetica, Arial, sans-serif";
    ctx.fillText("♡", ctr.x, ctr.y);
  }
  const gCtr = centerOf(goal.r, goal.c);
  ctx.font = Math.max(15, Math.round(Math.min(cw, ch) * 0.66)) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("💖", gCtr.x, gCtr.y + 1);
  const pCtr = centerOf(player.r, player.c);
  ctx.font = Math.max(14, Math.round(Math.min(cw, ch) * 0.6)) + "px Helvetica, Arial, sans-serif";
  ctx.fillText("🥰", pCtr.x, pCtr.y + 1);
  ctx.restore();

  for (const k of ["up", "down", "left", "right"]) {
    const b = pad[k];
    roundRect(b.x1, b.y1, b.x2 - b.x1, b.y2 - b.y1, 10, "#FFFFFF", "#FF85B3", 2);
    ctx.save(); ctx.fillStyle = "#FF4D8D"; ctx.font = "bold 14px Helvetica, Arial, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.fillText(b.sym, (b.x1 + b.x2) / 2, (b.y1 + b.y2) / 2 + 1); ctx.restore();
  }
}

function drawLevelDone() {
  roundRect(48, 170, W - 96, 305, 22, "#FFFFFF", "#FF4D8D", 3);
  ctx.save(); ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.font = "44px Helvetica, Arial, sans-serif"; ctx.fillText("💋😘", W / 2, 228);
  ctx.fillStyle = "#5C162E"; ctx.font = "bold 22px Helvetica, Arial, sans-serif"; ctx.fillText("MWAH! Level " + (lvlIdx + 1) + " Beat!", W / 2, 282);
  ctx.fillStyle = "#8A3B56"; ctx.font = "14px Helvetica, Arial, sans-serif"; ctx.fillText("Next: " + LEVELS[lvlIdx + 1].name, W / 2, 340);
  ctx.restore();
  roundRect(nextBtn.x1, nextBtn.y1, nextBtn.x2 - nextBtn.x1, nextBtn.y2 - nextBtn.y1, 13, "#FF4D8D");
  ctx.save(); ctx.fillStyle = "#FFFFFF"; ctx.font = "bold 15px Helvetica, Arial, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText("Next Level ♡", W / 2, (nextBtn.y1 + nextBtn.y2) / 2); ctx.restore();
}

function drawWon() {
  winTick += 1;
  const spots = [
    [36, 36, "💋", 30, -0.2], [130, 30, "MWAH!", 18, 0.14], [260, 28, "😘", 30, 0.08],
    [390, 32, "MWAH!", 18, -0.16], [484, 38, "💋", 30, 0.2],
    [28, 220, "MWAH!", 17, -0.18], [492, 220, "😘", 30, 0.16],
    [28, 410, "💋", 30, 0.14], [492, 410, "MWAH!", 17, -0.18],
    [40, 616, "💋", 32, -0.18], [148, 624, "MWAH!", 18, 0.12], [260, 626, "😘", 32, 0.0],
    [372, 624, "MWAH!", 18, -0.12], [480, 616, "💋", 32, 0.2],
  ];
  ctx.save(); ctx.textAlign = "center"; ctx.textBaseline = "middle";
  spots.forEach((s, i) => {
    ctx.save(); ctx.translate(s[0], s[1] + Math.sin(winTick * 0.09 + i) * 4); ctx.rotate(s[4]);
    if (s[2] === "MWAH!") { ctx.fillStyle = "#FF4D8D"; ctx.font = "900 " + s[3] + "px Helvetica, Arial, sans-serif"; }
    else ctx.font = s[3] + "px Helvetica, Arial, sans-serif";
    ctx.fillText(s[2], 0, 0); ctx.restore();
  });
  ctx.restore();

  roundRect(46, 86, W - 92, 412, 24, "rgba(255,255,255,0.95)", "#FF4D8D", 3);
  ctx.save(); ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.font = "44px Helvetica, Arial, sans-serif"; ctx.fillText("💋 MWAH 😘", W / 2, 146);
  ctx.fillStyle = "#5C162E"; ctx.font = "bold 17px Helvetica, Arial, sans-serif";
  wrapLines(WIN_MSG, W - 128).forEach((ln, idx) => ctx.fillText(ln, W / 2, 225 + idx * 25));
  ctx.fillStyle = "#FF4D8D"; ctx.font = "bold 12px Helvetica, Arial, sans-serif";
  ctx.fillText("Tap anywhere for extra kisses & MWAH!", W / 2, 456);
  ctx.restore();

  roundRect(againBtn.x1, againBtn.y1, againBtn.x2 - againBtn.x1, againBtn.y2 - againBtn.y1, 13, "#FF4D8D");
  ctx.save(); ctx.fillStyle = "#FFFFFF"; ctx.font = "bold 14px Helvetica, Arial, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText("Play Maze Again ♡", W / 2, (againBtn.y1 + againBtn.y2) / 2); ctx.restore();
}

function loop() {
  tick += 1;
  ctx.save(); ctx.fillStyle = "#FFF0F5"; ctx.fillRect(0, 0, W, H);
  if (state === "select") drawSelect();
  else if (state === "playing") drawPlaying();
  else if (state === "level_done") drawLevelDone();
  else if (state === "won") {
    drawWon();
    if (tick % 11 === 0) kisses.push(new KissItem());
  }
  kisses = kisses.filter((k) => { const ok = k.update(); k.draw(); return ok; });
  ctx.restore();
  requestAnimationFrame(loop);
}
loop();
</script>
</body>
</html>
"""

if mode == "💖 Little Heart Catcher":
    components.html(html_heart_catcher, height=670, scrolling=False)
else:
    components.html(html_maze_game