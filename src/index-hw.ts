import React from 'react';
import {registerRoot} from 'remotion';
import {Raiz} from './EstMx'; import {RaizVs} from './EstVs';
registerRoot(() => React.createElement(React.Fragment, null, React.createElement(Raiz), React.createElement(RaizVs)));
