import casperfpga
import time


def receiveStart(start):
    if start == 1:
        print("Starting reception by taking reset off")
        fpgaRx.write_int('pkt_rst',0)
    elif start == 0:
        print("Stopping reception by setting reset")
        fpgaRx.write_int('pkt_rst',3)
    else:
        print("Invalid input argument")




# Set values
ip = '10.7.4.27'
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-04_1215.fpg' # rx_ack == 0
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-04_1236.fpg' # rx_ack == rx_end_of_frame
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-04_1258.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-04_1411.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-04_1607.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. No effect. We added the ARP tables values manually and now it works!
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-05_1502.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. Therefore, for this one we add a bram write with a constant block to see what values there comes when the we is all the time on. For the next one we use as the we the lsb of the four bit rx_valid signal. Actually, maybe the constant is not allowed as such for the we, so let's try to build it with using the lsb of the rx_valid now. Actually, that did not work either, so let's take the new snapblock away and try again. This one is now again with the delay but without the new snapshot. It really needed the delay!!!! Works!!!!
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-05_1514.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. Therefore, for this one we use for the write enable the lsb of the four bit rx_valid signal. For the next one, test to a constant block of 1. The result was as expected all 15's.
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-05_1541.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. Therefore, for this one we use for the write enable a constant block of 1. This one received the shifted values that were shown in the second 128-bit word, and the rx_valid was still during other time 1110 and when receiving 1111.
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-07_1024.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. We use as the Tx the pps_incl-file that sends counter values on all four words, the header at the start of the frame and also half word at the end. Write enable is constant 1 for all snapshots so that they are as synchronized as possible
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-07_1157.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. We use as the Tx the pps_incl-file that sends counter values on all four words, the header at the start of the frame and also half word at the end. Write enable is now for all snapshots as the rx_valid's lsb. This works! So at 15 we see the counter values.
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-07_1219.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. We use as the Tx the pps_incl-file that sends counter values on all four words, the header at the start of the frame and also half word at the end. Now we test with constant 1 for all snapshots

################# Note that until this point the rx_valid signal was one bit. After this point we changed the files under jasper library (grep for original) and should have a 4 bit signal #####################


#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-08_1132.fpg' # rx_ack == 0, tx_data == 0, rst_overrun_counter added, enabled large tx frames. Since the transmission worked, we want to learn how the rx_valid signal works. We use as the Tx the pps_incl-file that sends counter values on all four words, the header at the start of the frame and also half word at the end. Now we test with constant 1 for all snapshots
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-08_1431.fpg' # Now we added a mux to choose how to write to the snapshots. Especially we want to test now with the write enable from the rx_valid low bit and monitor meanwhile the snapshots and also the eof signal. Try also with the constant 1 write enable to see better the eof signal. The eof could be used for slicing the last word with a mux choosing the data path as slice256. Here we have to observe what happens. Because for a FIFO the bus width has to be defined. Therefore, we need to think how this whole logic to dacs can be done.


#### For the next one we want to slice the last word, because it seems to have some artefact of other adjecent registers or so.
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-08_1514.fpg' # Now we added a mux to choose how to write to the snapshots. Especially we want to test now with the write enable from the rx_valid low bit and monitor meanwhile the snapshots and also the eof signal. Try also with the constant 1 write enable to see better the eof signal. The eof could be used for slicing the last word with a mux choosing the data path as slice256. Here we have to observe what happens. Because for a FIFO the bus width has to be defined. Therefore, we need to think how this whole logic to dacs can be done. Now there is the slice for the last word.
#programFileRx = '../../rfdc_100gbe_development_2026/NewTesting/test100gbetxrx/rfsoc4x2_onehundred_gbe_testing_rx_board/outputs/rfsoc4x2_onehundred_gbe_testing_rx_board_2026-05-08_1553.fpg' # Now there is the slice for the last word and we fixed delay


##### Now the receiving logic is ready: we upload first this file to the Rx board and then the dual-channel counter Tx firmware to the Tx board and check with the snapshot read method that the packets are received correctly.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-06-29_0912.fpg' # This build: frames were received, many counters were incremented, for instance the rx_eof swreg and everything seemed to be fine, even the bits/sample was read correctly from the header, but the ThreadID was not read correctly. It was all the time only 2, which is the initial value of the register driving it
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-06-29_1542.fpg' # Here was a wrong slice for the rst signal
#!!!!!!!!!!!!!!!!
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-06-30_1356.fpg' # Otherwise good now, with the new slice for the rst signal, but the ThreadID is not sliced correctly. Here the header is in the right place and no errors for the frame size.
#!!!!!!!!!!!!!!!!
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-06-30_1527.fpg' # New slice for the ThreadID. Now timing is again all around: the header is not in the place where it is supposed to be. THE PROBLEM: ThreadID was read incorrectly because it was read from the wrong word.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-02_1313.fpg' # New slice for the ThreadID, now from the correct word. And finally the ThreadID was read correctly: both the ThreadID 0 and 1 were read and data was put to the second stage of fifos and then to the muxes. So the data was read from brams at the end of the design right before the DACs. But, the timing again went wrong and therefore the data at the end is not valid, because the header was again in the wrong place. We make a new build with reset signals that reset now everything.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-02_1348.fpg' # New reset signals added for making everything reset in the case of a problem. Still no correct timing. Header is off.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-03_1057.fpg' # Modification: read 100 eof signals before letting data to be forwarded
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-03_1451.fpg' # make the bram write enable to be from the read enable of the first fifos stage


## At this point, we updated the Tx firmware to have an rfdc block. This made everything locked so after the startup (i.e. uploading the firmwares to the boards) the system worked except the receiver second stage fifos were full. For the next we added counters to count how many times there was an fifo overflow.

#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-06_1321.fpg' # add fifo overflow counters. Here was the second fifo stage 512 when starting to read
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-06_1359.fpg' # Put here the second fifo stage 256 when starting to read. Maybe does not have time to overflow then.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-06_1457.fpg' # Put here the second fifo stage 256 when starting to read. The previous overflowed. Therefore, start reading at 256 but double the size of the FIFOs to 4096 words. Also, add word count swregisters to the second stage and modify the percentage full signal in the first stage fifo.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-06_1516.fpg' # Put here the second fifo stage 256 when starting to read. The previous overflowed. Therefore, start reading at 256 but double the size of the FIFOs to 4096 words. Also, add word count swregisters to the second stage and modify the percentage full signal in the first stage fifo. Add second stage fifo percentage signals now when I know how it works
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-07_1031.fpg' # Now we have an sw reg in the re of last fifos and bram in payload_valid; also fixed delay to write to bram after shuffle payload; and actually the last fifos are now 8192 deep
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-07_1255.fpg' # Brams in the threadid0 to verify that the data is really going there in a correct manner. Then, if yes, delete brams so that they do not take up all of the available space. And possibly, delete some of the sw regs for the same reason.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-07_1330.fpg' # Yes, all should be alright with the data and write enable. So now deleted brams and try again with this build.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-07_1406.fpg' # The previous did not help, still full the second stage fifos. Let us try deleting more brams, sw regs and decreasing the size of the fifos to 2K.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-07_1444.fpg' # Again the previous had it stuck. Now for this one, changed the read out of the last fifos as >=256 so that the signal would be up for longer.

#### Alright: finally works! Let's see, the fifos were still almost full but we fixed the read enable so now at least that issue is solved. Let's see if just increasing the fifo size fixes that problem or do the fifos fill to much in any case. In which case there is something wrong and for some reason the timing that I have calculated does not match (the read once per four cycles).

#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-08_1236.fpg' # Fixed the mux delay in eof

#### AND IT WORKED!

#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-08_1315.fpg' # This is the last one, for which we changed back the second stage fifos read out to start exactly at 256 words and also changed slightly the brams and wrote comments in the design as well as cleaned it.

#### But there was an arbitrary delay between the two polarizations, i.e. the two different ThreadID channels.
#### We try multi-tile-synchronization. Need to make a new build.

#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-13_1040.fpg' # MTS on. Added the rfdcRx.run_mts
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-13_1554.fpg' # The previous has not been tested. So test that first. We will make the conda, so that should then have the latest casperfpga version and all versions compatible with each other.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-07-14_1418.fpg' # Because the MTS was not working on either the machines of mine or Bela, we change the rfdc so that all tiles are enabled and all tiles have a multi-tile-sync. Everything is now on on this one.
#programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-09-17_1507.fpg' # Now, the output of the DAC is 30 instead of the 20 that it was before. This is because at -20 dBm input to ADCs, the output was about -30 dBm. When increasing the power put to the ADCs, the power of
                                                                                                                                        # DACs was also increased, but not completely proportionally. At -5 dBm input to ADC the output was about -20 dBm. So we test to increase the power of the DACs by altering the parameter
# Those input values written above were with a -6 dB split, so -5 dBm is -11 dBm etc.

# Above, the DAC output was only set to port A whilst B had still 20. We noticed that the B channel did not respond to changing the input signal level, it stayed at -35 dBm. The A instead changed linearly from -35 to -20 dBm when changing the input level from -26 to -11 dBm.
# Then I tried to change the output power parameter to 50, but it said that the range of that value is (2.25, 40.5). Therefore, the next build is with DAC output value of 40.
programFileRx = '../../rfdc_100gbe_development_2026/Developing/rfsoc4x2_rfof_vdif_rx/outputs/rfsoc4x2_rfof_vdif_rx_2026-09-18_1213.fpg' # With this new 40 parameter: the difference between the ADC-in-Power and DAC-out-Power is 3 dB. With -10 dBm in to the ADC, we got -13 dBm out from the DAC.
# Let us therefore put in the zero-baseline test an amplifier before the split of the noise source to get the -10 dBm for the ADC and then attenuate the direct cable case to bring it down to -13 dBm



fpgaRx = casperfpga.CasperFpga(ip)

print("Connected to IP: %s" % (fpgaRx))

print(fpgaRx.is_connected())

print("Loading program file: %s" % (programFileRx))

fpgaRx.upload_to_ram_and_program(programFileRx)

# List ports and registers
print("Listing ports and registers")
print(fpgaRx.listdev())


# Setup mac core and ARP tables
ethRx = fpgaRx.gbes['onehundred_gbe']
ipRx = '192.168.9.1'
macRx = 0x1cbe991df0
ethRx.configure_core(macRx,ipRx,60000)


c = {
   'arp': {
     '192.168.9.2': 0x1cbe98f6e0,
     '192.168.9.1': 0x1cbe991df0
   }
}

print(c)

for ip, mac in c['arp'].items():
   print("Configuring ip {:s} with mac {:x}".format(ip, mac))
   ethRx.set_single_arp_entry(ip, mac)


# Initialize and print status of the rfdc
rfdcRx = fpgaRx.adcs['rfdc']
print("Initialize the rfdcRx and check status of adcs and dacs")
rfdcRx.init()
rfdcRx.status()


# Enable Multi-Tile-Synchronization (MTS) for DAC tiles
print("Enable Multi-Tile Synchronization (MTS) for DAC tiles")
rfdcRx.run_mts(rfdcRx.DAC_TILE)
time.sleep(1)
print("Done")

print("Writing receiveStart(0), i.e. pkt_rst == 3, to reset the whole design; gbe_rst == pkt_rst(1), rst == pkt_rst(2)")
receiveStart(0)
#fpgaRx.write_int('pkt_rst',3)
time.sleep(2)
print("Writing receiveStart(1), i.e. pkt_rst == 0, to start waiting for incoming frames")
receiveStart(1)
#fpgaRx.write_int('pkt_rst',0)
