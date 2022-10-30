# Server Documentation

At present, we run two servers, one called "staging" and the other "prod,"
at the PaaS, [PythonAnywhere](https://www.pythonanywhere.com).

Both are served from a single account at PythonAnywhere,
`athenakoukou`. (Password upon request and based on need.) There URLs are:

- prod: `api.koukoudata.com`
- staging: `athenakoukou.pythonanywhere.com`

On disk, the mapping (at present) is to the directories (under
`/home/athenakoukou`):

- prod: `APIMixMasterProd`
- staging: `DataMixMasterStaging`

(That `API` should be changed to `Data` at some point in the future.)

Each server has its own virtual environment. This enables us to experiment with
a new version of some package on staging before putting it into production.
The virtual envs live in `/home/athenakoukou/.virtualenvs` and are named:

- prod: `APIMixMasterProd`
- staging: `DataMixMasterStaging`

The root directory of the repo contains two files relevant to rebuilding a
server:

- `deploy.sh`
- `rebuild.sh`

The deploy script will SSH into the server and then call
the rebuild script, which pulls the new code and reboots the server.
You should only ever need to run the deploy script! And you should only need to
know the server password to run it.


