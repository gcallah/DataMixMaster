# Copyright © 2020 API MixMaster LLC. All rights reserved.

# just a dummy ignore we can change if we need to add somefin'
export ignores="FOO"

if [ -z "$1" ]; then
  export capture=""
else
  export capture="--nocapture"
fi

nosetests --ignore-files=$ignores --exe --verbose --with-coverage --cover-package=common $capture
