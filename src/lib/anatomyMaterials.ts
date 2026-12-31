import * as THREE from "three";

type Tissue = "skin" | "muscle" | "bone" | "organ" | "cell" | "nerve";
const textures = new Map<Tissue, { color: THREE.DataTexture; rough: THREE.DataTexture; normal: THREE.DataTexture }>();

// Periodic value noise keeps the texture seamless at UV boundaries.
function noise(u: number, v: number, n: number) {
  const x = u * n, y = v * n;
  const ix = Math.floor(x), iy = Math.floor(y);
  const sx = x - ix, sy = y - iy;
  const a = sx * sx * (3 - 2 * sx), b = sy * sy * (3 - 2 * sy);
  const hash = (i: number, j: number) => {
    const z = Math.sin(((i % n + n) % n) * 127.1 + ((j % n + n) % n) * 311.7) * 43758.5453;
    return z - Math.floor(z);
  };
  return THREE.MathUtils.lerp(
    THREE.MathUtils.lerp(hash(ix, iy), hash(ix + 1, iy), a),
    THREE.MathUtils.lerp(hash(ix, iy + 1), hash(ix + 1, iy + 1), a), b,
  );
}

function maps(kind: Tissue) {
  const cached = textures.get(kind);
  if (cached) return cached;
  const size = 128, count = size * size;
  const heights = new Float32Array(count);
  const color = new Uint8Array(count * 4), rough = new Uint8Array(count * 4), normal = new Uint8Array(count * 4);
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const u = x / size, v = y / size, i = y * size + x, k = i * 4;
    const broad = noise(u, v, 8), fine = noise(u, v, 64);
    const fiber = 0.5 + 0.5 * Math.sin(2 * Math.PI * (u * 28 + noise(u, v, 4) * 0.8));
    const h = kind === "muscle" ? fiber * 0.65 + fine * 0.15 : broad * 0.35 + fine * 0.65;
    heights[i] = h;
    const shade = 232 + 17 * broad + (kind === "muscle" ? 5 * fiber : 2 * fine);
    color.set([shade, shade - (kind === "skin" ? 2 * broad : 0), shade - (kind === "skin" ? 3 * broad : 0), 255], k);
    const r = Math.round(190 + 50 * h);
    rough.set([r, r, r, 255], k);
  }
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const at = (a: number, b: number) => heights[((b + size) % size) * size + (a + size) % size];
    const n = new THREE.Vector3((at(x - 1, y) - at(x + 1, y)) * 0.6,
      (at(x, y - 1) - at(x, y + 1)) * 0.6, 1).normalize();
    normal.set([Math.round((n.x * 0.5 + 0.5) * 255), Math.round((n.y * 0.5 + 0.5) * 255),
      Math.round((n.z * 0.5 + 0.5) * 255), 255], (y * size + x) * 4);
  }
  const texture = (data: Uint8Array) => {
    const t = new THREE.DataTexture(data, size, size, THREE.RGBAFormat);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.magFilter = THREE.LinearFilter;
    t.minFilter = THREE.LinearMipMapLinearFilter;
    t.generateMipmaps = true;
    t.needsUpdate = true;
    return t;
  };
  const result = { color: texture(color), rough: texture(rough), normal: texture(normal) };
  result.color.colorSpace = THREE.SRGBColorSpace;
  textures.set(kind, result);
  return result;
}

export function tissueMaterial(kind: Tissue, color: THREE.ColorRepresentation) {
  const t = maps(kind);
  const soft = kind === "skin" || kind === "organ" || kind === "muscle";
  const material = new THREE.MeshPhysicalMaterial({
    color, map: t.color, roughnessMap: t.rough, normalMap: t.normal,
    normalScale: new THREE.Vector2().setScalar(kind === "muscle" ? 0.48 : 0.22),
    roughness: kind === "cell" ? 0.4 : kind === "bone" ? 0.8 : 0.68,
    metalness: 0, clearcoat: kind === "cell" ? 0.2 : 0.03, clearcoatRoughness: 0.65,
  });
  // Approximate light transmission at thin, backlit edges. This does not
  // simulate volumetric subsurface scattering.
  if (soft) material.onBeforeCompile = (shader) => {
    shader.fragmentShader = shader.fragmentShader.replace("#include <opaque_fragment>", `
      #if NUM_DIR_LIGHTS > 0
        float tissueRim = pow(1.0 - saturate(dot(normal, normalize(vViewPosition))), 3.0);
        for (int tissueLight = 0; tissueLight < NUM_DIR_LIGHTS; tissueLight++) {
          float backLight = saturate(dot(-normal, directionalLights[tissueLight].direction));
          outgoingLight += diffuseColor.rgb * vec3(0.28, 0.11, 0.065)
            * tissueRim * backLight * directionalLights[tissueLight].color;
        }
      #endif
      #include <opaque_fragment>
    `);
  };
  material.customProgramCacheKey = () => soft ? "tissue-soft-v1" : "tissue-hard-v1";
  return material;
}
