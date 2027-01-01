#!/bin/sh
# Draws the picture of the suit on the main page into the file given.
set -e
out=${1:-suit.jpg}
case $out in /*) ;; *) out=$PWD/$out ;; esac
cd "$(dirname "$0")"
part='"y":0.022,"variant":7,"under":"#101216","gloves":true,"belt":true,"parted":true'
one() { echo "\"colours\":[\"#3a414b\",\"#4b5460\",\"#0e1013\",\"$1\"]"; }
for c in ffffff 000000; do
  node shoot.js "/tmp/lampyris-$c.png" 2 "{\"background\":\"#0a0b10\",\"labels\":false,\"title\":\"\",\"width\":1200,\"height\":900,\"fov\":17,
   \"look\":[0,0.96,0],\"figures\":[{\"x\":-0.52,\"turn\":30,$part,$(one "#$c")},{\"x\":0.52,\"turn\":205,$part,$(one "#$c")}]}" &
done
wait
python3 title.py /tmp/lampyris-ffffff.png /tmp/lampyris-000000.png "$out"
