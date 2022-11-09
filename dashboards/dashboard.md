# Data Dashboards

Our software gives us the ability to create "data dashboards," which are custom
websites that fetch a predefined set of data for a particular customer. These
data sets can appear as both tables and graphs.

The graphs use the `Graph` component from our frontend. To do that, we:

1. Include the frontend repo as a submodule to our backend repo.
1. Incorporate components (e.g., `Graph`) as needed into the dashboard web
pages.
1. Push the web pages that include daily data fetches and the graphs to the
cutomer web site.

**NOTE**: Because the `APIFrontEnd` repo is used as a
[git submodule](https://git-scm.com/book/en/v2/Git-Tools-Submodules)
in the backend repo, updates to the front end are **not** automatically used in
the backend. (That is just the way git submodules work!)
If there is an update to the react code that you want to use in a dashboard,
you must go into the submodule and explicitly pull the new code.
Then you run `make [dashboardname]` to generate the dashboard. (E.g., 
`make sfa`.)
