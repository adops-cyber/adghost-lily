# 3D Animation & Motion System — Claude Rules

## When User Wants 3D Website

First ask: "What kind of 3D?"
- Card flips, tilts, depth shadows? → CSS 3D + Framer Motion
- 3D product models, immersive scenes? → R3F + Three.js
- Scroll-driven 3D narrative? → GSAP + CSS 3D

## CSS 3D Transforms (Lightweight)

### Required Setup
```css
.container { perspective: 1000px; }
.child { transform-style: preserve-3d; }
.face { backface-visibility: hidden; }
```

### Framer Motion 3D Transforms
Framer Motion supports `rotateX`, `rotateY`, `rotateZ`, `transformPerspective`, `z` natively.

```tsx
<motion.div
  style={{ transformStyle: "preserve-3d", perspective: 1000 }}
  whileHover={{ rotateY: 10, rotateX: -5, translateZ: 50 }}
  transition={{ duration: 0.4, ease: [0.23, 1, 0.32, 1] }}
>
```

### 3D Card Flip
```tsx
<motion.div
  initial={{ rotateY: 0 }}
  whileHover={{ rotateY: 180 }}
  transition={{ duration: 0.6, ease: "easeInOut" }}
  style={{ transformStyle: "preserve-3d" }}
>
  <div className="front">Front</div>
  <div className="back" style={{ backfaceVisibility: "hidden", transform: "rotateY(180deg)" }}>
    Back
  </div>
</motion.div>
```

## R3F (True 3D/WebGL)

### When to Use
- 3D product models (shoes, cars, electronics)
- Immersive landing pages with 3D scenes
- Interactive 3D data visualization
- 3D art installations

### Installation
```bash
npm install three @react-three/fiber @react-three/drei
npm install framer-motion-3d  # for animating R3F with Framer Motion
```

### Basic R3F Scene
```tsx
import { Canvas } from "@react-three/fiber";
import { OrbitControls, Environment } from "@react-three/drei";

<Canvas camera={{ position: [0, 0, 5], fov: 45 }}>
  <ambientLight intensity={0.5} />
  <directionalLight position={[5, 5, 5]} />
  <mesh>
    <boxGeometry args={[1, 1, 1]} />
    <meshStandardMaterial color="#ff6b6b" />
  </mesh>
  <OrbitControls />
  <Environment preset="city" />
</Canvas>
```

### Framer Motion 3D with R3F
```tsx
import { motion } from "framer-motion-3d";

<motion.mesh
  whileHover={{ scale: 1.1 }}
  whileTap={{ scale: 0.9 }}
  transition={{ type: "spring", stiffness: 100, damping: 10 }}
>
  <boxGeometry args={[1, 1, 1]} />
  <meshStandardMaterial color="#4ecdc4" />
</motion.mesh>
```

### R3F Performance Rules
- Use `<Instances>` for repeated geometry
- Use `<BakeShadows>` for static shadows
- Use `<AdaptiveDpr>` for dynamic pixel ratio
- Use `<Suspense>` with `<Loader>` for async assets
- Use Draco compression for 3D models
- Disable shadows on mobile if FPS drops

## GSAP (Complex Timeline 3D)

### Scroll-Driven 3D
```tsx
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

gsap.to(".cube", {
  rotateX: 360,
  rotateY: 360,
  scrollTrigger: {
    trigger: ".container",
    start: "top top",
    end: "bottom bottom",
    scrub: 1,
  }
});
```

## 3D Anti-Patterns (Additional to Base 41)

- Never 3D without `transform-style: preserve-3d` on parent
- Never 3D without `perspective` on container
- Never heavy R3F on mobile without `PerformanceMonitor`
- Never 3D without `prefers-reduced-motion` support
- Never unoptimized 3D models (use Draco, LOD)
- No loading state for 3D assets
- Excessive draw calls without merging geometries

## Decision Table

| Effect | Tool | Bundle Size |
|--------|------|-------------|
| Card flips, tilts | Framer Motion 3D | ~30KB |
| 3D carousels | CSS 3D + Framer Motion | ~30KB |
| Product models | R3F + Three.js | ~200KB+ |
| Immersive scenes | R3F + custom shaders | ~300KB+ |
| Scroll 3D narrative | GSAP + ScrollTrigger | ~80KB |

## Integration with Base Design System
- 41 anti-patterns still apply
- OKLCH colors still apply
- Typography rules still apply
- 8-state discipline still applies
- Always provide mobile fallback (disable 3D transforms)
- Always respect `prefers-reduced-motion`

## 3D Token Additions
```css
:root {
  --3d-perspective: 1000px;
  --3d-perspective-origin: center;
  --3d-rotate-duration: 0.6s;
  --3d-tilt-max: 10deg;
  --3d-depth-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  --3d-transition: transform 0.5s cubic-bezier(0.23, 1, 0.32, 1);
}
```
