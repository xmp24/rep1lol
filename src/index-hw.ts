import React from 'react';
import {registerRoot} from 'remotion';
import {Raiz, Minis} from './EstMx';
registerRoot(() => React.createElement(React.Fragment, null, React.createElement(Raiz), React.createElement(Minis)));
