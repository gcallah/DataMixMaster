# Dump from one database and restore to another database. Serverless DBs can't use Atlas's built in migration tools.

# Edit these if you're going the other way
SRC='koukoumongo1.yud9b.mongodb.net'
DEST='vectorcluster.i8wds.mongodb.net'
RESTORE_HMDA=0

# Or pass a specific source/destination with flags
while getopts "s:d:h:" flag
do
  s)
  # Set source database flag with -s
  SRC=$OPTARG
  ;;
  d)
  # Set destination database flag with -d
  DEST=$OPTARG
  ;;
  h)
  # Specify that HMDA data (lots of GBs) should also be migrated
  RESTORE_HMDA=1
  ;;
  \?)
  ;;
done

# Dump from SRC
if RESTORE_HMDA
then
  mongodump --uri mongodb+srv://bk1nyc:${MONGO_PASSWD}@${SRC}/
else
  mongodump --excludeCollection=hmdaDB.* --uri mongodb+srv://bk1nyc:${MONGO_PASSWD}@${SRC}/
else

# Restore to DEST; HMDA is large enough that the connection times out before it can restore it all
# We use --dump to overwrite; will not update records with existing IDs otherwise
mongorestore --uri --nsExclude=hmdaDB.* --dump mongodb+srv://bk1nyc:${MONGO_PASSWD}@${DEST} 

if RESTORE_HMDA
then
  for state in "AL" "AK" "AZ" "AR" "CA" "CO" "CT" "DE" "DC" "FL" "GA" "HI" "ID" "IL" "IN" "IA" "KS" "KY" "LA" "ME" "MT" "NE" "NV" "NH" "NJ" "NM" "NY" "NC" "ND" "OH" "OK" "OR" "MD" "MA" "MI" "MN" "MS" "MO" "PA" "RI" "SC" "SD" "TN" "TX" "UT" "VT" "VA" "WA" "WV" "WI" "WY" "aggregates" "ami"
  do
    mongorestore --nsInclude=hmdaDB.${state} --dump --uri mongodb+srv://bk1nyc:${MONGO_PASSWD}@vectorcluster.i8wds.mongodb.net
  done
fi