val = 0xCAFE

last_four = val & 0xF
count_bits = (last_four & 1) + ((last_four >> 1) & 1) + ((last_four >> 2) & 1) + ((last_four >> 3) & 1)
test_three_bits_on = count_bits >= 3
print(test_three_bits_on)

part1 = (val & 0x00FF) << 8
part2 = (val & 0xFF00) >> 8
reverse_byte_order = part1 | part2
print(hex(reverse_byte_order))

rot = (val << 4) & 0xFFFF
rot |= (val >> 12)
print(hex(rot))
