# HOW TO RENAME COLUMNS - NO ASSUMPTIONS GUIDE

To rename our data source columns, we'll be editing the file in data/APIs.json. That file contains a description
of each data source.

You'll notice the file has the following format:

```
{
  "0": {
    ...
    ...
    ...
  },
  "1": {
    ...
    ...
    ...
  },
  ...
  ...
  ...
  "129": {
    ...
    ...
    ...
  }
}
```

This format is called JSON ("jay-sawn"). It is a common, plain-text way for programmers to organize data.


## ABOUT JSON

Here is an example JSON object. It describes several attributes of a person.

```
{
  "first name": "John",
  "last name": "Smith",
  "is alive": true,
  "age": 27,
  "address": {
    "street address": "21 2nd Street",
    "city": "New York",
    "state": "NY",
    "postal code": "10021-3100"
  },
  "phone numbers": [
    {
      "type": "home",
      "number": "212 555-1234"
    },
    {
      "type": "office",
      "number": "646 555-4567"
    }
  ],
  "children": [],
  "spouse": null
}
```

First, our example is surrounded by curley brockets, `{` and `}`, these define the start
and end of our JSON object.

An object is made of attributes. Here the attributes are "first name", "last name", "is alive", "age", ..., "spouse".

Each attribute is assigned a value. And the value comes after a colon `:`. For example, "first name" is given "John".

The value may be a sequence of characters, which we surround by quotes: "last name" is "Smith".

The value maybe be true/false, in which case we simply write "true" or "false" without the quotes.

The value may be an integer, in which case we don't use quotes, just write the number: "age" is 27.

The value may be another JSON object: "address"'s value is another object with attributes "street address", "city", etc.

The value may be a list of things. A list of things is surrounded by square brackets, `[` and `]`: "phone numbers" has several
phone numbers in it, and each phone number is an object.

And finally, the value may be nothing. In this case we say null.


## Structure of a Data Source:

Our database is one large JSON object. It's attributes are API ids, `"0"`, `"1"` here:

```
{
  "0": {
    ...
    ...
    ...
  },
  "1": {
    ...
    ...
    ...
  },
  ...
}
```

Each API id has a description of an API, which is an object itself. Most of the attributes here don't concern us.
They might be structured in one of two ways:

### All the column info is in the "cols" attribute (preferred)
```
"0" {
  "name": "FRED Total US Car Sales",
  ...
  "cat": "HEALT",
  ...
  "cols": {
    "value": {
      "rename": "Total US Car Sales (in Thousands)"
    },
    "realtime_start": {
      "drop": true
    },
    "realtime_end": {
      "drop": true
    }
  }
}
```

The `"name"` attribute is what the user sees in our "data source" menu, and `"cat"` is the data source's category.

The column info is put in the `"cols"` object. Each attribute name here is the column name as it is given to us by the
data provider. Here the CDC gives us three columns, "value", "realtime_start", and "realtime_end". And we describe
each of these columns with a JSON object.

So for "value", we `"rename"` it to `"Total US Car Sales (in Thousands)"`. We remove the "realtime_start" and "realtime_end"
columns from the data, by adding `"drop": true` to each of their descriptions.


### The column info is in several places (depricated)
```
"0" {
  "name": "FRED Total US Car Sales",
  ...
  "rename_cols" {
    "value": "Total US Car Sales (in Thousands)"
  },
  "drop_cols": [
    "realtime_start",
    "realtime_end"
  ]
}
```

Here the column renaming and column dropping instructions are found in two different places: "rename_cols" and "drop_cols."
We plan to not use this format in the future. So we dont' want to add any more like these. But if you find an API with this
structure, go ahead keep it formatted as it is.

