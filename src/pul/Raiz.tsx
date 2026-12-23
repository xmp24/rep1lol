import React from 'react';
import {Composition} from 'remotion';
import '@fontsource/luckiest-guy';
import '@fontsource/rubik/900.css';
import {Comp, DUR} from './Pul';
export const Raiz: React.FC = () => <Composition id="Pul" component={Comp} durationInFrames={DUR} fps={60} width={1920} height={1080} />;
