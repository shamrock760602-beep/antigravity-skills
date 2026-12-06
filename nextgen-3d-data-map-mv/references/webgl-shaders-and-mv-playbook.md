# NEXT GEN 原生 WebGL 著色器、空間脫敏與 16 章 MV 技術手冊

整理自 `popolab-tw/next-gen` 實戰骨幹（零 Three.js / Mapbox 依賴，自定義 4×4 `uMVP`）。

---

## 一、四大原生 WebGL GLSL 著色器核心範本

### 1. 地形網格（`VS_TER` / `FS_TER`）
```glsl
// VS_TER
attribute vec3 aPos, aNorm; attribute float aVeg;
uniform mat4 uMVP; uniform float uExag;
varying float vElev, vVeg; varying vec3 vNorm;
void main() {
  vElev = aPos.z; vVeg = aVeg;
  vNorm = normalize(vec3(aNorm.x * uExag, aNorm.y * uExag, max(aNorm.z, 0.08)));
  gl_Position = uMVP * vec4(aPos.x, aPos.y, aPos.z * uExag, 1.0);
}
// FS_TER
precision mediump float;
uniform vec3 uSunDir, uFogColor; uniform float uC, uFog, uDark;
varying float vElev, vVeg; varying vec3 vNorm;
void main() {
  float diff = clamp(dot(normalize(vNorm), normalize(uSunDir)), 0.0, 1.0);
  vec3 gray = mix(vec3(0.08, 0.09, 0.11), vec3(0.24, 0.27, 0.31), vElev);
  vec3 col = mix(gray, mix(gray, vec3(0.09, 0.19, 0.16), vVeg * 0.75), uC) * (0.28 + 0.72 * diff);
  if (uDark < 0.5) col = mix(vec3(0.86, 0.87, 0.85), vec3(0.68, 0.73, 0.70), vElev) * (0.65 + 0.35 * diff);
  gl_FragColor = vec4(mix(col, uFogColor, clamp((1.0 - vElev) * uFog * 0.45, 0.0, 0.65)), 1.0);
}
```

### 2. 向量線條與切片邊框（`VS_LINE` / `FS_FLAT`）
```glsl
// VS_LINE
attribute vec3 aPos; uniform mat4 uMVP; uniform float uExag, uSliceZ, uUseSliceZ;
void main() { gl_Position = uMVP * vec4(aPos.x, aPos.y, mix(aPos.z * uExag, uSliceZ, uUseSliceZ), 1.0); }
// FS_FLAT
precision mediump float; uniform vec4 uColor;
void main() { gl_FragColor = uColor; }
```

### 3. 光點粒子雲（`VS_PT` / `FS_PT`）
```glsl
// VS_PT
attribute vec2 aXY; attribute float aZ0, aZ1, aD, aAlpha, aSel; attribute vec3 aColor;
uniform mat4 uMVP; uniform float uT, uPtSize, uBeatPulse;
varying vec3 vColor; varying float vAlpha, vSel;
float easeCubic(float t) { return t < 0.5 ? 4.0*t*t*t : 1.0 - pow(-2.0*t+2.0, 3.0)/2.0; }
void main() {
  float localT = clamp((uT - aD) / max(1.0 - aD, 0.001), 0.0, 1.0);
  gl_Position = uMVP * vec4(aXY, mix(aZ0, aZ1, easeCubic(localT)), 1.0);
  gl_PointSize = uPtSize * clamp(3.2 / max(gl_Position.w, 0.4), 0.65, 2.6) * (1.0 + uBeatPulse * 0.45 + aSel * 0.85);
  vColor = aColor; vAlpha = aAlpha; vSel = aSel;
}
// FS_PT
precision mediump float; uniform float uBloom, uOpacity;
varying vec3 vColor; varying float vAlpha, vSel;
void main() {
  float d = length(gl_PointCoord - vec2(0.5)) * 2.0;
  if (d > 1.0) discard;
  float core = 1.0 - smoothstep(0.18, 0.52, d);
  float halo = (1.0 - smoothstep(0.25, 1.0, d)) * 0.45 * uBloom;
  float ring = vSel > 0.5 ? smoothstep(0.62, 0.72, d) * (1.0 - smoothstep(0.84, 0.96, d)) : 0.0;
  gl_FragColor = vec4(mix(vColor, vec3(1.0), core * 0.35 + ring * 0.7), clamp((core + halo + ring) * uOpacity * vAlpha, 0.0, 1.0));
}
```

### 4. 垂直光纖牽引線（`VS_STEM` / `FS_STEM`）
```glsl
// VS_STEM
attribute vec2 aXY; attribute float aZGround, aZ0, aZ1, aD, aEnd, aAlpha; attribute vec3 aColor;
uniform mat4 uMVP; uniform float uT, uStemOn; varying vec4 vC;
float easeCubic(float t) { return t < 0.5 ? 4.0*t*t*t : 1.0 - pow(-2.0*t+2.0, 3.0)/2.0; }
void main() {
  float localT = clamp((uT - aD) / max(1.0 - aD, 0.001), 0.0, 1.0);
  gl_Position = uMVP * vec4(aXY, mix(aZGround, mix(aZ0, aZ1, easeCubic(localT)), aEnd), 1.0);
  vC = vec4(aColor, mix(0.04, 0.58, aEnd) * uStemOn * aAlpha);
}
// FS_STEM
precision mediump float; varying vec4 vC;
void main() { if (vC.a < 0.002) discard; gl_FragColor = vC; }
```

---

## 二、4×4 相機矩陣（`YAW0 = 55°`）、PR 四段光譜與空間脫敏

- **`YAW0 = 55°` 理由**：台灣本島呈東北—西南走向，設 `YAW0 = 55 * DEG`、`PITCH0 = 42 * DEG` 自西南斜向俯瞰可同時展開西部走廊與中央山脈。
```javascript
const DEG = Math.PI / 180, YAW0 = 55 * DEG, PITCH0 = 42 * DEG;
function ease(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
function prToRgb(pr) {
  const stops = [[0,[0.00,0.90,1.00]],[40,[0.16,0.47,1.00]],[75,[0.62,0.30,0.92]],[90,[1.00,0.16,0.52]],[100,[1.00,0.24,0.00]]];
  const v = Math.max(0, Math.min(100, pr));
  for (let i = 0; i < stops.length - 1; i++) {
    const [p0, c0] = stops[i], [p1, c1] = stops[i + 1];
    if (v <= p1) { const t = (v - p0) / (p1 - p0); return [c0[0]+(c1[0]-c0[0])*t, c0[1]+(c1[1]-c0[1])*t, c0[2]+(c1[2]-c0[2])*t]; }
  }
  return stops[stops.length - 1][1];
}
```
- **Python 人口密度加權空間脫敏 ＆ JS 二分搜尋試算**：僅記錄行政區／層級，依 WorldPop 網格加權抽樣並加 `random.uniform(-0.0022, 0.0022)` 擾動；以 32 次二分搜尋（`lo=25000, hi=1200000`）求解現金流歸零之門檻月收入再內插 PR。

---

## 三、16 章 MV 工作流與 165 BPM `BEAT_CUE_SHEET` 準則
- **時間軸**：`MV_BPM = 165`（`BEAT_SEC = 60 / 165 ≈ 0.3636s`），`BEAT_CUE_SHEET` 控制 `beat / bar / mode / yaw / pitch / zoom / captionZh / captionEn`；16 章迭代涵蓋「Ch00 零影片 AI 定錨 ➔ Ch03 `Bebas Neue` + `tabular-nums` ➔ Ch04 選擇性去色 ➔ Ch11 版面減法 ➔ Ch12 `performance.now()` 單一基準防漂移 ➔ Ch14 無損 9:16 短影音 ➔ Ch15 人機審美協作」。
- **核心設計準則**：① 先骨架後皮肉；② 數值具象化指令（如 `220ms` 衰減）；③ 中文閱讀節奏 `<= 6 字/秒`；④ 非焦點背景低飽和去色；⑤ 運鏡焦點連續滑移；⑥ 嚴禁逐幀累加 `dt`。
