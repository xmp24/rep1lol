sudo apt-get install -y -qq sox libsox-fmt-all >/dev/null 2>&1; pip install -q uv 2>&1|tail -1; uv venv -q -p 3.12 /tmp/ve; . /tmp/ve/bin/activate
uv pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu 2>&1 | tail -3; uv pip install -q qwen-tts soundfile faster-whisper librosa 2>&1 | tail -3
python disena.py $1; ls salida; mkdir -p dis_v; cp salida/*.wav dis_v/; python asr.py
