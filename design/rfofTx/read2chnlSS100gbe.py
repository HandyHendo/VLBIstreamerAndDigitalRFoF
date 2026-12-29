import time

fpga.snapshots.snapshot4.arm()
fpga.snapshots.snapshot5.arm()
fpga.snapshots.snapshot6.arm()
fpga.snapshots.snapshot7.arm()

fpga.write_int('snapblock_start1',0)
#time.sleep(2) # Sleep for n seconds
fpga.write_int('snapblock_start1',1)

#time.sleep(4) # Sleep for n seconds to let lower frequencies fill up the bram

snapshotDataVariable4 = fpga.snapshots.snapshot4.read(arm=False)['data']
snapshotDataVariable5 = fpga.snapshots.snapshot5.read(arm=False)['data']
snapshotDataVariable6 = fpga.snapshots.snapshot6.read(arm=False)['data']
snapshotDataVariable7 = fpga.snapshots.snapshot7.read(arm=False)['data']

print(snapshotDataVariable4)
print(snapshotDataVariable5)
print(snapshotDataVariable6)
print(snapshotDataVariable7)
