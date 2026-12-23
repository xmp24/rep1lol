import React from 'react';
import {Composition} from 'remotion';
import {Mundial, FRAMES, BgHome} from './Mx';
import {Thumb} from './Thumb';
export const RootHosp: React.FC = () => (<>
  <Composition id="MundialMX" component={Mundial} durationInFrames={FRAMES} fps={60} width={1920} height={1080} />
  <Composition id="BgHome" component={BgHome} durationInFrames={2} fps={60} width={1920} height={1080} />
  <Composition id="Thumb" component={Thumb} durationInFrames={3} fps={60} width={1920} height={1080} />
</>);
