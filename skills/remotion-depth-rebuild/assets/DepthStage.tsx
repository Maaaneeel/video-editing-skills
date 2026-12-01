import React, {createContext, useContext} from 'react';
import {AbsoluteFill, Img, staticFile, useVideoConfig} from 'remotion';

export type DepthCamera = {
  x: number;
  y: number;
  zoom: number;
  focus: number;
  aperture: number;
};

const defaults: DepthCamera = {x: 0, y: 0, zoom: 0, focus: 0.6, aperture: 14};
const DepthContext = createContext({camera: defaults, matte: false});

type StageProps = React.PropsWithChildren<{
  background: string;
  camera?: Partial<DepthCamera>;
  matte?: boolean;
}>;

export function DepthStage({background, camera, matte = false, children}: StageProps) {
  return (
    <DepthContext.Provider value={{camera: {...defaults, ...camera}, matte}}>
      <AbsoluteFill style={{background: matte ? '#000' : background, overflow: 'hidden', isolation: 'isolate'}}>
        {children}
      </AbsoluteFill>
    </DepthContext.Provider>
  );
}

export type DepthLayerProps = React.PropsWithChildren<{
  z: number;
  x?: number;
  y?: number;
  w?: number;
  h?: number;
  scale?: number;
  angle?: number;
  opacity?: number;
  anchor?: [number, number];
  blur?: number;
  screen?: boolean;
  style?: React.CSSProperties;
}>;

// z ranges from far (0) to near (1). Child order defines occlusion.
export function DepthLayer({
  z, x = 0, y = 0, w, h, scale = 1, angle = 0, opacity = 1,
  anchor = [0.5, 0.5], blur = 0, screen = false, style, children,
}: DepthLayerProps) {
  const {camera, matte} = useContext(DepthContext);
  const {width, height} = useVideoConfig();
  const layerWidth = w ?? width;
  const layerHeight = h ?? height;
  const depth = Math.min(1, Math.max(0, z));
  const factor = screen ? 0 : 0.22 + depth * 0.78;
  const zoom = 1 + camera.zoom * factor;
  const dx = camera.x * factor + (x + layerWidth * anchor[0] - width / 2) * (zoom - 1);
  const dy = camera.y * factor + (y + layerHeight * anchor[1] - height / 2) * (zoom - 1);
  const circleOfConfusion = screen ? 0 : camera.aperture * (depth - camera.focus);
  const radius = Math.hypot(circleOfConfusion, blur);
  const filter = matte ? `brightness(0) invert(${depth})` : radius > 0.14 ? `blur(${radius}px)` : undefined;

  return (
    <div style={{
      ...style,
      position: 'absolute', left: x, top: y, width: layerWidth, height: layerHeight, opacity,
      transformOrigin: `${anchor[0] * 100}% ${anchor[1] * 100}%`,
      transform: `translate(${dx}px, ${dy}px) rotate(${angle}deg) scale(${scale * zoom})`,
      filter,
    }}>
      {children}
    </div>
  );
}

type SpriteProps = Omit<DepthLayerProps, 'children'> & {
  file: string;
  fit?: 'contain' | 'cover' | 'fill';
  imageStyle?: React.CSSProperties;
};

export function DepthSprite({file, fit = 'contain', imageStyle, ...layer}: SpriteProps) {
  return (
    <DepthLayer {...layer}>
      <Img src={staticFile(file)} style={{width: '100%', height: '100%', objectFit: fit, display: 'block', ...imageStyle}} />
    </DepthLayer>
  );
}
