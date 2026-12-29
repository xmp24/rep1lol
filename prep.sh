(sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libxxf86vm1 libxfixes3; pip install -q uv; uv venv -q -p 3.13 v; uv pip install -q -p v/bin/python bpy==5.3.1 numpy) >/dev/null 2>&1
export PY=$PWD/v/bin/python
