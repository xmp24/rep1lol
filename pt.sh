# instala blender
pip install -q uv >/dev/null 2>&1; sudo apt-get update -qq >/dev/null 2>&1; sudo apt-get install -y -qq libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libxxf86vm1 libxfixes3 ffmpeg >/dev/null 2>&1
uv venv -q -p 3.13 v && uv pip install -q -p v/bin/python bpy==5.3.1; export PY=$PWD/v/bin/python

. ./pc.sh
