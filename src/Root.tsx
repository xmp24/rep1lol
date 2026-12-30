import React from 'react';
import {Composition} from 'remotion';
import {Tren, TOTAL} from './Tren';
import {Mini} from './Mini';
export const Root: React.FC = () => <><Composition id="AsadoAR" component={Tren} durationInFrames={TOTAL} fps={60} width={1920} height={1080} /><Composition id="Mini" component={Mini} durationInFrames={1} fps={60} width={1920} height={1080} /></>;
