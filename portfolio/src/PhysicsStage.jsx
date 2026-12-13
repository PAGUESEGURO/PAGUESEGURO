import React, { useRef } from "react";
import { Canvas } from "@react-three/fiber";
import { Physics, RigidBody, CuboidCollider } from "@react-three/rapier";
import { IcosahedronGeometry } from "three";
import projects from "../projects.json";

const shape = new IcosahedronGeometry(0.56);
const walls = [
  [
    [0, -1.9, 0],
    [6, 0.12, 3],
  ],
  [
    [-3.5, 0, 0],
    [0.12, 8, 3],
  ],
  [
    [3.5, 0, 0],
    [0.12, 8, 3],
  ],
  [
    [0, 0, -1.1],
    [4, 8, 0.12],
  ],
  [
    [0, 0, 1.1],
    [4, 8, 0.12],
  ],
  [
    [0, 6, 0],
    [4, 0.2, 3],
  ],
];
export default function PhysicsStage() {
  const refs = useRef([]);
  const index = useRef(0);
  function bounce(i) {
    const body = refs.current[i];
    if (!body) return;
    body.setLinvel({ x: -body.translation().x * 0.7, y: 6.1, z: 0 }, true);
    body.setAngvel({ x: 1.8, y: 2, z: 1.4 }, true);
  }
  return (
    <div className="simulation">
      <Canvas
        camera={{ position: [0, 0.65, 8.6], fov: 34 }}
        dpr={[1, 1.6]}
        fallback={<p>Esta cena precisa de WebGL.</p>}
      >
        <ambientLight intensity={1.35} />
        <directionalLight position={[2, 5, 4]} intensity={3.5} />
        <pointLight position={[-3, 0, 1]} intensity={12} color="#D4CDFF" />
        <Physics gravity={[0, -10, 0]}>
          <RigidBody type="fixed" colliders={false}>
            {walls.map(([pos, args], i) => (
              <CuboidCollider key={i} position={pos} args={args} />
            ))}
            <mesh position={[0, -1.92, 0]}>
              <boxGeometry args={[7, 0.26, 2.1]} />
              <meshStandardMaterial color="#6C695E" />
            </mesh>
          </RigidBody>
          {projects.map((p, i) => (
            <RigidBody
              key={p.id}
              ref={(v) => (refs.current[i] = v)}
              position={[
                ((i % 4) - 1.5) * 1.38,
                1.2 + Math.floor(i / 4) * 1.45,
                0,
              ]}
              rotation={[i, 0.2, i * 0.66]}
              colliders="hull"
              restitution={0.48}
              angularDamping={0.45}
              ccd
            >
              <mesh
                geometry={shape}
                onPointerDown={(e) => {
                  e.stopPropagation();
                  bounce(i);
                }}
              >
                <meshStandardMaterial
                  color={p.color}
                  metalness={0.27}
                  roughness={0.38}
                  flatShading
                />
              </mesh>
            </RigidBody>
          ))}
        </Physics>
      </Canvas>
      <button onClick={() => bounce(index.current++ % projects.length)}>
        Impulsionar peça
      </button>
    </div>
  );
}
