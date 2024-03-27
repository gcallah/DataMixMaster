# Dump from one (serverless) database and restore to another database. Serverless DBs can't use Atlas's built in migration tools.

SRC='koukoumongo1.yud9b.mongodb.net'
DEST='vectorcluster.i8wds.mongodb.net'

while getopts "s:d:" flag
do
  s)
  # Set source database flag with -s
  SRC=$OPTARG
  ;;
  d)
  # Set destination database flag with -d
  DEST=$OPTARG
  ;;
  \?)
  ;;
done

# Dump from KouKouMongo1
mongodump --uri mongodb+srv://bk1nyc:${BK1_MONGO_PASSWD}@${SRC}/

# Restore to VectorCluster; HMDA is large enough that the connection times out before it can restore it all
mongorestore --uri --nsExclude=hmdaDB.* mongodb+srv://bk1nyc:${BK1_MONGO_PASSWD}@${DEST} 

for state in "AL" "AK" "AZ" "AR" "CA" "CO" "CT" "DE" "DC" "FL" "GA" "HI" "ID" "IL" "IN" "IA" "KS" "KY" "LA" "ME" "MT" "NE" "NV" "NH" "NJ" "NM" "NY" "NC" "ND" "OH" "OK" "OR" "MD" "MA" "MI" "MN" "MS" "MO" "PA" "RI" "SC" "SD" "TN" "TX" "UT" "VT" "VA" "WA" "WV" "WI" "WY" "aggregates" "ami"
do
  mongorestore --nsInclude=hmdaDB.${state} --uri mongodb+srv://bk1nyc:${BK1_MONGO_PASSWD}@vectorcluster.i8wds.mongodb.net
done

# If you don't have the password to bk1nyc, use gcallah, which you ought to have.