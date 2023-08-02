# Understanding Our API Documents

## Purpose

The API documents we store in our database tell us several things:

- How to fetch the data from the API.
- Where the data came from and how to cite it.
- How to transform the fields of the API for our purposes.
- What to do with the data when we transform its frequency.

Each of these functions should really be reflected in the API document in our DB,
but at present, they are all recorded at the same level in the API doc.

And really, we ought to have called these things "data aources," not "APIs,"
but we didn't know that then.


## The Meaning of Our Fields:

- `API_ID`: We could have just relied on our DB's own ID, but we started out in JSON, so we have this field as well.
- `active`: A boolean: we can continue to store an API, but de-activate it.
- `name`: The name we will display for users to choose this data set.
- `creator`: Which of our own classes created this API: helpful in validation.
- `cat_code`: What is the primary category under which this API falls?
- `cat_code2`: Do we want a second category? (optional)
- `dtype`: This field is always 'time series': really ought not to have been created.
- `stype`: This field ougt to have been called 'frequency': what is the frequency of the data points?
- `format`: Does this data arrive in JSON, CSV, etc.
- `url`: What URL to use to retrieve the data.
- `params`: What parameters to we need to add to the `url`?
- `descr`: A description of the data returned.
- `cite`: Give credit where credit is due!
- `units`: What are the units for this data, e.g., "Millions of dollars"
- `cols`: What to do with each column. The subfields are:
    - `drop`: Should we eliminate this column from our results (boolean).
    - `rename`: Rename the column to the value of this field.
    - `domain`: What sort of data this column contains, e.g., a total, an average, etc.
- `data`: This field will cache the data after the first fetch.
- `col_hdr_path`: This field tells us how to navigate to the column headers.
- `col_hdr_kind`: This field tells us whether the col headers are dictionary keys or a seperate list.
- `data_path`: This field tells us how to navigate to the data.
- `data_kind`: This field tells us whether the data will come in a list or dictionary.
- `APIsubset`: Which of our users should see this API.
- `indicator`: This is the World Bank's way to select a particular dataset.
- `series_id`: This is FRED's way to select a particular dataset. We really ought to have used 1 field for indicator and series_id..
- `start_date`: When does the data start?
- `end_date`: When does it end?
- `key_type`: How do we find the primary key for this data?
- `pk_nm`: If we find the key by name, what is that name?
- `source`: An additional field acknowledging where the data came from, e.g., 'The World Bank'


