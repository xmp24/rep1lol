import React from 'react';
import {Composition} from 'remotion';
import '@fontsource/luckiest-guy';
import '@fontsource/rubik/900.css';
import '@fontsource/rubik/400.css';
import {CORTOS} from './registro';
import {LARGO} from './regLargo';

export const Shorts: React.FC = () => (
  <>{Object.entries(CORTOS).map(([n, c]) => <Composition key={n} id={`Short${n}`} component={c.Comp} durationInFrames={c.DUR} fps={60} width={1080} height={1920} />)}<Composition id="Largo" component={LARGO.Comp} durationInFrames={LARGO.DUR} fps={60} width={1920} height={1080} /></>
);
