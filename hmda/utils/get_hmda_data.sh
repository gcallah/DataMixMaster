#!/bin/bash

show_help() {
cat << EOF
Usage: get_hmda_data [-xh] [-s STATE] [-y YEAR]
Runs hmda_download, then hmda_install. Default options are every year and every state.
By default runs on local database, -x runs the install on the actual database server
EOF
}

X_VAL=""
S_VAL=""
Y_VAL=""

while getopts 'xhs:y:' OPTION; do
	case "$OPTION" in
		h)
			show_help
			exit 0
			;;
		x)
			X_VAL="-x"	
			;;
		s)
			declare -a STATES=($OPTARG)
			S_VAL="-s $STATES"	
			;;
		y)
			declare -a YEARS=($OPTARG)
			Y_VAL="-y $YEARS"	
			;;
	esac
done

bash ./hmda_download.sh $S_VAL $Y_VAL
bash ./hmda_import.sh $X_VAL $S_VAL $Y_VAL
