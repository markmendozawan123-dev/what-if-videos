// doctor.js: the setup check's test scene, bundled with this package so
// `python3 scripts/doctor.py` can prove the whole 3D engine works on a
// fresh install with nothing else built yet. One cast member standing on a
// plain lawn under the sunny grade, one wide view. Keep it light: doctor
// renders exactly one still of this.
//   node run.mjs doctor.html views <outdir> wide      (from engine/)
import * as THREE from 'three';
import { makeStage, V } from './stage.js';
import { makeMoves } from './moves.js';

const S = await makeStage({ grade: 'sunny' });
const M = makeMoves({ place: S.place, groundAt: () => 0 });
const lawn = new THREE.Mesh(new THREE.PlaneGeometry(40, 40),
  new THREE.MeshStandardMaterial({ color: '#9cae7c', roughness: 0.95 }));
lawn.rotation.x = -Math.PI / 2; lawn.receiveShadow = true; S.scene.add(lawn);
S.label({ lawn }, { set: true });
const you = await S.person('youx', { height: 1.8, hair: S.HAIR.ginger });

const views = {
  wide(t) { M.stand(you, 0, 0, 0, t, {}); S.setCam(V(0.6, 1.35, 4.2), V(0, 0.95, 0), 40); },
};
window.__VIEWS = Object.keys(views);
S.film({ timing: { lines: [], duration: 1 }, views, shot: (t) => views.wide(t) });
