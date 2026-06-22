# 🎬 3D Animation & Motion System v2.0

<tldr>Use real 3D/WebGL only when spatial depth is the actual goal; default to lightweight CSS/Framer motion otherwise.</tldr>

> **When the user wants 3D websites — not just flat UI animations, but spatial depth, perspective, WebGL scenes, and immersive experiences.**

## The 3D Decision Tree

```
User wants 3D effects?
    │
    ├── CSS 3D Transforms (perspective, rotateX/Y, translateZ)
    │   → Card flips, 3D carousels, tilt effects, depth shadows
    │   → Lightweight, no WebGL, works everywhere
    │   → Use: Framer Motion (motion.div with rotateX/Y) or pure CSS
    │
    ├── True 3D Scenes (meshes, lights, materials, cameras)
    │   → Product configurators, immersive landing pages, 3D art
    │   → WebGL-based, heavier, more powerful
    │   → Use: React Three Fiber (R3F) + Three.js
    │
    └── Complex Timeline Animations (scroll-driven, sequenced)
        → Scroll-triggered 3D narratives, parallax depth
        → Precise control, timeline-based
        → Use: GSAP + ScrollTrigger
```

---

## Tier 1: CSS 3D Transforms (Lightweight 3D)

### When to Use
- 3D card flips and hover tilts
- 3D carousels and galleries
- Perspective-based depth effects
- Product card rotations
- Any "3D feel" without actual 3D geometry

### Framer Motion 3D Transforms

Framer Motion supports full 3D CSS transforms natively: `rotateX`, `rotateY`, `rotateZ`, `transformPerspective`, `z` translation.

```tsx
import { motion } from "framer-motion";

// 3D Card Flip
<motion.div
  initial={{ rotateY: 0 }}
  whileHover={{ rotateY: 180 }}
  transition={{ duration: 0.6, ease: "easeInOut" }}
  style={{ transformStyle: "preserve-3d", perspective: 1000 }}
>
  <div className="front">Front</div>
  <div className="back" style={{ backfaceVisibility: "hidden", transform: "rotateY(180deg)" }}>
    Back
  </div>
</motion.div>

// 3D Tilt on Hover
<motion.div
  whileHover={{
    rotateX: 5,
    rotateY: -5,
    translateZ: 50,
    transition: { duration: 0.3, ease: "easeOut" }
  }}
  style={{ transformStyle: "preserve-3d", perspective: 800 }}
>
  Content with depth
</motion.div>

// Perspective Container
<motion.div
  style={{ perspective: 1200 }}
>
  <motion.div
    initial={{ rotateY: -30, opacity: 0 }}
    animate={{ rotateY: 0, opacity: 1 }}
    transition={{ duration: 0.8, ease: [0.23, 1, 0.32, 1] }}
    style={{ transformStyle: "preserve-3d" }}
  >
    3D entrance animation
  </motion.div>
</motion.div>
```

### Pure CSS 3D (No Library)

```css
/* 3D Card with perspective */
.card-container {
  perspective: 1000px;
}

.card {
  transform-style: preserve-3d;
  transition: transform 0.6s cubic-bezier(0.23, 1, 0.32, 1);
}

.card:hover {
  transform: rotateY(180deg);
}

.card-face {
  backface-visibility: hidden;
  position: absolute;
  inset: 0;
}

.card-back {
  transform: rotateY(180deg);
}

/* 3D Tilt Effect */
.tilt-card {
  transform: perspective(1000px) rotateX(var(--rotateX, 0deg)) rotateY(var(--rotateY, 0deg));
  transition: transform 0.3s ease-out;
}

/* Depth Shadow (simulates Z-depth) */
.depth-shadow {
  transform: perspective(600px) rotateX(20deg);
  box-shadow: 
    0 20px 50px rgba(0, 0, 0, 0.3),
    0 10px 20px rgba(0, 0, 0, 0.2);
}
```

### CSS 3D Best Practices

| Property | Purpose | Value |
|----------|---------|-------|
| `perspective` | Sets viewing distance | 600px-1500px (lower = more dramatic) |
| `perspective-origin` | Sets vanishing point | `center`, `top`, `50% 0%` |
| `transform-style: preserve-3d` | Allows children to be 3D | Required on parent |
| `backface-visibility: hidden` | Hides back of flipped elements | For card flips |
| `rotateX/Y/Z` | Rotation axes | Degrees or radians |
| `translateZ` | Depth movement | Positive = closer, negative = farther |

---

## Tier 2: React Three Fiber (True 3D/WebGL)

### When to Use
- 3D product models (shoes, cars, electronics)
- Immersive landing pages with 3D scenes
- Interactive 3D data visualization
- 3D art installations
- Virtual showrooms

### Installation

```bash
# Core 3D stack
npm install three @react-three/fiber @react-three/drei

# Animation (choose one)
npm install framer-motion-3d        # Framer Motion for R3F
# OR
npm install @react-spring/three     # React Spring for R3F
```

### Basic R3F Scene

```tsx
import { Canvas } from "@react-three/fiber";
import { OrbitControls, Environment, ContactShadows } from "@react-three/drei";

export function Scene3D() {
  return (
    <Canvas
      camera={{ position: [0, 0, 5], fov: 45 }}
      style={{ height: "100vh", width: "100vw" }}
    >
      {/* Lighting */}
      <ambientLight intensity={0.5} />
      <directionalLight position={[5, 5, 5]} intensity={1} />
      <spotLight position={[-5, 5, 0]} angle={0.3} intensity={0.8} />

      {/* 3D Objects */}
      <mesh rotation={[0.5, 0.5, 0]}>
        <boxGeometry args={[1, 1, 1]} />
        <meshStandardMaterial color="#ff6b6b" roughness={0.3} metalness={0.1} />
      </mesh>

      {/* Ground shadow */}
      <ContactShadows position={[0, -1, 0]} opacity={0.4} scale={10} />

      {/* Environment */}
      <Environment preset="city" />

      {/* Controls */}
      <OrbitControls enableZoom={true} enablePan={false} />
    </Canvas>
  );
}
```

### Framer Motion 3D (R3F Integration)

```tsx
import { motion } from "framer-motion-3d";
import { useMotionValue, useTransform } from "framer-motion";

export function Animated3DModel() {
  const x = useMotionValue(0);
  const rotateY = useTransform(x, [-100, 100], [-45, 45]);

  return (
    <motion.mesh
      position-x={x}
      rotation-y={rotateY}
      whileHover={{ scale: 1.1 }}
      whileTap={{ scale: 0.9 }}
      transition={{ type: "spring", stiffness: 100, damping: 10 }}
    >
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial color="#4ecdc4" />
    </motion.mesh>
  );
}

// Animate R3F groups
<motion.group
  animate={{ y: [0, 0.5, 0] }}
  transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
>
  <mesh>
    <sphereGeometry args={[0.5, 32, 32]} />
    <meshStandardMaterial color="#ffe66d" />
  </mesh>
</motion.group>
```

### R3F + Scroll (Scroll-Driven 3D)

```tsx
import { useScroll, useTransform } from "framer-motion";
import { useFrame } from "@react-three/fiber";

export function ScrollDriven3D() {
  const { scrollYProgress } = useScroll();
  const rotateY = useTransform(scrollYProgress, [0, 1], [0, Math.PI * 2]);
  const scale = useTransform(scrollYProgress, [0, 0.5, 1], [1, 1.5, 1]);

  return (
    <motion.mesh
      rotation-y={rotateY}
      scale={scale}
    >
      <torusKnotGeometry args={[0.5, 0.2, 100, 16]} />
      <meshStandardMaterial color="#a8e6cf" wireframe />
    </motion.mesh>
  );
}
```

### R3F Performance Rules

```
□ Use <Instances> for repeated geometry (grass, particles, crowds)
□ Use <BakeShadows> for static shadows
□ Use <meshBounds> for hit testing optimization
□ Use <AdaptiveDpr> for dynamic pixel ratio
□ Use <Suspense> with <Loader> for async assets
□ Use <PerformanceMonitor> to detect low-end devices
□ Use <Decal> instead of multiple materials where possible
□ Use <Screwdriver> or <Simplify> for complex models
□ Disable shadows on mobile if FPS drops
□ Use <Preload> for textures and models
```

---

## Tier 3: GSAP (Complex Timeline 3D)

### When to Use
- Scroll-driven 3D narratives
- Complex sequenced 3D animations
- 3D parallax with multiple layers
- Precise timeline control over 3D transforms

### GSAP + ScrollTrigger 3D

```tsx
import { useRef, useLayoutEffect } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

export function Scroll3DNarrative() {
  const containerRef = useRef<HTMLDivElement>(null);

  useLayoutEffect(() => {
    const ctx = gsap.context(() => {
      // 3D rotation on scroll
      gsap.to(".cube", {
        rotateX: 360,
        rotateY: 360,
        scrollTrigger: {
          trigger: containerRef.current,
          start: "top top",
          end: "bottom bottom",
          scrub: 1,
        }
      });

      // Parallax depth layers
      gsap.utils.toArray(".depth-layer").forEach((layer, i) => {
        gsap.to(layer, {
          z: (i + 1) * 100,
          scrollTrigger: {
            trigger: containerRef.current,
            start: "top bottom",
            end: "bottom top",
            scrub: true,
          }
        });
      });
    }, containerRef);

    return () => ctx.revert();
  }, []);

  return (
    <div ref={containerRef} style={{ perspective: 1000, height: "300vh" }}>
      <div className="cube" style={{ transformStyle: "preserve-3d" }}>
        {/* 3D content */}
      </div>
    </div>
  );
}
```

---

## 3D Animation Decision Framework

### Question 1: What kind of 3D?

| Effect Type | Technology | Example |
|-------------|-----------|---------|
| Card flips, tilts, depth shadows | CSS 3D + Framer Motion | Product cards, portfolios |
| 3D carousel, rotating gallery | CSS 3D + Framer Motion | Image galleries, showcases |
| 3D text, perspective headers | CSS 3D + GSAP | Hero sections, landing pages |
| 3D product models | R3F + Three.js | E-commerce, configurators |
| Immersive 3D scenes | R3F + Three.js | Art installations, experiences |
| Scroll-driven 3D narrative | GSAP + ScrollTrigger + CSS 3D | Storytelling, portfolios |
| Particle systems, shaders | R3F + custom shaders | Backgrounds, effects |

### Question 2: Performance Budget?

| Budget | Recommendation |
|--------|---------------|
| < 50KB extra | CSS 3D transforms only |
| 50-200KB | Framer Motion + CSS 3D |
| 200KB-1MB | R3F (lazy loaded) + CSS 3D |
| > 1MB acceptable | Full R3F scene + GSAP |

### Question 3: Device Target?

| Device | Approach |
|--------|----------|
| Mobile-first | CSS 3D only, R3F as enhancement |
| Desktop-first | Full R3F, mobile fallback to CSS 3D |
| High-end only | Full WebGL, no fallback needed |

---

## 3D Anti-Patterns (Additional to Base 41)

| # | Anti-Pattern | Why Bad | Fix |
|---|-------------|---------|-----|
| 42 | 3D without `transform-style: preserve-3d` | Children flatten to 2D | Always set on parent |
| 43 | 3D without `perspective` | No depth illusion | Set perspective on container |
| 44 | Heavy R3F on mobile without detection | Crashes, battery drain | Use `PerformanceMonitor` |
| 45 | 3D text without fallbacks | Illegible on some devices | Provide 2D fallback |
| 46 | Unoptimized 3D models | Slow loading, jank | Use Draco compression, LOD |
| 47 | No loading state for 3D assets | Blank screen | Use `<Suspense>` + `<Loader>` |
| 48 | 3D without reduced-motion support | Motion sickness | Respect `prefers-reduced-motion` |
| 49 | Excessive draw calls | Low FPS | Merge geometries, use instances |
| 50 | Real-time shadows on mobile | Performance killer | Use baked shadows or disable |

---

## Integration with Unified Design System

### When User Says "I Want 3D Website"

```
1. Clarify: "What kind of 3D?"
   - Card flips and tilts? → CSS 3D + Framer Motion
   - 3D product models? → R3F + Three.js
   - Scroll-driven 3D? → GSAP + CSS 3D
   - Immersive scene? → Full R3F

2. Check performance budget
   - Mobile users? → CSS 3D primary, R3F enhancement
   - Desktop only? → Full R3F

3. Apply base design system rules
   - 41 anti-patterns still apply
   - OKLCH colors still apply
   - Typography rules still apply
   - 8-state discipline still applies

4. Add 3D-specific rules
   - 3D anti-patterns 42-50
   - Performance rules for chosen tech
   - Accessibility (reduced-motion)

5. Output
   - Component code
   - 3D scene code (if R3F)
   - tokens.css (with 3D vars)
   - Performance notes
```

### 3D Token Additions

```css
:root {
  /* 3D-specific tokens */
  --3d-perspective: 1000px;
  --3d-perspective-origin: center;
  --3d-rotate-duration: 0.6s;
  --3d-tilt-max: 10deg;
  --3d-depth-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  --3d-transition: transform 0.5s cubic-bezier(0.23, 1, 0.32, 1);
}
```

---

## Complete 3D Example: Product Card

```tsx
import { motion } from "framer-motion";

export function ProductCard3D({ product }) {
  return (
    <motion.div
      className="product-card-container"
      style={{ perspective: 1000 }}
      initial={{ opacity: 0, y: 50 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
    >
      <motion.div
        className="product-card"
        style={{ transformStyle: "preserve-3d" }}
        whileHover={{
          rotateY: 10,
          rotateX: -5,
          translateZ: 50,
          transition: { duration: 0.4, ease: [0.23, 1, 0.32, 1] }
        }}
      >
        {/* Front */}
        <div className="card-front">
          <img src={product.image} alt={product.name} />
          <h3>{product.name}</h3>
          <p>{product.price}</p>
        </div>

        {/* Depth shadow layer */}
        <motion.div
          className="card-shadow"
          style={{
            position: "absolute",
            inset: 0,
            transform: "translateZ(-1px)",
            background: "rgba(0,0,0,0.1)",
            filter: "blur(20px)",
          }}
        />
      </motion.div>
    </motion.div>
  );
}
```

```css
.product-card-container {
  perspective: 1000px;
  cursor: pointer;
}

.product-card {
  position: relative;
  transform-style: preserve-3d;
  transition: transform 0.5s cubic-bezier(0.23, 1, 0.32, 1);
  border-radius: var(--radius-lg);
  background: var(--color-paper);
  padding: var(--space-lg);
}

.product-card:hover {
  box-shadow: var(--3d-depth-shadow);
}

.card-front {
  transform: translateZ(20px);
  backface-visibility: hidden;
}

/* Responsive: disable 3D on mobile for performance */
@media (max-width: 768px) {
  .product-card-container {
    perspective: none;
  }
  .product-card {
    transform: none !important;
  }
}

/* Reduced motion */
@media (prefers-reduced-motion: reduce) {
  .product-card {
    transition: none;
    transform: none !important;
  }
}
```

---

## Summary

| Need | Tool | Bundle | Complexity |
|------|------|--------|------------|
| Card flips, tilts | Framer Motion 3D transforms | ~30KB | Low |
| 3D carousels | CSS 3D + Framer Motion | ~30KB | Low |
| Product models | R3F + Three.js | ~200KB+ | High |
| Immersive scenes | R3F + custom shaders | ~300KB+ | Very High |
| Scroll 3D narrative | GSAP + ScrollTrigger | ~80KB | Medium |

**Rule of thumb:** Start with CSS 3D + Framer Motion. Only upgrade to R3F when you need actual 3D geometry, lighting, and materials. Always provide fallbacks for mobile and reduced-motion.
