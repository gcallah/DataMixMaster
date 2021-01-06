
export PROJ_DIR=$PWD
export CSS_DIR="$PWD/scripts/css"
export PYTHONPATH=$PWD
export DATA_DIR=$PROJ_DIR/data
export API_DATA=$DATA_DIR/APIs.json
export AQL_DIR=$PROJ_DIR/aql_queries
export SOURCE_DIR=$PROJ_DIR/source
export OUTPUT_DIR=$PROJ_DIR/sfa/hmda
export HTML_TEMPLATES=$PROJ_DIR/sfa/templates
export SCRIPTS_DIR=$PROJ_DIR/scripts


source $PROJ_DIR/scripts/hmda.sh $1
