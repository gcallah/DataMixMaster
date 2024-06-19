#!/bin/sh

TEMPL_DIR=templates
TEMPL_TEST_DIR="$TEMPL_DIR/tests"
TEMPL_ENT=sample

echo "Enter the directory for the new trio: "
read top_dir

if [ ! -d "$top_dir" ]; then
    echo "$top_dir does not exist, so creating it."
    mkdir $top_dir
else
    echo "$top_dir exists"
fi

echo "Enter the sub-directory for the new trio: "
read sub_dir

new_dir=$top_dir
if [ ! -z $sub_dir ]
then
    new_dir="$new_dir"/"$sub_dir"
    if [ ! -d "$new_dir" ]; then
        echo "$new_dir does not exist, so creating it."
        mkdir $new_dir
    else
        echo "$new_dir exists"
    fi
fi
echo $new_dir

new_test_dir="$new_dir"/tests
if [ ! -d "$new_test_dir" ]; then
    echo "$new_test_dir does not exist, so creating it."
    mkdir $new_test_dir
else
    echo "$new_test_dir exists"
fi

echo "Enter the entity for the new trio: "
read entity
if [ -z "$entity" ]
then
      ent_str=''
else
      ent_str="$entity"
fi

imp_dir="$top_dir.$sub_dir"

cp $TEMPL_DIR/fields.py $new_dir/fields.py
cp $TEMPL_DIR/form.py $new_dir/form.py
cat $TEMPL_DIR/query.py | sed "s/$TEMPL_ENT/$ent_str/g" > $new_dir/query.py
cat $TEMPL_TEST_DIR/test_fields.py | sed "s/$TEMPL_DIR/$imp_dir/g" > $new_test_dir/test_fields.py
cat $TEMPL_TEST_DIR/test_form.py | sed "s/$TEMPL_DIR/$imp_dir/g" > $new_test_dir/test_form.py
cat $TEMPL_TEST_DIR/test_query.py | sed "s/$TEMPL_DIR/$imp_dir/g" > $new_test_dir/test_query.py

if [ ! -f "$new_dir"/makefile ]; then
    echo "makefile does not exist, so creating it."
    cat $TEMPL_DIR/makefile | sed "s/$TEMPL_DIR/$imp_dir/g" > $new_dir/makefile
fi

# add new files to the repo
git add $new_dir/fields.py
git add $new_dir/form.py
git add $new_dir/query.py
git add $new_test_dir/test_fields.py
git add $new_test_dir/test_form.py
git add $new_test_dir/test_query.py
git add $new_dir/makefile


