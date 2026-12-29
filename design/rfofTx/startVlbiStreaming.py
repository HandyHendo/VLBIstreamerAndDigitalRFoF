import casperfpga
from datetime import datetime, timedelta, timezone
import time

#####!!!!!!!#######
# Make a script, either here or a copy  of this, which can be called with the wanted time for starting the stream.
# Then the streaming logic is, that the user gives the time when to start streaming and that is set to the header
# and then the Python waits for that time until triggering the streaming.
# Also, there could be two options: start at the next tenth second or satart at the given time.
# Where start at the next tenth second would take the time from the datetime.utcnow() and the other as the argument or from a file.
#####!!!!!!!#######

# and / or

#####!!!!!!!#######
### read a file that contains all header word initializations
### and maybe here a function that parses that file
### or one script initializes the system and fpga,
### maybe this, and another file (or more like a libarary)
### is used to control the fpga.
#####!!!!!!!#######


#!!!!!!!!!!!!!!!!!#
# rfdc initialization at some point of the script,
# maybe at the start because once is enough to
# initialize it.
#!!!!!!!!!!!!!!!!!#





##############################################
# Functions to calculate the reference epoch #
# and seconds from the reference epoch for   #
# the next 10th second to start streaming    #
##############################################

# Leap second insertions since 2000-01-01.
# These are represented as the UTC instants immediately AFTER the leap second,
# i.e., 00:00:00 of the following day. If base < leap <= target, add 1 second.
_LEAP_AFTER_UTC = [
    datetime(2006, 1, 1, 0, 0, 0),
    datetime(2009, 1, 1, 0, 0, 0),
    datetime(2012, 7, 1, 0, 0, 0),
    datetime(2015, 7, 1, 0, 0, 0),
    datetime(2017, 1, 1, 0, 0, 0)
    # Add future leap seconds here as needed.
]

def vdif_reference_epoch(year: int, month: int) -> int:
    """
    Compute VDIF reference epoch for a given year and month.

    Epoch is the 6-month period index since 2000-01, modulo 64:
    - 0: 2000-01..2000-06
    - 1: 2000-07..2000-12
    ...
    - 63: 2031-07..2031-12
    - Wraps to 0 at 2032-01.

    Args:
        year: UTC year (e.g., 2026)
        month: UTC month 1..12

    Returns:
        Integer 0..63 (6-bit epoch)
    """
    half = 0 if month <= 6 else 1
    half_index = (year - 2000) * 2 + half
    return half_index % 64


def _epoch_start_utc(dt_utc: datetime) -> datetime:
    """
    Start of the current VDIF reference epoch (UTC) containing dt_utc.
    """
    year = dt_utc.year
    if dt_utc.month <= 6:
        start = datetime(year, 1, 1, 0, 0, 0)
    else:
        start = datetime(year, 7, 1, 0, 0, 0)
    return start


def _count_leap_seconds_in_interval(start_exclusive: datetime, end_inclusive: datetime) -> int:
    """
    Count leap seconds to add in (start_exclusive, end_inclusive].
    """
    count = 0
    for leap in _LEAP_AFTER_UTC:
        if start_exclusive < leap <= end_inclusive:
            count += 1
    return count


def _seconds_since_epoch_including_leaps(target_utc: datetime) -> int:
    """
    Compute VDIF 'seconds from reference epoch' for a given target UTC datetime,
    counting all seconds including leap seconds.

    Returns an integer that may exceed 2^30-1; caller may wrap to 30 bits.
    """
    epoch_start = _epoch_start_utc(target_utc)
    # POSIX seconds difference (excludes leap seconds).
    posix_seconds = int((target_utc - epoch_start).total_seconds())
    # Add leap seconds between epoch_start and target_utc.
    leaps = _count_leap_seconds_in_interval(epoch_start, target_utc)
    return posix_seconds + leaps


def vdif_seconds_from_epoch_next_tenth(now_utc: datetime) -> int:
    """
    Find the next 10-second boundary (at seconds=00,10,20,30,40,50) in UTC,
    wait until the last second before that boundary, then return the VDIF
    'seconds from reference epoch' for that boundary as a 30-bit unsigned integer.

    Args:
        now_utc: Optional current UTC time (timezone-aware). If None, uses current UTC.

    Returns:
        Integer in range [0, 2^30-1] representing seconds from reference epoch for the
        upcoming 10-second boundary.
    """

    # Determine the upcoming 10-second boundary strictly after 'now'.
    # Work with whole seconds; if exactly on boundary, choose the next one (+10s).
    whole_now = now_utc.replace(microsecond=0)
    s = whole_now.second
    delta_sec = 10 - (s % 10)
    if now_utc == whole_now and (s % 10) == 0:
        # Exactly at boundary; move to the next boundary.
        pass
    else:
        # If we had fractional seconds, we still want the upcoming boundary.
        pass

    target = whole_now + timedelta(seconds=delta_sec)

    # Compute VDIF seconds-from-epoch for the target boundary.
    seconds = _seconds_since_epoch_including_leaps(target)

    # Wrap to 30 bits (the field itself rolls over at 2^30 - 1 + 1).
    return target, seconds & ((1 << 30) - 1) 


# Function for reading the time for the vdif header and starting the streaming
def streamStart(start):
    if start == 1:
        # Compute current epoch (example: 2026-04-01 UTC in first half of the year)
        now = datetime.utcnow()
        print(f"UTC time now: {now}")
        epoch6 = vdif_reference_epoch(now.year, now.month)
        print(f"VDIF reference epoch (6-bit): {epoch6}")
        # Write 'epoch6' to the FPGA software register
        fpga.write_int('swreg_ref_epoch_w1', epoch6)

        # Compute the target time and its seconds from reference epoch for the next tenth second
        target_time, seconds_next_10 = vdif_seconds_from_epoch_next_tenth(now)
        print(f"VDIF target time at the next 10th second: {target_time}")
        print(f"VDIF seconds-from-ref-epoch at the next 10th second (30-bit decimal): {seconds_next_10}")
        print("")
        # Write 'seconds_next_10' to the FPGA software register
        fpga.write_int('swreg_sec_from_ref_epoch_init_w0', seconds_next_10)       

        # Wait until the last second before the target.
        print("Waiting until the last second before the target time...")
        last_second = target_time - timedelta(seconds=1)
        while True:
            cur = datetime.utcnow()
            if cur >= last_second:
                # We reached (or passed slightly) the last second before target.
                break
            # Sleep a bit to avoid busy-waiting
            time.sleep(0.05)
        print(f"Last second before target reached at {cur}.") # The variable is seen outside the scope
        print("")

        # Wait slightly so that the fpga is not triggered from the previous pps pulse
        time.sleep(0.2)

        # Set header_timestamp_calculated sw_reg high, after which the next pps pulse triggers the streaming
        print("Enabling streaming and starting all blocks by taking the reset off...")
        fpga.write_int('pkt_rst',0) # The reset has precedence over enable
        fpga.write_int('header_timestamp_calculated',1) # Assert header_timestamp_calculated sw_reg; reset is off --> next pps pulse starts streaming
        cur = datetime.utcnow()
        print(f"Set to wait the pps trigger at time: {cur}...")
        print("")

        # Read streaming_started sw register until it is set as 1
        while True:
            if fpga.read_uint('streaming_started') == 0:
                # Sleep a bit to avoid busy-waiting
                time.sleep(0.05)
            else:
                print("pps triggered and streaming started!")
                break

    elif start == 0:
        print("Resetting all blocks and disabling streaming")
        fpga.write_int('pkt_rst',3) # The reset has precedence over enable
        fpga.write_int('header_timestamp_calculated',0)
    else:
        print("Invalid input argument")


print("Note, that you should call the script with python3 -i <script_name> or already be in the interactive mode because it brings the variables and methods to the shell namespace.")
print("Running a script when already in interactive mode is done by %run -i <script_name>.")
print("This way you can read or write to or from the registers of the fpga.\n")






#############################
# Set values and parameters #
#############################


# Set ip
ip = '10.7.4.28'


# Connect to the board
fpga = casperfpga.CasperFpga(ip)
print("Connected to IP: %s" % (fpga))
print(fpga.is_connected())


# Load program file
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_pps_incl/outputs/rfsoc4x2_stream_vdif_100gbe_pps_incl_2026-04-02_1357.fpg' # Frequency is 64MHz. We test the header initialization and stream triggering with pps.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_pps_incl/outputs/rfsoc4x2_stream_vdif_100gbe_pps_incl_2026-04-07_0852.fpg' # Frequency is 64MHz. We test the header initialization and stream triggering with pps. Previous build did not run. Let's see this one after updating the design after the name was changed from the previous design testing. Previous build did not run. Let's see this one after updating the design after the name was changed from the previous design testing. This ran but sometimes it does not. We try to put 128MHz if that would help.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_pps_incl/outputs/rfsoc4x2_stream_vdif_100gbe_pps_incl_2026-04-07_1133.fpg' # Frequency is 128MHz. We test the header initialization and stream triggering with pps. Now some if this py script code has been changed, at least fixed to use target_time
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_pps_incl/outputs/rfsoc4x2_stream_vdif_100gbe_pps_incl_2026-04-08_0943.fpg' # Frequency is 128MHz. We test the header initialization and stream triggering with pps. Now some if this py script code has been changed: added the check logic wheter the streaming has started
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_pps_incl/outputs/rfsoc4x2_stream_vdif_100gbe_pps_incl_2026-04-08_1232.fpg' # Frequency is 64MHz. With the previous one, the first recorded file did not contain the same time stamp as was set. We got quite close but not on the even second: some samples in the beginning or somewhere in the frames must have dropped, because it did not possibly then record all; or it is because there was not a whole second of data because the file size is half than before. Now let's try with a lower frequency to see if it matters.
# Never tested the 64MHz. Never tested the next one but it has only added a debugging seconds_from_ref_epoch_now register
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_pps_incl/outputs/rfsoc4x2_stream_vdif_100gbe_pps_incl_2026-04-09_1248.fpg' # Frequency is 128MHz. Same as above the 128MHz but just a register to see the seconds since reference epoch real time

# From hereon: rfdc testing in the design
### This is for 16bps, 512Msps, one channel (but actually the same for dual-pol.)
### Note, that for jive5ab we will tell 8192Mbps for single channel and double for dual channel
### Here we have now 2048Msps decimated by 4x to lower to 512Msps, axi4 and user ip clocks are 64MHz
### and the reference clock is 512MHz because we use clock files of lmk 128 --> 256 lmx --> 512 MHz adcs
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2026-04-14_1402.fpg' # User IP clock is 64MHz so again, as before in pps testing, the start won't trigger...
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2026-04-14_1427.fpg' # User IP clock is 64MHz so again, as before in pps testing, the start won't trigger...: therefore we test with this one with an added register, that is the and port even high...
########!!!!!!Hopsanssaa: wrong pll ref. clock ########!!!!!!
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2026-04-14_1454.fpg' # User IP clock is 64MHz and fixed the pll ref. clk to 128MHz. BUT, still does not work!
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2026-04-14_1518.fpg' # Now set the sampling to 1024Msps by decimation of 2x, so the axi4 and user ip are 128MHz.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc_64mhz/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_64mhz_2026-04-15_1210.fpg' # Now set the sampling to 512Msps by decimation of 4x, so the axi4 and user ip are 64MHz. We added the register to check if something comes out from the and-port.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2026-04-15_1252.fpg' # Now set the sampling to 1024Msps by decimation of 2x, so the axi4 and user ip are 128MHz. We added the register to check if something comes out from the and-port. All good, except again Flexbuff just too slow in recording: we lose packets and the start and stop times of vdif headers are not perfectly aligned because of this
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc_64mhz/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_64mhz_2026-04-15_1400.fpg' # Now set the sampling to 512Msps by decimation of 4x, so the axi4 and user ip are 64MHz. We have added delays to the triggering and- and or-ports. Let's see if this works. Yes, it works! So we needed the delays.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl_2026-04-27_1050.fpg' # Now set the sampling to 512Msps by decimation of 4x, so the axi4 and user ip are 64MHz. Final test with the rfdc after first simulating and testign with counter values, which both tests were successfull. Just test that it runs and send data to Flexbuff: works, 2 both channels received.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl_2026-04-27_1229.fpg' # Now set the sampling to 4096Msps with no decimation to create the file to use for RFoF, i.e. final test. Too much for 100 GbE.
#programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl_2026-04-27_1527.fpg' # Now set the sampling to 2048Msps. 4096 is too fast with 16bps. Therefore test this. Works! This is for RFoF.


### Needed to change the fabric and destination IPs. Now match the Rx board. So, the Rx board logic is ready. Now we just make a new build and start testing that everything works


programFile = '/home/casper/work/rfdc_100gbe_development_2026/Developing/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl/outputs/rfsoc4x2_stream_vdif_100gbe_rfdc_2chnl_2026-07-08_1509.fpg' # Sampling is 2048Msps. Two channel RFDC streaming with the Rx board logic already done and tested with counter values and verified that the logic is very precise and works.



print("Loading program file: %s" % (programFile))
fpga.upload_to_ram_and_program(programFile)


# List ports and registers
print("Listing ports and registers")
print(fpga.listdev())


# Initialize and print status of the rfdc
rfdc = fpga.adcs['rfdc']
print("Initialize the rfdc and check status of adcs and dacs")
rfdc.init()
rfdc.status()




# ¤¤¤¤¤¤¤¤¤¤¤¤¤This is for RFoF¤¤¤¤¤¤¤¤¤¤¤¤¤
# Setup the mac core and ARP table for RFoF transmission
ethTx = fpga.gbes['onehundred_gbe']
ipTx = '192.168.9.2'
macTx = 0x1cbe98f6e0
ethTx.configure_core(macTx,ipTx,60000)

c = {
   'arp': {
     '192.168.9.2': 0x1cbe98f6e0,
     '192.168.9.1': 0x1cbe991df0
   }
}

print(c)

for ip, mac in c['arp'].items():
   print("Configuring ip {:s} with mac {:x}".format(ip, mac))
   ethTx.set_single_arp_entry(ip, mac)
# ¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤¤




# Instructional prints for using the registers
print("Write to pkt_rst register values:")
print("- 0 (or 4) for disabling resets")
print("- 1 for 100 GbE reset")
print("- 2 for global packet reset (also test counter)")
print("- 3 for both \n")

#print("Write to counter_en register values:")
#print("- 0 for disable (stop counter from running)")
#print("- 1 for enable (let counter run) \n ")

print("Call function 'streamStart()' with options:")
print("- 0 to reset all blocks and disable streaming")
print("- 1 to start all blocks and start streaming at the next 10th second \n")


# Stop the streamer to setup the header first
print("By default the streamer is off (resets high and streaming disabled) before the header is initialized")
streamStart(0) # Just in case... even though the header_timestamp_calculated register is 0 at startup



#######################
# Write to the header #
# software registers  #
#######################

print("Initializing the header by writing to the registers...")

# Word 0
fpga.write_int('swreg_sec_from_ref_epoch_init_w0',0) # Just zero here, calculated properly when streamStart(1) is called
fpga.write_int('swreg_legacy_mode_w0',0)
fpga.write_int('swreg_invalid_data_w0',0)

# Word 1
fpga.write_int('swreg_ref_epoch_w1',0) # Just zero here, calculated properly when streamStart(1) is called
#fpga.write_int('swreg_data_frames_per_second',15625)     ### with decimation of 2x this is 499 999 without decimation is 999999
                                                             ### 249999 for the 128MHz clock
                                                             ### 124999 for the 64MHz clock
                                                             ### 62499 for the 32MHz clock

                                                             ### --> Actually, for 128MHz, true frame per second is 250 000 frame/s, yes, when using 128bit/sample.
                                                             ### But, for the VDIF we are giving it the 16 bit/sample, so this value is divided by 8 = 31 250 frame/s.
                                                             ### Therefore, the true data transmission rate is different than what is in the VDIF data rate, now
                                                             ### that we are simulating it. VDIF does not allow 128bit/sample, so cannot test. Let us hope, that
                                                             ### this fixes everything and the baseband can then read the frame_rate correctly.
                                                             ### OR, alternatively, we could use 8 channels, where 8*16bits would be the one 128-bit word, and then 
                                                             ### the 250 000 frames/sec would be valid.

                                                             ### Then for 64MHz we will use 15625 frame / sec.
                                                             ### !!!!!!!!!!!!!!Note, read this!!!!!!!!!!!
                                                             ### The value should be the actual calculated one for the sw_register, because earlier we reset 
                                                             ### the #frame one frame too early.
                                                             ### When we set the actual 31250 frame/s for 128MHz, we give the 31249 for the last frame, increment the
                                                             ### frame counter, which then resets to 0 at 31250 frames.
#fpga.write_int('swreg_data_frames_per_second',31250)     ### with decimation of 2x this is 499 999 without decimation is 999999
#fpga.write_int('swreg_data_frames_per_second',125000)     ### This is for 16bps, 512Msps, one channel (but actually the same for dual-pol.)
                                                          ### Note, that for jive5ab we will tell 8192Mbps for single channel and double for dual channel
                                                          ### Here we have now 2048Msps decimated by 4x to lower to 512Msps, axi4 and user ip clocks are 64MHz
                                                          ### and the reference clock is 512MHz because we use clock files of lmk 128 --> 256 lmx --> 512 MHz adcs
#fpga.write_int('swreg_data_frames_per_second',250000)     ### This is for 16bps, 1024Msps, one channel (but actually the same for dual-pol.), which becomes 16384Mbps


fpga.write_int('swreg_data_frames_per_second',500000)      ### This is for 16bps, 2048Msps, which becomes 65536Mbps dual channel
#fpga.write_int('swreg_data_frames_per_second',750000)      ### This is for 16bps, 3072Msps, which becomes 98304Mbps dual channel
#fpga.write_int('swreg_data_frames_per_second',1000000)     ### This is for 16bps, 4096Msps, which becomes 131072Mbps dual channel


# Word 2
fpga.write_int('swreg_data_frame_length_w2',1028)            ### (32B header + 8192B payload) / 8 = 1028 units of 8 bytes
fpga.write_int('swreg_log2chns_w2',0)
fpga.write_int('swreg_vdif_v_w2',0)

# Word 3
fpga.write_int('swreg_real_complex_w3',0)
fpga.write_int('swreg_bit_per_sample_w3',15)
fpga.write_int('swreg_thread_id_w3',0)
fpga.write_int('swreg_station_id_w3',0)

fpga.write_int('swreg_thread_id_w3_chnl2',1)   # Second channel has ThreadID == 1

# Word 4
fpga.write_int('swreg_eud_w4',0)
fpga.write_int('swreg_edv_w4',0)

# Word 5
fpga.write_int('swreg_eud_w5',0)

# Word 6
fpga.write_int('swreg_eud_w6',0)

# Word 7
fpga.write_int('swreg_eud_w7',0)


print("... done.")



###################
# Start streaming #
###################
print("")
print("")
print("")
print("Calling streamStart(1) to calculate initial timestamp and start streaming...")
print("")
print("")
print("")

streamStart(1)

# !!!!!!!!!!!!!!!!!!!!Create here a logic that reads that the pps has been read, i.e. the sticky bit !!!!!!!!!!!!!!!!!!!!
# <code to check whether the sticky bit for streaming enable is asserted>
#print("Streaming started.")


### Earlier notes:
### First study baseband library and how its VDIF capabilities can be used.
### Tuomas is looking for the code how to start recording a data stream on Flexbuff.
### When the baseband is studied and a shell script is written (see below)
### initialize the fpga with this py-script, then start recording on Flexbuff,
### start streaming, then stop streaming and recording, after which the shell script is used
### to fetch the data files and it could also call another python scrip that uses baseband to
### read the files.

### ...It would be handy to have a script which starts and stops recording
### aswell: first this py-script to initialize fpga, then second script to start recording start streaming and stop recording
### stop streaming, and a third script to fetch the data and use baseband to read the files. Maybe in a final version
### one script does all of this...

### Make a shell script that starts the virtual environment basebandEnv, 
### ssh's to Rintintin and fetches the VDIF data files to the VM. Then,
### it uses the environment's interpreter, with which the baseband
### library commands can be run to read the VDIF files.

### Roach2 python code vdif.py uses some automation to calculat for instance
### from the bits/s the time samples per frame. Then, r2dbe_start.py initializes
### the fpga, rfdcs and the header.
