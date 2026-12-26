# CAN Log Parser

A Python tool that reads a raw CAN bus log and decodes J1939 signals
into readable values.

## Signals decoded
- Engine speed (PGN 61444, CAN ID 0CF00400): rpm
- Vehicle speed (CAN ID 18FEF100): km/h
- Coolant temperature (CAN ID 18FEEE00): degrees C

## How to run
python3 parse_log.py sample.log

## Example output
0.00 s  Engine speed (rpm)     1450.0
0.01 s  Vehicle speed (km/h)   20.0
0.02 s  Coolant temp (C)       85

## Background
Built from six years of mining equipment diagnostics experience
with CAN J1939 on Cat, Epiroc and Sandvik machines.
