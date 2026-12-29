#!/bin/bash

### Not this...
# --- CONFIGURATION ---
#REMOTE_USER="oper"
#REMOTE_IP="rintintin.vlbi.metsahovi.fi"

# --- SSH to remote machine ---
#ssh "${REMOTE_USER}@${REMOTE_IP}"


### Not this for the script... (even though useful for debugging and manual operations)
# Use netcat, i.e. nc, to send commands directly to the tcp socket
# The Jive5ab socket is 2620
# We want to record for about 10 seconds. We do this with sleep 10
# The nc waits for a response from the socket. We can make it wait
# for a response and quit after 1 second with -q 1
#-----echo "<command>" | nc -q 1 rintintin.vlbi.metsahovi.fi 2620-----
### Even though very useful for controlling
# Exit this interface with ctrl + D

# -->
# We use bash internal connection to a tcp socket.
# It opens a connection to the socket and allows to communicate with it.
# With read command, it waits for one line of response, which can then be
# printed to stdio.


##### Note for the record command:
##### We may need to configure the nWriter, i.e. number of disk writers, to larger than 1
##### because of the larger than 8192Mbit/s speed one writer is not enough (2 is good)... 3-4 writers for 16384
##### Jive5ab documentation p. 66-67 of command section (but 96-97 in total pages of the file) Note 4
##### to see the explanation.

##### For the startup commands, see p. 2: jive5ab <options>: use jive5ab -m 3

##### For mounting the disk mountpoints run on Rintintin under /home/oper/bin/flexbuf-disks mount
##### For setting the disks to the mountpoints run in jive5ab set_disks=flexbuff. Return should be 36 and a list of mounted disks

# Filename to save records under /mtn/disk#num
FILENAME="testRfsocOneSecPerFile512Msps"

echo "Filename is $FILENAME"

echo "Recording starting at time"
date -u

# open conn:
exec 3<>/dev/tcp/rintintin.vlbi.metsahovi.fi/2620

# Commands to run jive5ab:
echo "DTS_id?" >&3
read -r response <&3 && echo "$response"

echo "set_disks?" >&3
read -r response <&3 && echo "$response"
if [ "$response" = "!set_disks?  0 : 0 ;" ]; then
   echo "set_disks=flexbuff" >&3
   read -r response <&3 && echo "$response"
fi

echo "mtu=9000" >&3  
read -r response <&3 && echo "$response"

echo "mode=vdif_8192-8192-1-16" >&3   # The rate is the second 8192 for 64MHz counter testing. 16384 for 128MHz
#echo "mode=vdif_8192-16384-1-16" >&3   # The rate is the second 8192 for 64MHz counter testing. 16384 for 128MHz; or for 1024Msps with 16 bit per sample with rfdc
read -r response <&3 && echo "$response"

echo "net_port=192.168.9.2@60000" >&3
read -r response <&3 && echo "$response"

# The values are given in bytes; the first one was the default:
#echo "net_protocol=pudp:8388480:268431360:8" >&3 # The middle one is the file size: important!!!
#read -r response <&3 && echo "$response"
# default was: !net_protocol? 0 : pudp : 4194304 : 134217728 : 8 ; where the middle is 32 times the first
# protocol:soc_buf:work_buf:nbuf      affects performance
#echo "net_protocol=pudp:128500000:257000000:8" >&3 # This is for one second of data with 128MHz clock speed
#read -r response <&3 && echo "$response"
#echo "net_protocol=pudp:1028000000:2056000000:8" >&3 # This is for one second of data with 1024Msps and 16bps
#read -r response <&3 && echo "$response"
# maximum workbufsize i.e. the middle one is 1073741824. Therefore divide the 2056MB by 4, i.e. quarter of a second per file
#echo "net_protocol=pudp:257000000:514000000:8" >&3 # This is for 1/4 second of data with 1024Msps and 16bps; actually 1/2 would have been okay
#read -r response <&3 && echo "$response"
echo "net_protocol=pudp:514000000:1028000000:8" >&3 # This is for 1 second of data with 512Msps and 16bps; so 1/2 second for 1024Msps
read -r response <&3 && echo "$response"



echo "datastream=clear" >&3
read -r response <&3 && echo "$response"

echo "datastream=reset" >&3
read -r response <&3 && echo "$response"

echo "record=nthread:1:2" >&3 # nReaders:nWriters; ## nWriter=1 should be sufficient up to 8192Mbit/s, actually that need 2, because with 1 some packets were dropped
read -r response <&3 && echo "$response" # Use 3 for 16384Mbit/s

echo "record?nthread" >&3 # default 1:1
read -r response <&3 && echo "$response"


# Set disks needed? p. 24 and p. 109
#echo "set_disks=flexbuff" >&3
#read -r response <&3 && echo "$response"
# apparently when not mounted yet?


echo "DTS_id?" >&3
read -r response <&3 && echo "$response"

echo "mode?" >&3
read -r response <&3 && echo "$response"

echo "record=on:$FILENAME" >&3
read -r response <&3 && echo "$response"

sleep 20 # Record for N seconds

echo "record=off" >&3
read -r response <&3 && echo "$response"

#if [ "$response" = "" ]; then
#   echo "ERROR"
#fi

# close connection:
exec 3>&-


echo "Record ready and off"
