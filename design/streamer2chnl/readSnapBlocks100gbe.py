import time

fpga.snapshots.snapshot.arm()
fpga.snapshots.snapshot1.arm()
fpga.snapshots.snapshot2.arm()
fpga.snapshots.snapshot3.arm()

fpga.write_int('snapblock_start',0)
#time.sleep(2) # Sleep for n seconds
fpga.write_int('snapblock_start',1)

#time.sleep(4) # Sleep for n seconds to let lower frequencies fill up the bram

snapshotDataVariable  = fpga.snapshots.snapshot.read(arm=False)['data']
snapshotDataVariable1 = fpga.snapshots.snapshot1.read(arm=False)['data']
snapshotDataVariable2 = fpga.snapshots.snapshot2.read(arm=False)['data']
snapshotDataVariable3 = fpga.snapshots.snapshot3.read(arm=False)['data']

print(snapshotDataVariable)
print(snapshotDataVariable1)
print(snapshotDataVariable2)
print(snapshotDataVariable3)
