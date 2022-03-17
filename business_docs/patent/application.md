# Patent Application for KouKou Data Aggregator


## Introduction
This invention ("KouKou Data Aggregator") solves a data aggregation problem. Computers fetch data sets from a number of sources: HTTP APIs, HTML web pages, databases, files, etc. And these sources present their data sets in a variety of formats: JSON, HTML, XML, various spreadsheet formats, bytestreams, etc. Problems arise when trying to join data from one or more sources. How do we describe data sources so that data from one source and format is comparable to those of another? How do we describe and perform the act of joining one data set to another?  What this invention offers is unified process to solve these two problems.

- TODO: broad overview from user's perspective

- TODO: note how this invention is an helpful improvement over existing technology and processes (e.g. specific problems this invention addresses, how this will save data analysts time and money)


## System Architecture

This invention can be conceptualized as the joining of two concepts:
1. A language describing how to join data sets from various data sources.
1. A language describing data sources and the data source's data sets.

The first we call API Query Language (AQL). The second we call Data Source Description Language (DSDL). AQL is a programming language that operates on data sets defined by DSDL.


![KouKou Data Aggregator Architecture](images/aql_flow.png)


## AQL

### Overview

AQL is a programming language for fetching data sets from data sources (as described by DSDL) and transforming and joining one or more data sets into single data set.

AQL describes the following steps (to be executed in order):
1. [Before Queries] Declare constants that will be used throughout the program.
1. [Queries] Detail which data sets to fetch and how the data sets are to be transformed before we move to the step of combining the data sets.
1. [Join Queries] Detail how data sets are to be put together into one data set.
1. [Post Join] Describe final modifications to the result data set before returning it from the program.


In examples below, AQL is expressed with YAML syntax. For example,


### Before Queries

TODO - describe "Before Queries" section


### Queries

TODO - describe "Queries" section


### Join Queries

TODO - describe "Join Queries" section


### Post Join

TODO - describe "Join Queries" section


## Data Source Description Language

### Overview

Data Source Description Language (DSDL) is a language describing how to extract data from a data source - be it an API, HTML web page, database, files, etc.

In the examples below, DSDL is expressed with JSON syntax.


### Data Fetching Fields

TODO - describe the fields for making an API call, scraping a web page, downloading a csv, etc.


### Fields for Processing the Data into a Common Format

TODO - describe the fields for processing a response and placing it in a common format.
