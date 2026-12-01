import React from 'react';
import {AbsoluteFill, Easing, interpolate, Sequence, useCurrentFrame} from 'remotion';

export type MotionCueProps = React.PropsWithChildren<{
  from: number;
  durationInFrames: number;
  enterFrames?: number;
  exitFrames?: number;
  placement?: React.CSSProperties;
}>;

type MotionBodyProps = React.PropsWithChildren<{
  enterFrames: number;
  exitFrames: number;
  lastFrame: number;
  placement?: React.CSSProperties;
}>;

function MotionBody({enterFrames, exitFrames, lastFrame, placement, children}: MotionBodyProps) {
  const frame = useCurrentFrame();
  const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
  const entrance = interpolate(frame, [0, enterFrames], [0, 1], {
    ...clamp,
    easing: Easing.out(Easing.cubic),
  });
  const departure = interpolate(frame, [lastFrame - exitFrames, lastFrame], [0, 1], {
    ...clamp,
    easing: Easing.in(Easing.quad),
  });
  const lift = 28 * (1 - entrance) - 12 * departure;
  const scale = 0.94 + 0.06 * entrance - 0.025 * departure;

  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', ...placement, pointerEvents: 'none'}}>
      <div style={{opacity: entrance * (1 - departure), transform: `translateY(${lift}px) scale(${scale})`}}>
        {children}
      </div>
    </AbsoluteFill>
  );
}

export function MotionCue({
  from,
  durationInFrames,
  enterFrames = 10,
  exitFrames = 7,
  placement,
  children,
}: MotionCueProps) {
  const lastFrame = durationInFrames - 1;
  if (![from, durationInFrames, enterFrames, exitFrames].every(Number.isInteger)
      || enterFrames < 1 || exitFrames < 1 || enterFrames + exitFrames > lastFrame) {
    throw new Error('MotionCue requer quadros inteiros e uma duração maior que a soma da entrada e da saída.');
  }

  return (
    <Sequence from={from} durationInFrames={durationInFrames} layout="none">
      <MotionBody enterFrames={enterFrames} exitFrames={exitFrames} lastFrame={lastFrame} placement={placement}>
        {children}
      </MotionBody>
    </Sequence>
  );
}
