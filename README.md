# DataMixMaster

DataMixMaster is a tool that enables the easy combining of multiple data sources:
from APIs, your own data files, and your own database.

## Setting up the development environment

Clone this repo to your local machine.

Set the various env vars mentioned, then run the make targets `new_core` and
`submodule_setup`.

Set the env var `KOUKOU_HOME` to the directory into which you cloned the repo.
(From inside that dir, you can run `export KOUKOU_HOME=$(pwd)`. But eventually,
you will want to set it in your login script.) Also, that base directory should
be added to your `PYTHONPATH`, as well as the journal submodule's directory.

From that directory, run `make dev_env`.

Finally, make sure mongoDB is installed and the mongo daemon is running.

At that point, `./local.sh` should bring up a server locally (but connected to a cloud
instance of MongoDB).

If you are running MongoDB locally, `./all_local.sh` will connect to that local instance.

## Website

The project website, https://gcallah.github.io/DataMixMaster/, explains how
DataMixMaster combines data sets. It is built into `site/` by
`bin/build_site.py`, which holds the page text; the stylesheet, logo and share
image are in `site-src/`. The AQL example on the site is read from
`queries/covid_jobless_claims.yaml`. After a change, run `make site` and commit
`site/`: pushing it to `master` publishes it through
`.github/workflows/pages.yml`.

## More documentation:

- [Backend server documentation](api_server/server.md)
- [Branching](docs/branching.md)
- [SFA billing doc](business_docs/SFAHours.md)
