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

Each server has its own virtual environment. This enables us to experiment with
a new version of some package on staging before putting it into production.
The virtual envs live in `/home/athenakoukou/.virtualenvs` and are named:

- prod: `APIMM_prod`
- staging: `APIMM_staging`

**NOTE**: These names should be regularized, to make it easier to do
infrastructure as code.



