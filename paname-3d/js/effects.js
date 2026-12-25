// Ombres lointaines, reflets de la Seine, lumière des réverbères, météo.
import * as THREE from 'three';
import { U } from './materials.js';
// deux cartes d'ombre : une nette autour du joueur, une large pour la ville
{ const C = THREE.ShaderChunk, o = C.lights_fragment_begin, line = o.split('\n').find(l => l.includes('getShadow( directionalShadowMap[ i ]')); if (line) C.lights_fragment_begin = o.replace(line, `#if ( NUM_DIR_LIGHT_SHADOWS > 1 ) && ( UNROLLED_LOOP_INDEX == 0 )
{ vec3 c0_=vDirectionalShadowCoord[0].xyz/vDirectionalShadowCoord[0].w;vec2 e_=abs(c0_.xy-.5);float k_=smoothstep(.43,.49,max(e_.x,e_.y)),s_=1.;
if(k_<1.)s_=getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,directionalLightShadows[0].shadowIntensity,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]);
if(k_>0.)s_=mix(s_,getShadow(directionalShadowMap[1],directionalLightShadows[1].shadowMapSize,directionalLightShadows[1].shadowIntensity,directionalLightShadows[1].shadowBias,directionalLightShadows[1].shadowRadius,vDirectionalShadowCoord[1]),k_);
directLight.color*=receiveShadow?s_:1.; }
#elif ( UNROLLED_LOOP_INDEX == 0 )
${line}
#endif`); }
export class FarShadow {
  constructor(scene) { const l = this.l = new THREE.DirectionalLight(0x000000, 0); l.castShadow = true; l.shadow.mapSize.set(4096, 4096); Object.assign(l.shadow.camera, { left: -460, right: 460, top: 460, bottom: -460, near: 10, far: 1700 }); l.shadow.bias = -.0012; l.shadow.normalBias = .5; l.shadow.autoUpdate = false; scene.add(l, l.target); this.n = 0; this.p = new THREE.Vector3(1e9, 0, 0); this.d = new THREE.Vector3(); }
  update(f, dir, tiles) { const l = this.l; if (!l.castShadow) return; if (f.distanceTo(this.p) > 45 || dir.distanceTo(this.d) > .002 || tiles !== this.t) { if (tiles !== this.t && this.n++ % 12 && f.distanceTo(this.p) < 45) return; this.t = tiles; this.p.copy(f); this.d.copy(dir); l.target.position.copy(f); l.position.copy(f).addScaledVector(dir, 850); l.shadow.needsUpdate = true; } }
}
// reflet plan de la ville dans la Seine
export class Mirror {
  constructor() { this.rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 2 }); this.cam = new THREE.PerspectiveCamera(); this.on = true; U.uRefl.value = this.rt.texture; }
  size(w, h) { this.rt.setSize(Math.max(4, w * .6 | 0), Math.max(4, h * .6 | 0)); }
  render(R, scene, cam, tiles) {
    const Y = 26.8; let near = false; U.uReflOn.value = 0; if (!this.on || cam.position.y < Y + .3) return; for (const t of tiles.values()) if (t.wm && t.wl.some(l => Math.abs(l - Y) < .2)) { const dx = Math.max(0, Math.abs(cam.position.x - t.g.position.x - 125) - 125), dz = Math.max(0, Math.abs(cam.position.z - t.g.position.z + 125) - 125); if (Math.hypot(dx, dz) < 420) near = true; } if (!near) return;
    const v = this.cam, e = new THREE.Vector3().setFromMatrixPosition(cam.matrixWorld), d = new THREE.Vector3(0, 0, -1).transformDirection(cam.matrixWorld), up = new THREE.Vector3(0, 1, 0).transformDirection(cam.matrixWorld);
    v.position.set(e.x, 2 * Y - e.y, e.z); v.up.set(up.x, -up.y, up.z).negate(); v.lookAt(e.x + d.x, 2 * Y - e.y - d.y, e.z + d.z); v.near = cam.near; v.far = cam.far; v.updateMatrixWorld(); v.projectionMatrix.copy(cam.projectionMatrix);
    U.uReflM.value.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(v.projectionMatrix).multiply(v.matrixWorldInverse);
    const pl = new THREE.Plane(new THREE.Vector3(0, 1, 0), -Y - .02).applyMatrix4(v.matrixWorldInverse), c = new THREE.Vector4(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant), P = v.projectionMatrix.elements, q = new THREE.Vector4((Math.sign(c.x) + P[8]) / P[0], (Math.sign(c.y) + P[9]) / P[5], -1, (1 + P[10]) / P[14]); c.multiplyScalar(2 / c.dot(q)); P[2] = c.x; P[6] = c.y; P[10] = c.z + 1; P[14] = c.w; v.projectionMatrixInverse.copy(v.projectionMatrix).invert();
    for (const t of tiles.values()) if (t.wm) t.wm.visible = false; const a = R.shadowMap.autoUpdate; R.shadowMap.autoUpdate = false; R.setRenderTarget(this.rt); R.render(scene, v); R.shadowMap.autoUpdate = a; for (const t of tiles.values()) if (t.wm) t.wm.visible = true; U.uReflOn.value = 1;
  }
}
// éclairage public : une texture de 1280 m centrée sur le joueur (intensité, altitude des sources)
export class LampMap {
  constructor() { this.n = 640; this.a = new Uint16Array(this.n * this.n * 2); this.t = new THREE.DataTexture(this.a, this.n, this.n, THREE.RGFormat, THREE.HalfFloatType); this.t.minFilter = this.t.magFilter = THREE.LinearFilter; U.uLG.value = this.t; this.k = ''; }
  update(tiles, x, z, night) { if (night < .01) { this.k = ''; return; } const cx = Math.round(x / 150) * 150, cz = Math.round(z / 150) * 150, k = cx + '_' + cz + '_' + tiles.size; if (k === this.k) return; this.k = k; const n = this.n, S = 2, L = new Float32Array(n * n), H = new Float32Array(n * n), ox = cx - n * S / 2, oz = cz - n * S / 2;
    const put = (X, Y, Z, r, e) => { const u = (X - ox) / S - .5, w = (Z - oz) / S - .5, q = r / S; for (let j = Math.max(0, Math.ceil(w - q)); j <= Math.min(n - 1, w + q); j++) for (let i = Math.max(0, Math.ceil(u - q)); i <= Math.min(n - 1, u + q); i++) { const d = Math.hypot(i - u, j - w) * S; if (d < r) { const v = e * (1 - d / r) ** 2 / (1 + d * d * .03), o = j * n + i; L[o] += v; H[o] += v * Y; } } };
    for (const t of tiles.values()) { const p = t.g.position; for (let i = 0; i < t.lamps.length; i += 4) put(p.x + t.lamps[i], t.lamps[i + 1], p.z + t.lamps[i + 2], 19, 1); for (let i = 0; i < t.glows.length; i += 3) put(p.x + t.glows[i], t.glows[i + 1], p.z + t.glows[i + 2], 8, .8); }
    for (let i = 0; i < L.length; i++) { this.a[i * 2] = THREE.DataUtils.toHalfFloat(L[i]); this.a[i * 2 + 1] = THREE.DataUtils.toHalfFloat(L[i] ? H[i] / L[i] : 0); } this.t.needsUpdate = true; U.uLO.value.set(ox, oz, 1 / (n * S)); }
}
// pluie et neige autour de la caméra
export class Weather {
  constructor(scene) {
    const N = 14000, p = new Float32Array(N * 6), e = new Float32Array(N * 2); for (let i = 0; i < N; i++) { const a = [Math.random(), Math.random(), Math.random()]; p.set([...a, ...a], i * 6); e[i * 2 + 1] = 1; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('e', new THREE.BufferAttribute(e, 1));
    this.rain = new THREE.LineSegments(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: U, vertexShader: 'attribute float e;uniform float uTime;varying float a;void main(){vec3 B=vec3(44.,26.,44.);vec3 q=position*B;q.y-=uTime*(15.+5.*position.x);q.x+=uTime*1.6;q=mod(q-cameraPosition+B*.5,B)-B*.5+cameraPosition;q+=e*vec3(-.045,.55,0.);a=(1.-e)*.30;gl_Position=projectionMatrix*viewMatrix*vec4(q,1.);}', fragmentShader: 'varying float a;uniform float uNight;void main(){gl_FragColor=vec4(vec3(.75,.8,.86)*(1.-.75*uNight),a);}' }));
    const s = new THREE.BufferGeometry(); s.setAttribute('position', new THREE.BufferAttribute(new Float32Array(16000 * 3).map(() => Math.random()), 3));
    this.snow = new THREE.Points(s, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: U, vertexShader: 'uniform float uTime;varying float a;void main(){vec3 B=vec3(46.,24.,46.);vec3 q=position*B;q.y-=uTime*(1.1+.7*position.x);q.x+=sin(uTime*.7+position.z*40.)*.7+uTime*.4;q.z+=cos(uTime*.6+position.x*40.)*.6;q=mod(q-cameraPosition+B*.5,B)-B*.5+cameraPosition;vec4 m=viewMatrix*vec4(q,1.);gl_PointSize=clamp(46./-m.z,1.5,16.);a=smoothstep(23.,14.,-m.z)*.9;gl_Position=projectionMatrix*m;}', fragmentShader: 'varying float a;uniform float uNight;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(vec3(1.)*(1.-.7*uNight),a*smoothstep(.5,.15,d));}' }));
    for (const m of [this.rain, this.snow]) { m.frustumCulled = false; m.visible = false; m.renderOrder = 9; scene.add(m); } this.k = 'soleil';
  }
  set(k) { this.k = k; this.rain.visible = k === 'pluie'; this.snow.visible = k === 'neige'; U.uWet.value = k === 'pluie' ? 1 : 0; U.uSnow.value = k === 'neige' ? 1 : 0; U.uCloud.value = { soleil: 0, couvert: 1, pluie: 1, neige: .85 }[k] ?? 0; }
}
