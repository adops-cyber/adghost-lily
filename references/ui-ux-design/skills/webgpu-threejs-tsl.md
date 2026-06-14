# WebGPU + Three.js (TSL) — advanced 3D / GPU heroes (merged into Lily)

Source: https://github.com/dgreenheck/webgpu-claude-skill (Three.js WebGPU + TSL skill). Install upstream: `npx skills add https://github.com/dgreenheck/webgpu-claude-skill --skill webgpu-threejs-tsl`. Pairs with Lily's `../3D_MOTION_SYSTEM.md`.

**When Lily uses it:** only when a hero/section genuinely needs GPU-accelerated 3D, particles, water/terrain, or shader effects — never as decoration (Impeccable + the website speed principle).

## Current API (matters — training data is often stale)
- Import from `three/webgpu` and `three/tsl`. TSL = node-based shaders written in JavaScript (no GLSL/WGSL strings); the same TSL runs on WebGPU and falls back to WebGL.
- Three.js **r171+** stable TSL; **r178+**: `PI2`→`TWO_PI`, `transformedNormalView/World`→`normalView/World`.
- Browsers: Chrome/Edge 113+, Firefox (flag), Safari (preview).

```javascript
import * as THREE from 'three/webgpu';
import { color, time, oscSine, Fn, float, normalWorld, cameraPosition, positionWorld } from 'three/tsl';

const renderer = new THREE.WebGPURenderer();
await renderer.init();

const material = new THREE.MeshStandardNodeMaterial();
material.colorNode = color(0x0066ff);
// animated fresnel rim
material.emissiveNode = Fn(() => {
  const viewDir = cameraPosition.sub(positionWorld).normalize();
  const fresnel = float(1).sub(normalWorld.dot(viewDir).saturate()).pow(3);
  return color(0x00ffff).mul(fresnel).mul(oscSine(time));
})();
```

Covers: WebGPU renderer setup, TSL node materials (`colorNode`/`roughnessNode`/`positionNode`…), GPU compute (storage/instanced buffers, workgroups, atomics), post-processing (bloom, blur, FXAA, DoF), `wgslFn()` hybrid, and **device-loss handling**.

## Non-negotiable gating (Lily enforces)
- Lazy-load the 3D bundle; never block first paint.
- Honor `prefers-reduced-motion` and provide a static poster fallback.
- Detect WebGPU support → fall back to WebGL/Three or the poster; handle device loss/recovery.
- Set a perf/FPS budget; test on mid mobile. Isolate in a leaf component with proper teardown (dispose geometries/materials/renderer).
