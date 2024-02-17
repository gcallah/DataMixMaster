# DataMixMaster

DataMixMaster is a tool that enables the easy combining of multiple data sources:
from APIs, your own data files, and your own database.

## Setting up the development environment

Clone this repo to your local machine.

Set the env var `KOUKOU_HOME` to the directory into which you cloned the repo.
(From inside that dir, you can run `export KOUKOU_HOME=$(pwd)`. But eventually,
you will want to set it in your login script.) Also, that base directory should
be added to your `PYTHONPATH`.

From that directory, run `make dev_env`.

At that point, `./local.sh` should bring up a server locally.

## More documentation:

- [Backend server documentation](api_server/server.md)
- At this time, our dashboards are not active, but: [Dashboards](dashboards/dashboard.md)
- [Branching](docs/branching.md)
- [SFA billing doc](business_docs/SFAHours.md)
