set -e
sudo apt-get update -qq >/dev/null; sudo apt-get install -y -qq ffmpeg >/dev/null 2>&1
python3 tools/mezcla.py N1_in 1673; python3 tools/mezcla.py N2_us 1762; mkdir -p salida/mix; cp mix/*.wav salida/mix/
