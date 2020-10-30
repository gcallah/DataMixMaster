#!/bin/bash

# Copyright © 2020 API MixMaster LLC. All rights reserved.

pytest --ignore=$ignores --verbose --cov=source $file
