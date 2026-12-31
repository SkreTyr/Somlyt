import * as THREE from "three";

/** Gold, camera-aware markers matching the skeleton's anatomy markers. */
export function createAnatomyMarkers(parent: THREE.Object3D, parts: ReadonlyMap<string, THREE.Object3D>) {
  function texture(stops: [number, string][]) {
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 128;
    const ctx = canvas.getContext("2d")!;
    const gradient = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
    for (const [offset, color] of stops) gradient.addColorStop(offset, color);
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, 128, 128);
    return new THREE.CanvasTexture(canvas);
  }
  const haloMap = texture([[0, "#ffde59"], [0.1, "#ffcd28"], [0.22, "rgba(255,190,30,.5)"], [0.5, "rgba(255,170,0,.16)"], [1, "rgba(255,170,0,0)"]]);
  const dotMap = texture([[0, "#ffd640"], [0.82, "#ffc400"], [1, "rgba(255,196,0,0)"]]);
  parent.updateWorldMatrix(true, true);
  const markers = [...parts].map(([id, part]) => {
    const bounds = new THREE.Box3().setFromObject(part);
    const center = parent.worldToLocal(bounds.getCenter(new THREE.Vector3()));
    const base = THREE.MathUtils.clamp(bounds.getSize(new THREE.Vector3()).length() * 0.4, 0.14, 0.52);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({
      map: haloMap, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
    }));
    const dot = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotMap, transparent: true, depthWrite: false, depthTest: false }));
    halo.renderOrder = 2;
    dot.renderOrder = 3;
    halo.position.copy(center);
    dot.position.copy(center);
    halo.userData.part = dot.userData.part = id;
    parent.add(halo, dot);
    return { id, part, center, base, halo, dot };
  });
  const world = new THREE.Vector3(), direction = new THREE.Vector3(), front = new THREE.Vector3();
  return {
    update(camera: THREE.Camera, target: THREE.Vector3, active: string | null, time: number, homeDistance: number) {
      for (const marker of markers) {
        const { id, part, center, base, halo, dot } = marker;
        let visible = true;
        for (let obj: THREE.Object3D | null = part; obj; obj = obj.parent) {
          if (!obj.visible) { visible = false; break; }
        }
        halo.visible = dot.visible = visible;
        if (!visible) continue;
        world.copy(center);
        parent.localToWorld(world);
        const selected = id === active;
        const shrink = Math.pow(THREE.MathUtils.clamp(camera.position.distanceTo(world) / homeDistance, 0.16, 1), 1.3);
        const pulse = 1 + 0.08 * Math.sin(time * 3);
        const size = base * shrink * pulse * (selected ? 1.3 : 1);
        halo.scale.set(size, size, 1);
        dot.scale.set(size * 0.34, size * 0.34, 1);
        const fade = active && !selected ? 1 - 0.78 * Math.min(1, target.distanceTo(world) / 2.2) : 1;
        halo.material.opacity = (selected ? 0.9 : 0.5 + 0.12 * Math.sin(time * 3)) * fade;
        dot.material.opacity = selected ? 1 : Math.max(0.12, fade);
        direction.copy(camera.position).sub(world).normalize().multiplyScalar(base * 0.22);
        front.copy(world).add(direction);
        dot.position.copy(parent.worldToLocal(front));
      }
    },
    pick(ray: THREE.Raycaster) {
      const sprites = markers.filter(m => m.halo.visible).map(m => m.dot);
      return ray.intersectObjects(sprites, false)[0]?.object.userData.part as string | undefined;
    },
    dispose() {
      for (const { halo, dot } of markers) {
        parent.remove(halo, dot);
        halo.material.dispose();
        dot.material.dispose();
      }
      haloMap.dispose();
      dotMap.dispose();
    },
  };
}
