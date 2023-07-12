# Adding Geographical Data Sets

## Modules in `geo_data`

- `[geo_unit]_fields.py`: Describes the characteristics of the fields for this type of data.
- `[geo_unit]_form.py`: Describes the query form for this data.
- `[geo_unit]_query.py`: Interacts with the database and provides data caching.

Each of those modules should, of course, have a corresponding test module.

## Code in `api_server/apis/geodata.py`

Each of the above modules in `geo_data` should have an endpoint, named:

- `GeoData/[geo_unit]/fields`
- `GeoData/[geo_unit]/form`
- `GeoData/[geo_unit]/map` (Not a very good name: we should change it one day!)

We may also want a `retrieve` endpoint for getting a single item.

**Note**: These endpoints will be tested in `api_server/tests/test_endpoints.py`, because
it is at that level that their full path is available.

## Code in `api_server/endpoints.py`

The endpoints will be imported automatically, but we need to describe their full path
with their namespace for tests, and possibly to send to the frontend if it will use
the endpoint.

**Example**: `CENSUS_TRACT_FIELDS_W_NS = f'/{GEO_DATA}/{CENSUS_TRACTS}/{FIELDS}'`

To make it available by name to the frontend:

```
ENDPOINTS_MAP = {
    'CensusTractFields': CENSUS_TRACT_FIELDS_W_NS,
    .
    .
    .
```

Also write the tests for the endpoints you are adding in the endpoints test module!

## Code in `api_server/apis/menus.py`

Here we need a menu entry like this:

```
CENSUS_TRACT_BASE = f'/{GEO_DATA}/{CENSUS_TRACTS}'

GEO_ITEMS = [
    {
        URL: CENSUS_TRACT_BASE,
        KEY: CENSUS_TRACTS,
        RETURN: MAP,
    },

