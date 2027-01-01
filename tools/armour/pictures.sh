#!/bin/sh
# Draws the pieces, the cables and the sensors of the suit into the folder given; with cs after it, in Czech.
set -e
cd "$(dirname "$0")"
out=${1:-.}
cs=${2:+true}
say() { if [ -n "$cs" ]; then printf %s "$2"; else printf %s "$1"; fi; }  # a word: in English, in Czech
own='"y":0.022,"variant":7,"under":"#3a3f46","calm":true,"gloves":true'
two() { echo "\"figures\":[{\"x\":-$1,\"turn\":24,$2},{\"x\":$1,\"turn\":204,$2}]"; }
node shoot.js "$out/pieces.png" 2 "{\"cs\":${cs:-false},\"count\":true,\"noNames\":true,\"look\":[0,0.995,0],\"title\":\"$(say 'Plates on an elastic overall' 'Pláty na pružném overalu')\",
 \"sub\":\"$(say 'the trunk has separate plates with elastic cloth between them, an arm and a leg three plates round' 'trup má samostatné pláty a mezi nimi pružnou látku, ruka a noha mají tři pláty dokola')\",
 $(two 0.62 "\"y\":0.022,\"variant\":7,\"under\":\"#1d2126\",\"calm\":true,\"parted\":true,\"gloves\":true,\"belt\":true,\"colours\":[\"#3d444c\",\"#3d444c\",\"#0c0e10\",\"#3d444c\"]")}"
node shoot.js "$out/cables.png" 2 "{\"cs\":${cs:-false},\"noNames\":true,\"linkLabels\":true,\"look\":[0,0.965,0],\"fov\":18,\"width\":1120,\"height\":985,
 \"title\":\"$(say 'The cables of the suit' 'Kabely po obleku')\",\"sub\":\"$(say 'seven links from the main unit, one processor on every part of the body. In truth the cables run under the covers.' 'sedm linek z hlavní jednotky, na každé části těla jeden procesor. Ve skutečnosti kabely vedou pod kryty.')\",
 \"legend\":true,\"legendItems\":[[\"box\",\"#2fa84f\",\"$(say 'a board with a processor' 'deska s procesorem')\"],[\"box\",\"#2f6fd8\",\"$(say 'a radio' 'rádio')\"],[\"box\",\"#b23a48\",\"$(say 'the cells' 'články')\"],[\"ring\",\"#ffffff\",\"$(say 'a connector' 'konektor')\"],
 [\"line\",\"#ff8a1f\",\"$(say 'a link from the main unit, 8 wires' 'linka z hlavní jednotky, 8 drátů')\"],[\"line\",\"#ffd61f\",\"$(say 'the cable of a piece, 17 wires' 'kabel dílu, 17 drátů')\"],[\"line\",\"#e0453a\",\"$(say 'the cable to the cells, 8 wires' 'kabel k článkům, 8 drátů')\"]],
 $(two 0.70 "$own,\"parted\":true,\"belt\":true,\"links\":true,\"colours\":[\"#5b6470\",\"#5b6470\",\"#2b2f35\",\"#5b6470\"]")}"
# the sensors, as many on every piece as calc/plate.py has them
eyes='"y":0.022,"variant":7,"under":"#1d2126","calm":true,"parted":true,"gloves":true,"belt":true,"colours":["#3d444c","#3d444c","#0c0e10","#3d444c"],
 "sensors":{"rim":0.008,"size":0.011,"plates":true},"perPiece":{"helmet":12,"neck":6,"chest":6,"belly1":2,"belly2":2,"flankL":1,"flankR":1,"waistL":1,"waistR":1,"lowF":4,
 "back":6,"back1":4,"back2":4,"lowB":4,"upper":9,"fore":9,"hand":9,"thigh":9,"shin":9,"instepL":9,"instepR":9}'
node shoot.js "$out/sensors.png" 2 "{\"cs\":${cs:-false},\"noNames\":true,\"look\":[0,0.985,0],\"fov\":18,\"width\":1180,\"height\":985,\"title\":\"$(say 'The sensors of the suit' 'Čidla na obleku')\",
 \"sub\":\"$(say '162 sensors, each in a pocket from below a plate; from outside they are not seen' '162 čidel, každé v důlku zespodu plátu; zvenku nejsou vidět')\",\"sensorLabels\":{\"helmet\":\"$(say 'helmet 12' 'helma 12')\",\"neck\":\"$(say 'neck guard 6' 'nákrčník 6')\",\"upper\":\"$(say 'upper arm 9' 'nadloktí 9')\",\"fore\":\"$(say 'forearm 9' 'předloktí 9')\",
 \"hand\":\"$(say 'glove 9' 'rukavice 9')\",\"thigh\":\"$(say 'thigh 9' 'stehno 9')\",\"shin\":\"$(say 'shin 9' 'bérec 9')\",\"instep\":\"$(say 'boot 9' 'bota 9')\",\"chest\":\"$(say 'chest 6' 'hruď 6')\",\"belly\":\"$(say 'belly 4' 'břicho 4')\",\"sides\":\"$(say 'sides 4' 'boky 4')\",\"lowF\":\"$(say 'below the belt 4' 'pod pasem 4')\",
 \"back\":\"$(say 'back 6' 'záda 6')\",\"ribs\":\"$(say 'ribs 8' 'žebra 8')\",\"lowB\":\"$(say 'loins 4' 'bedra 4')\"},$(two 0.70 "$eyes")}"
