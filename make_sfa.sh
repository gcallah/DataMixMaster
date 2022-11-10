#!/bin/sh

export KOUKOU_HOME=${KOUKOU_HOME:-"/home/sfadashboard/APIMixMaster"}
export WHICH_DASH=sfa

cd $KOUKOU_HOME

TEST_MODE=0 make sfa
