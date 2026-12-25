import {Config} from '@remotion/cli/config';
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(95);
Config.setConcurrency(1);
Config.setCodec('h264');
Config.setCrf(17);
Config.setPixelFormat('yuv420p');
