file = open("../raw_data/2022_mlar_test.csv")

import header_diff as hdiff

print(hdiff.lar_header_diff())

for line in file:
    print(line)
