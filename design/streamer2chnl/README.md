# Dual-channel streamer
This directory contains three builds of dual-channel VLBI streamer designs with rfdc block:
1. 2026-04-27_1050  512Msps
2. 2026-04-27_1229  4096Msps
3. 2026-04-27_1527  2048Msps

The first one is with slow 64MHz fpga fabric clock with 512Msps * 16 bps = 8192Mbit/s per channel --> 16 384 Mbit/s total.
The second one is with 512MHz fpga fabric clock with 4096Msps * 16bps = 65536Mbit/s per channel --> 131 072 Mbit/s total, 
 - Which is too much for the 100 GbE link. No 100_gbe_overflow assertion, i.e. the data is sent but we cannot be certain that it goes through the link.
The third is with 256MHz fpga clock and 2048Msps --> 65536Mbit/s total.
We could make a fourth one with 3072Msps --> 98304Mbit/s total.

The slx is with the 2048Msps.
