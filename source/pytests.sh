#!/bin/bash

pytest --ignore=$ignores --verbose --cov=source $file
