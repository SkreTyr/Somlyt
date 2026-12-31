import * as THREE from "three";
import { tissueMaterial } from "./anatomyMaterials";

export type SystemName = "skin" | "nerves" | "heart" | "lungs" | "cells";
export type Part = { name: string; description: string };
export const SYSTEMS: Record<SystemName, { title: string; intro: string }> = {
  skin: { title: "Skin", intro: "A section through the surface, dermis and underlying fatty tissue." },
  nerves: { title: "Nerves", intro: "A myelinated neuron showing its receiving branches and signal-carrying axon." },
  heart: { title: "Heart", intro: "A simplified view of the chambers and major vessels." },
  lungs: { title: "Lungs", intro: "The paired lungs, their lobes and the branching airways." },
  cells: { title: "Cells", intro: "A cutaway of a representative animal cell and its organelles." },
};

export function buildSystem(system: SystemName) {
  const group = new THREE.Group();
  const parts = new Map<string, Part>();
  const materials = new Map<string, THREE.MeshPhysicalMaterial>();
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
  function part(id: string, name: string, description: string, color: number, kind: Parameters<typeof tissueMaterial>[0]) {
    parts.set(id, { name, description });
    const mat = tissueMaterial(kind, color);
    materials.set(id, mat);
    const g = new THREE.Group();
    g.userData.part = id;
    group.add(g);
    return g;
  }
  function mesh(g: THREE.Group, geometry: THREE.BufferGeometry) {
    const m = new THREE.Mesh(geometry, materials.get(g.userData.part));
    g.add(m);
    return m;
  }
  function oval(g: THREE.Group, p: THREE.Vector3, scale: THREE.Vector3) {
    const m = mesh(g, new THREE.SphereGeometry(1, 32, 24));
    m.position.copy(p); m.scale.copy(scale);
    return m;
  }
  function tube(g: THREE.Group, points: THREE.Vector3[], radius: number) {
    return mesh(g, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(points), 24, radius, 10, false));
  }
  function box(g: THREE.Group, p: THREE.Vector3, size: THREE.Vector3) {
    const m = mesh(g, new THREE.BoxGeometry(size.x, size.y, size.z, 1, 1, 1));
    m.position.copy(p); return m;
  }
  if (system === "skin") {
    const dermis = part("dermis", "Dermis", "Connective tissue containing vessels, glands and hair follicles.", 0xc88f77, "skin");
    // Recess the cut face so follicles, glands and vessels remain visible.
    box(dermis, V(0, 0, -0.12), V(3.2, 1.2, 1.3));
    const epidermis = part("epidermis", "Epidermis", "The outer epithelial barrier. It has no blood vessels.", 0xd7a991, "skin");
    box(epidermis, V(0, 0.69, 0), V(3.2, 0.2, 1.5));
    for (let i = 0; i < 16; i++) oval(epidermis, V(-1.5 + i * 0.2, 0.59, 0.74), V(0.13, 0.07, 0.055));
    const fat = part("fat", "Hypodermis", "Underlying adipose tissue cushions and insulates.", 0xd8b46d, "skin");
    for (let i = 0; i < 10; i++) for (let j = 0; j < 4; j++) {
      oval(fat, V(-1.42 + i * 0.315, -0.83 - 0.06 * Math.sin(i * 2 + j), -0.55 + j * 0.36), V(0.23, 0.25, 0.23));
    }
    const hair = part("hair", "Hair follicle", "The follicle surrounds the growing hair root.", 0x795546, "skin");
    for (const x of [-0.95, 0.15, 1.05]) {
      tube(hair, [V(x - 0.18, -0.4, 0.6), V(x, 0.2, 0.6), V(x + 0.3, 1.32, 0.6)], 0.035);
      oval(hair, V(x - 0.18, -0.4, 0.6), V(0.095, 0.13, 0.08));
    }
    const gland = part("gland", "Sweat gland", "A coiled secretory portion connects to a duct opening at the surface.", 0xac7469, "skin");
    const coil = Array.from({ length: 45 }, (_, i) => {
      const t = i / 44 * Math.PI * 6;
      return V(-0.45 + 0.13 * Math.cos(t), -0.4 + i / 44 * 0.35, 0.69 + 0.09 * Math.sin(t));
    });
    tube(gland, coil, 0.025);
    tube(gland, [coil[44], V(-0.43, 0.35, 0.69), V(-0.43, 0.79, 0.69)], 0.025);
    const vessel = part("vessels", "Dermal vessels", "Blood vessels supply the dermis and support the epidermis by diffusion.", 0xa6534e, "organ");
    tube(vessel, [V(-1.55, -0.47, 0.72), V(-0.6, -0.5, 0.72), V(0.4, -0.43, 0.72), V(1.55, -0.5, 0.72)], 0.045);
    for (const x of [-1.1, 0.1, 0.9]) {
      tube(vessel, [V(x, -0.47, 0.72), V(x + 0.1, -0.18, 0.71), V(x, 0.25, 0.68)], 0.018);
    }
  }
  if (system === "nerves") {
    const soma = part("soma", "Cell body", "The soma contains the nucleus and integrates incoming signals.", 0xb98c65, "nerve");
    oval(soma, V(-1.15, 0, 0), V(0.35, 0.35, 0.3));
    const nucleus = part("nucleus", "Nucleus", "The nucleus contains the cell's genetic material.", 0x80658b, "cell");
    oval(nucleus, V(-1.2, 0.05, 0.24), V(0.15, 0.15, 0.1));
    const dendrites = part("dendrites", "Dendrites", "Branching extensions receive signals from other cells.", 0xc39a71, "nerve");
    for (let i = 0; i < 6; i++) {
      const a = Math.PI * 0.55 + i * Math.PI * 0.18;
      const p = V(-1.15 + Math.cos(a) * 0.72, Math.sin(a) * 0.72, 0.04 * Math.sin(i));
      tube(dendrites, [V(-1.15, 0, 0), V((p.x - 1.15) / 2, p.y / 2, 0), p], 0.043);
      tube(dendrites, [p, p.clone().add(V(-0.24, 0.17, 0.05))], 0.022);
      tube(dendrites, [p, p.clone().add(V(-0.2, -0.15, -0.06))], 0.02);
    }
    const axon = part("axon", "Axon", "The axon carries electrical impulses toward its terminals.", 0xc79c6c, "nerve");
    tube(axon, [V(-0.9, 0, 0), V(-0.1, 0, 0), V(0.8, 0.08, 0), V(1.5, 0.1, 0)], 0.055);
    const myelin = part("myelin", "Myelin sheath", "Insulating segments speed conduction between nodes.", 0xd6b77f, "nerve");
    for (let i = 0; i < 5; i++) oval(myelin, V(-0.66 + i * 0.42, 0.025 * i, 0), V(0.18, 0.14, 0.14));
    const terminals = part("terminals", "Axon terminals", "Terminal branches communicate with target cells.", 0xb88b63, "nerve");
    for (const y of [-0.35, 0, 0.35]) {
      tube(terminals, [V(1.35, 0.1, 0), V(1.65, y, 0), V(1.85, y, 0.08)], 0.03);
      oval(terminals, V(1.85, y, 0.08), V(0.075, 0.075, 0.075));
    }
  }
  if (system === "heart") {
    const rightA = part("ra", "Right atrium", "Receives systemic venous blood.", 0xa76062, "organ");
    oval(rightA, V(-0.56, 0.43, 0), V(0.46, 0.52, 0.48));
    const rightV = part("rv", "Right ventricle", "Pumps blood toward the pulmonary trunk.", 0xb9716d, "organ");
    oval(rightV, V(-0.34, -0.3, 0.16), V(0.57, 0.73, 0.46)).rotation.z = -0.26;
    const leftA = part("la", "Left atrium", "Receives oxygenated blood from the pulmonary veins.", 0xc87c71, "organ");
    oval(leftA, V(0.48, 0.48, -0.15), V(0.43, 0.45, 0.43));
    const leftV = part("lv", "Left ventricle", "Its thick muscular wall pumps blood into the aorta.", 0xb65d50, "organ");
    const lv = oval(leftV, V(0.37, -0.34, 0), V(0.48, 0.85, 0.48)); lv.rotation.z = 0.2;
    const aorta = part("aorta", "Aorta", "The aorta carries blood from the left ventricle into systemic circulation.", 0xb85c51, "organ");
    tube(aorta, [V(0.15, 0.3, -0.16), V(0.08, 1.15, -0.12), V(0.47, 1.35, -0.18), V(0.78, 0.88, -0.3)], 0.19);
    const pulmonary = part("pulmonary", "Pulmonary trunk", "Carries blood from the right ventricle toward the lungs.", 0x84758a, "organ");
    tube(pulmonary, [V(-0.28, 0.1, 0.32), V(-0.3, 0.95, 0.32), V(-0.8, 1.09, 0.15)], 0.15);
    const cava = part("cava", "Vena cava", "The venae cavae return systemic blood to the right atrium.", 0x81768a, "organ");
    tube(cava, [V(-0.63, 0.55, -0.2), V(-0.66, 1.38, -0.2)], 0.15);
    tube(cava, [V(-0.7, 0.3, -0.22), V(-0.78, -0.45, -0.25)], 0.13);
  }
  if (system === "lungs") {
    for (const side of [-1, 1]) {
      const name = side > 0 ? "Left" : "Right";
      const lung = part(side > 0 ? "left" : "right", name + " lung", side > 0
        ? "The left lung has two lobes and a cardiac notch." : "The right lung has three lobes.", 0xc78883, "organ");
      const l = oval(lung, V(side * 0.66, -0.03, 0), V(0.52, 1.02, 0.47));
      // Narrow the apex and indent the medial surface on the left.
      const pos = l.geometry.attributes.position;
      for (let i = 0; i < pos.count; i++) {
        const y = pos.getY(i), x = pos.getX(i);
        pos.setX(i, x * (1 - 0.28 * y) + side * 0.12 * y);
        if (side > 0 && x < 0) pos.setX(i, pos.getX(i) + 0.2 * Math.exp(-12 * y * y));
      }
      pos.needsUpdate = true; l.geometry.computeVertexNormals();
      const fissure = part("fissure" + side, "Lung fissures", "Fissures separate the lung lobes.", 0x986b66, "organ");
      tube(fissure, [V(side * 0.23, 0.08, 0.26), V(side * 0.65, -0.12, 0.47), V(side * 1.07, -0.35, 0.22)], 0.012);
      if (side < 0) tube(fissure, [V(-0.23, 0.36, 0.23), V(-0.68, 0.27, 0.46), V(-1.07, 0.17, 0.2)], 0.012);
    }
    const airway = part("airway", "Trachea and bronchi", "The trachea divides into the right and left main bronchi.", 0xd0b199, "organ");
    tube(airway, [V(0, 1.45, 0.2), V(0, 0.55, 0.2)], 0.12);
    for (let i = 0; i < 9; i++) {
      const ring = mesh(airway, new THREE.TorusGeometry(0.12, 0.018, 8, 24));
      ring.rotation.x = Math.PI / 2; ring.position.set(0, 0.6 + i * 0.1, 0.2);
    }
    for (const s of [-1, 1]) {
      tube(airway, [V(0, 0.55, 0.2), V(s * 0.35, 0.26, 0.32), V(s * 0.68, 0.1, 0.34)], 0.09);
      for (const y of [-0.5, 0.4]) tube(airway, [V(s * 0.55, 0.15, 0.34), V(s * 0.72, y, 0.37)], 0.045);
    }
  }
  if (system === "cells") {
    const membrane = part("membrane", "Cell membrane", "A selectively permeable boundary encloses the cell.", 0xb99778, "cell");
    const shell = mesh(membrane, new THREE.SphereGeometry(1, 48, 32, Math.PI, Math.PI));
    shell.scale.set(1.45, 1.12, 0.9);
    const nucleus = part("nucleus", "Nucleus", "Contains DNA and regulates gene expression.", 0x90769b, "cell");
    oval(nucleus, V(-0.3, 0.15, 0.05), V(0.51, 0.48, 0.4));
    const nucleolus = part("nucleolus", "Nucleolus", "A region within the nucleus involved in ribosome production.", 0x6e527d, "cell");
    oval(nucleolus, V(-0.35, 0.16, 0.4), V(0.15, 0.15, 0.1));
    const mito = part("mito", "Mitochondria", "These organelles generate much of the cell's ATP.", 0xc77b56, "cell");
    for (const [x, y] of [[0.72, 0.4], [0.65, -0.53], [-0.9, -0.45]]) {
      oval(mito, V(x, y, 0.13), V(0.27, 0.12, 0.13)).rotation.z = 0.55;
      for (let i = 0; i < 4; i++) tube(mito, [V(x - 0.13 + i * 0.08, y - 0.05, 0.23), V(x - 0.1 + i * 0.08, y + 0.07, 0.23)], 0.012);
    }
    const er = part("er", "Endoplasmic reticulum", "Membrane sheets near the nucleus help process proteins and lipids.", 0xaa8585, "cell");
    for (let i = 0; i < 4; i++) {
      const y = -0.4 - i * 0.1;
      tube(er, [V(-0.75, y + 0.15, 0.05), V(-0.25, y, 0.15), V(0.17, y + 0.12, 0.1)], 0.032);
    }
    const golgi = part("golgi", "Golgi apparatus", "Modifies and sorts molecules for transport.", 0xc59b6c, "cell");
    for (let i = 0; i < 5; i++) {
      const y = 0.05 + i * 0.095;
      tube(golgi, [V(0.36, y, 0.1), V(0.62, y - 0.08, 0.13), V(0.89, y, 0.1)], 0.027);
    }
    const vesicle = part("vesicle", "Vesicles", "Small membrane compartments transport or store material.", 0x9caa7a, "cell");
    for (let i = 0; i < 8; i++) {
      const a = i * 2.4;
      oval(vesicle, V(1.04 * Math.cos(a), 0.73 * Math.sin(a), 0.08), V(0.07, 0.07, 0.07));
    }
  }
  return { group, parts, materials };
}
