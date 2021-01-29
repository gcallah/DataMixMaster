<html>
<head>
<!--include head.txt -->
<title>
Our Product
</title>
</head>

<body>
<!--include logo.txt -->
<!--include menu.txt -->

# How Our Product Works

Our product is Software As A Service (SAAS).

## Overview

API MixMaster will allow users to collect, store, manipulate, and combine data from any API the user has credentials to access.

API MixMaster's value will be provided through a SAAS model. Users will be able to interface through our website or our python client.

### Clients

Through the API MixMaster clients, users will be able to ...
1. ... define when & how API MixMaster will call APIs and turn API responses into DataSets.
1. ... define how two (or more) DataSets combine into a new DataSet.
1. ... use a suite of statisitcal and visualization tools to understand the data in a DataSet.

For defining API calls and specifing DataSet joins, users may use a set-up wizard that will gently guide them through the process. A technically savvy user may skip the set-up wizard and set up these things using a configuration language we provide them.

### API MixMaster

API MixMaster will ...
1. ... call and parse API responses into DataSets.
1. ... join DataSets into DataSets.
1. ... create DataSets from user input.
1. ... store previous joins for re-use.
1. ... provide packages to help manipulate and understand DataSets.
1. ... safely store users' API keys/login credentials.
1. ... monitor user stats relevant to price model.
1. ... provide scheduled runs and downloads of joins.

### External APIs

At least initially, calls to external APIs will be limited to ...

1. ... those with responses containing data of a single time frequency.
1. ... those returning non-streamed responses.

## API MixMaster Internals

### DataSets

At the heart of API MixMaster is the DataSet. DataSets may be created from any of the following:
1. A parsed API call response.
1. User-inputted data.
1. The result of two or more joins of DataSets.
1. The result of some operation performed on a single DataSet.

A DataSet may be outputted back to the client as
1. an interactive GUI display (manipulation of which may create a new DataSet)
1. CSV, JSON, Google or Excel spreadsheets, etc
1. as a DataSet (in the case the user is using our Python client)

### API Response Parsing

To read information from an API, API MixMaster must be instructed on how to parse the API's response into a DataSet. To this end, we will offer users a GUI wizard to set up such read-instructions. Also we will provide a language technically-savvy users can write the read-instructions in. These instructions will be stored in our database.

To give the user immediate value, we plan to host a library of pre-defined API read-instructions.

### API Query Language (AQL)

Putting the "Mix" in "MixMaster", we offer our patented language specifying how transformations and joins of DataSets are to take place. Users may write in this language directly. We also will provide a GUI set-up wizard. With the wizard, users will select how a DataSet is to be transformed, and to what other datasets could compare to it. Once the  wizard reaches the end of the set-up flow, it will translate the user's preferences into our patented language.

In particular, these this language will govern the following aspects of DataSet joins/transformations:
1. The DataSets to be joined.
1. How one DataSet needs to be modified to fit with another. (For example, if you want to combine a yearly time series  with daily time series, you could aggregate the daily time series data into years and sum the daily time series' values by year. Then the DataSets could be joined per year.)
1. Which columns should be included in the resulting DataSet.
1. Operations combining the entries of one DataSet with the entries of another.

</body>

</html>