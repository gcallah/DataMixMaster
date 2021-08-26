export KOUKOU_HOME=${KOUKOU_HOME:-"/home/athenakoukou/APIMixMasterProd"}
set -a; source $KOUKOU_HOME/.env; set +a

cd $KOUKOU_HOME

make user_report
