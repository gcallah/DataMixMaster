2,$s/^ *\([0-9][0-9][0-9][0-9][0-9]\).*/db.AR.updateMany({county_code: \1}, {$set: {county_code: '\1'}})
