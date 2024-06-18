#!/bin/sh

TEMPL_DIR=templates
TEMPL_TEST_DIR="$TEMPL_DIR/tests"

echo "Enter the directory for the new trio: "
read new_dir

if [ ! -d "$new_dir" ]; then
    echo "$new_dir does not exist, so creating it."
    mkdir $new_dir
else
    echo "$new_dir exists"
fi

new_test_dir="$new_dir"/tests
if [ ! -d "$new_test_dir" ]; then
    echo "$new_test_dir does not exist, so creating it."
    mkdir $new_test_dir
else
    echo "$new_test_dir exists"
fi

echo "Enter the entity for the new trio: "
read entity

cp $TEMPL_DIR/templ_fields.py $new_dir/"$entity"_fields.py
cp $TEMPL_DIR/templ_form.py $new_dir/"$entity"_form.py
cp $TEMPL_DIR/templ_query.py $new_dir/"$entity"_query.py
cp $TEMPL_TEST_DIR/test_templ_fields.py $new_test_dir/test_"$entity"_fields.py
cp $TEMPL_TEST_DIR/test_templ_form.py $new_test_dir/test_"$entity"_form.py
cp $TEMPL_TEST_DIR/test_templ_query.py $new_test_dir/test_"$entity"_query.py

if [ ! -f "$new_dir"/makefile ]; then
    echo "makefile does not exist, so creating it."
    cat $TEMPL_DIR/makefile | sed "s/$TEMPL_DIR/$new_dir/g" > $new_dir/makefile
fi
