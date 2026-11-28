// tea Apotheca — 블렌드 라이브러리 위에 떠다니는 찻잎 (three.js, 깊이감 있는 인스턴스 메시)
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js";

const cv = document.querySelector(".lib__gl");
const stage = document.querySelector(".lib__stage");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

if (cv && stage && !reduce) {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: cv, alpha: true, antialias: true, powerPreference: "low-power" }); } catch (e) { renderer = null; }
  if (renderer) init(renderer);
}

function init(renderer) {
  const small = innerWidth < 768;
  const COUNT = small ? 46 : 110;
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.75));
  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(42, 1, 0.1, 60);
  cam.position.set(0, 0, 14);

  // 잎 모양: 가운데가 접힌 타원 (맥을 따라 살짝 휘어짐)
  const shape = new THREE.Shape();
  shape.moveTo(0, -0.5);
  shape.bezierCurveTo(0.34, -0.3, 0.36, 0.2, 0, 0.5);
  shape.bezierCurveTo(-0.36, 0.2, -0.34, -0.3, 0, -0.5);
  const geo = new THREE.ShapeGeometry(shape, 10);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i);
    pos.setZ(i, Math.abs(x) * 0.42 + Math.sin(y * 3.1) * 0.06);
  }
  geo.computeVertexNormals();

  const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.55, metalness: 0.25, side: THREE.DoubleSide, transparent: true, opacity: 0.92 });
  const mesh = new THREE.InstancedMesh(geo, mat, COUNT);
  mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  scene.add(mesh);

  scene.add(new THREE.HemisphereLight(0x8fa4d8, 0x0b1020, 0.9));
  const key = new THREE.PointLight(0xffc98a, 160, 40); key.position.set(6, 5, 8); scene.add(key);
  const rim = new THREE.PointLight(0x5f7fd0, 90, 40); rim.position.set(-8, -3, 4); scene.add(rim);

  const palette = [0xe8c98e, 0xc9a66b, 0x8f9a5b, 0x5d7347, 0xb4563f, 0xd9b37a, 0x6f8a52].map((c) => new THREE.Color(c));
  const P = [];
  const dummy = new THREE.Object3D();
  for (let i = 0; i < COUNT; i++) {
    const z = -10 + Math.random() * 18;                       // 깊이: 가까울수록 크고 빠르게
    P.push({
      x: (Math.random() - 0.5) * 30, y: (Math.random() - 0.5) * 18, z,
      s: 0.22 + Math.random() * 0.5,
      rx: Math.random() * 6.28, ry: Math.random() * 6.28, rz: Math.random() * 6.28,
      vr: 0.15 + Math.random() * 0.5, vy: 0.12 + Math.random() * 0.3, ph: Math.random() * 6.28,
    });
    mesh.setColorAt(i, palette[i % palette.length]);
  }
  mesh.instanceColor.needsUpdate = true;
  scene.fog = new THREE.Fog(0x0a0e1a, 12, 26);

  let w = 0, h = 0, mx = 0, my = 0, tmx = 0, tmy = 0, visible = false, scrollK = 0;
  function size() {
    w = stage.clientWidth; h = stage.clientHeight;
    renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
  }
  size(); addEventListener("resize", size);
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; }, { rootMargin: "10% 0px" }).observe(stage);
  stage.addEventListener("pointermove", (e) => {
    const r = stage.getBoundingClientRect();
    tmx = ((e.clientX - r.left) / r.width - 0.5) * 2; tmy = ((e.clientY - r.top) / r.height - 0.5) * 2;
  });

  const clock = new THREE.Clock();
  (function frame() {
    requestAnimationFrame(frame);
    if (!visible) { clock.getDelta(); return; }
    const dt = Math.min(clock.getDelta(), 0.05), t = clock.elapsedTime;
    const r = stage.getBoundingClientRect();
    scrollK = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;   // 스크롤에 따른 시차
    mx += (tmx - mx) * 0.04; my += (tmy - my) * 0.04;
    cam.position.x = mx * 1.6; cam.position.y = -my * 1.0 + scrollK * 2.2; cam.lookAt(0, scrollK * 0.8, 0);
    for (let i = 0; i < COUNT; i++) {
      const p = P[i];
      p.y -= p.vy * dt * (1 + (p.z + 10) / 18);
      p.x += Math.sin(t * 0.4 + p.ph) * dt * 0.35;
      if (p.y < -10) { p.y = 10; p.x = (Math.random() - 0.5) * 30; }
      p.rx += p.vr * dt; p.ry += p.vr * dt * 0.7; p.rz += p.vr * dt * 0.3;
      dummy.position.set(p.x, p.y, p.z);
      dummy.rotation.set(p.rx, p.ry, p.rz);
      dummy.scale.setScalar(p.s);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);
    }
    mesh.instanceMatrix.needsUpdate = true;
    renderer.render(scene, cam);
  })();
}
