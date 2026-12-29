# VLBIstreamerAndDigitalRFoF

VLBI streamer and digital RFoF implemented on RFSoC 4x2 board by Matias Hendolin

Streamer: direct sampling 14 bps zero-padded to 16 bps in 8192 B payload VDIF frames over 100 GbE; dual-channel == dual-polarization separated with Thread ID (VDIF).

RFoF Rx: receive these VDIF frames, read the frame header, detect polarization from Thread ID, drive two DACs and reproduce the original analogue signal.

Ideally this digital RFoF has only losses in the AD and DA conversions whilst the link itself is lossless.

## License

The source design files, MATLAB/Simulink models, scripts, and documentation 
authored by me in this repository are licensed under the MIT License. I keep all rights to master's thesis presentations and the
master's thesis file (which is not in this repository but a link is provided). See
`LICENSE` for details.

This project was developed using MATLAB/Simulink, the CASPER toolflow, and
AMD/Xilinx tools for the Real Digital RFSoC 4x2 board based on the
AMD/Xilinx XCZU48DR device.

This repository does not license or redistribute MATLAB/Simulink, CASPER,
AMD/Xilinx Vivado, AMD/Xilinx IP, Real Digital board support files, or any
other third-party tools or IP except where explicitly stated. Those components
remain subject to their own licenses.

Prebuilt FPGA bitstream files (fpg and dtbo) may be provided for convenience and reproducibility.
When provided, they may contain generated, configured, or compiled forms of third-party IP
blocks and toolflow components. The MIT License applies only to the portions
of the design authored by me, not to any third-party IP or tool-generated
components included in or required by the bitstreams.

## Work shared in this repository

The files in this repository have originally been designed during 2026 in my master's thesis. See the thesis pdf provided.
These designs are further developed by me. I am open for collaboration especially with other
radio astronomical observatories. Real Digital provides a manual of the RFSoC 4x2 and
AMD a schematic of the XCZU48DR both free in the Internet.

## Master's thesis submitted 23.11.2026

My master's thesis file may be downloaded from Aalto University's official docs pages:
https://urn.fi/URN:NBN:fi:aalto-202612149721

## New triple-band receiver for Metsähovi Radio Observatory (MRO) in 2027

Max Planck Institute for Radio Astronomy has designed a shared optical path triple-band receiver on K, Q and W bands. Find description at
https://www.mpifr-bonn.mpg.de/technology/electronics/projects/vlbi3band. Many other technologies, systems and data pipelines are being
developed and implemented at MRO. Importantly, related to my digital electronics work, a triple-band digital backend has been designed in-house for the same RFSoC as my work here
by D.Sc. (Tech.) Kaj Wiik for single-dish operations. Total digitized bandwidth is 224 GHz. I will mostly be responsible for the VLBI part of this backend.

## Work after the master's thesis

I plan to continue the digital RFoF to a product version that would be used in Metsähovi Radio Observatory as a signal transmission
method for a VLBI backend. After that, I continue with the streamer by implementing a triple-band version, a channelizer, 2-bit requantization and IQ-sampling mode.
Possible addition may be to implement ADC interleaving since the single-dish triple-band backend uses an analog board to feed the ADCs with IQ-mixing (90-degree shift) and 180-degree
shifter to enable 16 GHz bandwidth per ADC.
