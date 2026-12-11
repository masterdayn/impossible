# IMPOSSIBLE SDK / 0.1 experimental — IMPOSSIBLE 0.9
Six original independent JavaScript modules; no external runtime dependencies. Browser classic scripts (ordered) or Node for the mathematical modules. This is a prototype SDK, not a published npm package.

## Modules and API
- `sdk/math.js`: `ImpossibleSDK.math` — hash, seeded random, vector operations, camera transform, near-plane clipping, perspective projection.
- `sdk/geometry.js`: `ImpossibleSDK.geometry.make(kind, seed, detail)` returns vertices, faces, edges; `transform(mesh, time, scale, center)`, `project4(point, angle)`.
- `sdk/fractal.js`: `ImpossibleSDK.fractal.tetrahedron(order, seed)` recursively generates 4^order tetrahedra; order 0–5.
- `sdk/world.js`: `ImpossibleSDK.world.create(seed)`, `go(state,index)`, `move(camera,forward,side,dt)`, `signature(seed,index)`; four rooms unlock the fifth.
- `sdk/optics.js`: `ImpossibleSDK.optics.create(canvas)` returns `resize()`, `draw(state,time,energy)` and backend metadata. Software perspective and painter sorting, not a GPU depth buffer or physically based renderer.
- `sdk/sound.js`: `ImpossibleSDK.sound.create()` returns `start()`, `update(index,camera)`, `stop()` and enabled state. Stereo panning and distance attenuation, no full spatial HRTF.

Example (load scripts in index.source.html order):
```js
const state = ImpossibleSDK.world.create(42);
const renderer = ImpossibleSDK.optics.create(document.querySelector('canvas'));
renderer.resize();
renderer.draw(state, 0, 1);
```

## Exhibition
MUSEUM from the journey or Infinite Exhibition from the atlas panel. WASD / arrow keys, drag to look, touch movement buttons. Walk around the plinth to the rear portal or select a room. Atelier includes light energy, seed mutation, pause, PNG export and up to 40 local capsules. The capsules store seed, room, discovered rooms and simulation time (not camera, energy or audio). Reduced motion defaults to paused, audio is opt-in. The exhibition retains prior modules.

## Build and deployment
`python build.py` regenerates the standalone `index.html` from the modular source. Upload index.html to static hosting; other files are source and tests, not runtime requirements. No external API, CDN, backend or installation required. Test: `for f in tests/*.test.js; do node "$f"; done`.

## Research references, not bundled dependencies
- https://github.com/patriciogonzalezvivo/lygia — modular shader architecture
- https://threejs.org/manual/pages/webgpurenderer — WebGPU and TSL
- https://github.com/regl-project/regl — functional GPU rendering
- https://github.com/henryseg/non-euclidean_VR — alternative spatial geometry
- https://github.com/matt-k-wong/WebGL-Mandelbulb — 3D fractal rendering
No source code from these projects is bundled in the new SDK. The gallery is Euclidean with teleport transitions, not hyperbolic ray tracing. The same room shell is reused with different procedural works and accent palettes. GPU rendering, true mirror reflections and full spatial audio are future work.

## Validation and limitations
Six Node suites passed. Chromium desktop 1440x900 and simulated mobile 390x844 verified the five room transitions, PNG download, session capsule creation and re-entry into Dream Machine, Reality Hacker and Synthetic Life. Browser tests used inline HTML because file navigation was restricted. Persistent storage across reload, real-host performance, audio perception and Safari on physical devices remain to verify.

## SDK 0.2 — Experimental Physics (IMPOSSIBLΞ 1.0)

Tre nuovi moduli originali, utilizzabili come script classici o con `require()` in Node. Nessuna libreria esterna necessaria.

### `sdk/hyperspace.js`
- `ImpossibleSDK.hyperspace.mobius(z, a)` — traslazione del disco unitario, coordinate `[x,y]`, norma di `a` strettamente minore di 1.
- `geodesic(a,b,n=24)` — campioni equidistanti in distanza iperbolica, estremi interni al disco.
- `distance(a,b)` — distanza nel disco di Poincaré (curvatura -1).
- `lattice(rings=9,sectors=24)` — rete decorativa di segmenti geodetici; non tassellazione regolare iperbolica.

### `sdk/fluid.js`
- `new ImpossibleSDK.fluid.Fluid(w=112,h=80)` — griglia periodica, velocità e tre campi di pigmento Float32.
- `add(x,y,dx,dy,color,radius=5)` — iniezione a coordinate normalizzate, velocità in celle/s, pigmento RGB normalizzato, raggio in celle (intero positivo).
- `step(dt=1/30,decay=.985)` — advezione semi-lagrangiana e proiezione approssimata di pressione; `project(iter=12)` e `clear()`.
- Modello artistico 2D: dissipativo, non conservativo, non validato per simulazioni ingegneristiche.

### `sdk/field.js`
- `new ImpossibleSDK.field.Field(n=6000,seed=1)` — sistema deterministico con posizione e velocità in array tipizzati.
- `step(dt,t,energy=1,px=0,py=0,force=0)` — integrazione di un campo dinamico classico con perturbazione locale.
- `reset()` — ripristina il seme. Non è un simulatore quantistico.

### Integrazione
`physics/controller.js` gestisce la scena Canvas, gli ingressi da viaggio e atlante, il ciclo di vita, i parametri, la pausa, il cinema e l'export PNG. `physics/style.css` è isolato tramite `#epWorld`. Il markup in `physics/view.html` è riportato in `index.source.html`.

### Riferimenti teorici
- https://mathworld.wolfram.com/PoincareHyperbolicDisk.html
- Jos Stam, Stable Fluids (SIGGRAPH 1999), DOI: 10.1145/311535.311548
- https://github.com/PavelDoGreat/WebGL-Fluid-Simulation (riferimento visivo; nessun codice importato).

### Test
`node tests/physics.test.js`: isometria, estremi e campionamento delle geodetiche, riduzione numerica della divergenza, finitezza del fluido e determinismo del campo. Eseguire anche le sei suite precedenti.
