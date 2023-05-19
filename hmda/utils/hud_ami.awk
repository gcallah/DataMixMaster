#!/usr/bin/awk -f
#
# Process HUD AMI files into a good format for our DB.

BEGIN {
    FS = ","
    HEADER = "year,state,county_fips,median_income"
    YEAR = ARGV[1]
    delete ARGV  # so awk won't try to open the year as a file
}


# process headers
/State_Alpha,fips2010/ {
    print HEADER
    next
}

# process fips down to 5-digit
/[0-9]{9}/ {
    $2 = substr($2, 5)
}

# eliminate naughty states without county data
$1 == "CT" || $1 == "ME" || $1 == "MA" || $1 == "NH" || $1 == "RI" || $1 == "VT" {
    next
}

{
    print YEAR "," $1 "," $2 "," $4
}
