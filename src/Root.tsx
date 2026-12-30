import React from 'react';
import {Composition} from 'remotion';
import {Tren, TOTAL} from './Tren';
export const Root: React.FC = () => <Composition id="AsadoAR" component={Tren} durationInFrames={TOTAL} fps={60} width={1920} height={1080} />;
