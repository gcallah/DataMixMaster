#!/usr/bin/awk -f
#
# Process HUD AMI files into a good format for our DB.
# They move the median income from year-to-year!

BEGIN {
    FS = ","
    HEADER = "year.int32(),state.string(),county_fips.string(),median_income.int32()"
    if (ARGC < 2) {
        print "You must pass in the year for the data." > "/dev/stderr"
        exit 1
    }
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
    $2 = substr($2, 0, 5)
}

# eliminate naughty states without county data
$1 == "CT" || $1 == "ME" || $1 == "MA" || $1 == "NH" || $1 == "RI" || $1 == "VT" {
    next
}

{
    print YEAR "," $1 "," $2 "," $7
}
