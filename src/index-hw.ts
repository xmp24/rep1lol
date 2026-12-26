import React from 'react'; import {registerRoot} from 'remotion'; import {Raiz, Minis} from './Gem';
registerRoot(() => React.createElement(React.Fragment, null, React.createElement(Raiz), React.createElement(Minis)));
