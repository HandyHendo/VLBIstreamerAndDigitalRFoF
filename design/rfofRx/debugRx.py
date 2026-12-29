

# Enable and we of first fifo
print("print(fpgaRx.read_uint('enable_first_fifo_out'))")
print(fpgaRx.read_uint('enable_first_fifo_out'))

print("print(fpgaRx.read_uint('we_first_fifo_out'))")
print(fpgaRx.read_uint('we_first_fifo_out'))



# Header and ThreadID related
print("fpgaRx.read_uint('ThreadID_slice_out')")
print(fpgaRx.read_uint('ThreadID_slice_out'))

print("print(fpgaRx.read_uint('ThreadID_out'))")
print(fpgaRx.read_uint('ThreadID_out'))

print("print(fpgaRx.read_uint('frame_valid_out'))")
print(fpgaRx.read_uint('frame_valid_out'))

print("print(fpgaRx.read_uint('swreg_bitpersample_out'))")
print(fpgaRx.read_uint('swreg_bitpersample_out'))



# First fifo output signals of fullness
print("print(fpgaRx.read_uint('first_fifo_full'))")
print(fpgaRx.read_uint('first_fifo_full'))
print("print(fpgaRx.read_uint('first_fifo_percent_full'))")
print(fpgaRx.read_uint('first_fifo_percent_full'))
print("print(fpgaRx.read_uint('first_fifo_full_counter_reg'))")
print(fpgaRx.read_uint('first_fifo_full_counter_reg'))
print("print(fpgaRx.read_uint('first_fifo_word_count'))")
print(fpgaRx.read_uint('first_fifo_word_count'))



# Second stage ThreadID == 0 fifo output signals of fullness
print("print(fpgaRx.read_uint('thrid0_fifo_full'))")
print(fpgaRx.read_uint('thrid0_fifo_full'))
print("print(fpgaRx.read_uint('thrid0_fifo_percent_full'))")
print(fpgaRx.read_uint('thrid0_fifo_percent_full'))
print("print(fpgaRx.read_uint('thrid0_fifo_full_counter_reg'))")
print(fpgaRx.read_uint('thrid0_fifo_full_counter_reg'))
print("print(fpgaRx.read_uint('thrid0_fifo_word_count'))")
print(fpgaRx.read_uint('thrid0_fifo_word_count'))




# Second stage ThreadID == 1 fifo output signals of fullness
print("print(fpgaRx.read_uint('thrid1_fifo_full'))")
print(fpgaRx.read_uint('thrid1_fifo_full'))
print("print(fpgaRx.read_uint('thrid1_fifo_percent_full'))")
print(fpgaRx.read_uint('thrid1_fifo_percent_full'))
print("print(fpgaRx.read_uint('thrid1_fifo_full_counter_reg'))")
print(fpgaRx.read_uint('thrid1_fifo_full_counter_reg'))
print("print(fpgaRx.read_uint('thrid1_fifo_word_count'))")
print(fpgaRx.read_uint('thrid1_fifo_word_count'))


# Second stage fifo read enable
print("print(fpgaRx.read_uint('second_stage_fifo_re'))")
print(fpgaRx.read_uint('second_stage_fifo_re'))





# Error printouts
print("print(fpgaRx.read_uint('frameWordCountError'))")
print(fpgaRx.read_uint('frameWordCountError'))

print("print(fpgaRx.read_uint('ThreadIDalternationErrors'))")
print(fpgaRx.read_uint('ThreadIDalternationErrors'))

print("print(fpgaRx.read_uint('ThreadIDnot0or1Errors'))")
print(fpgaRx.read_uint('ThreadIDnot0or1Errors'))

print("print(fpgaRx.read_uint('rx_overrun'))")
print(fpgaRx.read_uint('rx_overrun'))

print("print(fpgaRx.read_uint('rx_bad_frame'))")
print(fpgaRx.read_uint('rx_bad_frame'))
#print(fpgaRx.read_uint('rx_bad_frame1'))



# End of frame before the first fifo and sof and eof after the fifo
print("print(fpgaRx.read_uint('rx_eof'))")
print(fpgaRx.read_uint('rx_eof'))

print("print(fpgaRx.read_uint('rx_start_of_frame_out'))")
print(fpgaRx.read_uint('rx_start_of_frame_out'))

print("print(fpgaRx.read_uint('rx_eof_fifo_read_out'))")
print(fpgaRx.read_uint('rx_eof_fifo_read_out'))





