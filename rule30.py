import argparse
import base64
import math
import paho.mqtt.client as mqtt
import random
import subprocess
import time

import decode
from grid import *

parser = argparse.ArgumentParser(prog="Rule30",description="Flipdot Cellular Automata Renderer")
parser.add_argument('-v', '--verbose', action='store_true')

args = parser.parse_args()

def encode(grid):
  buffer = []
  for x in range(84):
    col = 0
    for y in range(8):
      col = col >> 1
      if cell(grid, x, y, 0):
        col |= 0x80
    buffer.append(col)
  return bytearray(buffer)

mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqttc.connect('localhost')
mqttc.loop_start()

def set_buffer(index):
  mqttc.publish('nh/flipdot/comfy/buffer', index)

def send_raw(message):
  mqttc.publish('nh/flipdot/comfy/raw', message)

def send_text(message):
  mqttc.publish('nh/flipdot/comfy/text', message)

set_buffer(6)

grid = mkgrid(84, 8, 0)
setcell(grid, 42, 0, 1)

rule = 30

def frame(grid):
  grid.insert(0, grid.pop(-1))

  for x in range(84):
    pattern = cell(grid, x - 1, 1, 0) & 1
    pattern |= (cell(grid, x    , 1, 0) & 1) << 1
    pattern |= (cell(grid, x + 1, 1, 0) & 1) << 2

    setcell(grid, x, 0, (rule >> pattern) & 1)
    #print(f"({x}, 1) -> P{pattern:x} {rule >> pattern:x} {(rule >> pattern) & 1}")

for t in range(120):
  frame(grid)
  #pg(grid, lambda x: str(x))
  #print()
  send_raw(encode(grid))
  if args.verbose:
    decode.output(f)
  time.sleep(0.5)

send_text("RULE 30!")

time.sleep(10)
set_buffer(0)

mqttc.loop_stop()

