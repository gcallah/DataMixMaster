#!/bin/bash

nosetests --ignore-files=$ignores --exe --verbose --with-coverage --cover-package=source $capture
