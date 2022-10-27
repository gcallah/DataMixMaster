# Patent Application for KouKou Data Aggregator


## Introduction

This invention ("KouKou Data Aggregator") solves a data aggregation problem.
Computers fetch data sets from a number of sources: HTTP APIs, HTML web pages,
databases, files, etc. And these sources present their data sets in a variety
of formats: JSON, HTML, XML, various spreadsheet formats, bytestreams, etc.
Problems arise when trying to join data from one or more sources. How do we
describe data sources so that data from one source and format is comparable to
those of another? How do we describe and perform the act of joining one data
set to another?  This invention is a pair of languages that work together to
solve these incompatibility problems.

This invention helps anyone who wishes to gather and analyze incongruous
datasets from one or more sources. It does this in several unique ways:

1. First, data analysts commonly have to ask software developers to build custom
program connectors to new data sets. This is costly. It is costly not only
because a developer has to be paid to do the work, but also because it takes
time to custom develop connections to data sources - time that could be used
for productive analysis is spent waiting for the data to analyze. With this
invention, that time commitment is almost negligible since there is no need
for developers to intervene in the data aggregation process.
1. Second, once a data source is described and that description is stored in a
database, the analyst may call forth its data at any time using our invention.
This means that a
library of data sources may be accumulated. And the data from each data source
may be compared with any number of the others at any time. In other words, the
system becomes exponentially more valuable with the addition of each new data
source.


## System Architecture

This invention can be conceptualized as the joining of two different software
languages:
1. A language describing how to join data sets from various data sources.
1. A language describing data sources and the data source's data sets.

The first we call API Query Language (AQL). The second we call Data Source
Description Language (DSDL). AQL is a programming language based on YAML syntax
that operates on data sets defined by DSDL.

![KouKou Data Aggregator Architecture pt.1](images/aql_flow_top_half.png)

![KouKou Data Aggregator Architecture pt.2](images/aql_flow_bottom_half.png)


## Data Source Description Language

### Overview

Data Source Description Language (DSDL) is a language describing how to extract
data from a data source - be it an API, HTML web page, database, files, etc.
The language details (1) where and how to fetch a data set from a data source.
It also details (2) how to read the data source's data.

We will go over these two aspects of DSDL in the next two sections.


### Data Fetching Fields

Every data source has a protocol for accessing data. The fields detailed here describe how to access and fetch a data source's data.

- URL (required) - For data sets accessed from a network, a URL is a common
means of identifying data sources - HTTP APIs, databases, FTP servers, etc.
- METHOD (for HTTP/HTTPS requests) - Sets the HTTP request method (e.g. GET, POST, PUT, etc.)
- HEADERS (for HTTP/HTTPS requests) - Sets HTTP request headers.
- PAYLOAD (for HTTP/HTTPS requests) - For requests that require a payload body, this section details what should belong in the payload.


### Fields for Processing the Data into a Common Format

Once a data set is recieved from a data source, it is then necessary to
describe the data set so that it is comparable to other data. The goal of this
description is to understand the data set as a kind of table. To understand the
data set in this manner, the description must inform the program how to find
the columns, rows, column names, and (usually) an index (primary key).


#### Parsing information.

Given a response from a data source, DSDL then offers a description on how to
understand that response as a table.Thus it is important for DSDL to lable what
format the response is structured in - be it JSON, HTML, CSV, etc.

If the response is in JSON, then DSDL will describe how the JSON structure's
objects, lists, keys, and values are to be understood as columns, rows, and
column names.

If the response is in CSV, then DSDL will describe such things as what line in
the CSV file to begin reading, which field separator to use (comma, tab, etc.).

Similarly, if the response is in HTML, XML, or some other format, DSDL describes how to read that format as a table.


#### Column information.

Once the data set is understood as a table, DSDL describes how to understand
the data set's columns. It describes, which columns to keep, which to drop, how
to rename the columns, and metadata about the columns. This information will be
used by AQL to produce the result data set.


#### Primary Key descriptoin.

DSDL also may describe which (if any) columns serve as the data set's index
(primary key). It may be explicit and describe which column(s) should serve as
the primary key. Or it may tell the program employing DSDL to produce a report
that it should employ artificial intelligence to determine
which column would be a good fit. Criteria for a "good fit" would
likely depend on the kind of data set - whether a time series, geographic data,
etc.


#### Other Fields

Other fields may be included in DSDL to describe a data set. A data set may be
given a name and a description. It may be given a data type - such as "time
series" or "geographic data." And it may be given a subtype, which elaborates
on the data type. Examples of subtypes for "time series" data include "monthly
data", "yearly data", "quarterly data" and so on.

Other metadata may be included in DSDL for display for the user. Such
information might include attribution and citation text, links to the data,
descriptions of columns, and more.


### The Result

The result will be a data structure that we can interact with like a table. As
a table, it has rows and columns. Columns have names. There is usually a
primary key. This primary key usually serves an imporant function: it is the
default column for data sets to join on. For instance, for two time series data
sets, it is usual to join them on their dates. (See later in this document for
more information on what "joining" means.)

## AQL

### Overview

AQL is a programming language for fetching data sets from data sources (as
described by DSDL) and transforming and joining one or more data sets into
single data set.

AQL describes the following steps (to be executed in order):
1. [Before Queries] Declares constants that will be used throughout the AQL program.
1. [Queries] Details which data sets to fetch and how the data sets are to be transformed before combining the data sets.
1. [Join Queries] Details how data sets are to be put together into one report.
1. [Post Join] Describes final modifications to the report.

While describing how an AQL program works in detail, we will use the following example AQL query - written in YAML syntax.

Here is an example YAML query which exercises many of the capabilities of AQL:
```yaml
before-queries:
  freq: 7D
  origin: '2020-02-01'

queries:
  - id: 37
    cols:
      - name: "New Cases"
        type: Int64
        resample:
          func: sum
          closed: right
          label: right
        rename: New Covid Cases
      - name: "New Deaths"
        type: Int64
        resample:
          func: sum
          closed: right
          label: right
        rename: New Covid Deaths
  - id: 38
    cols:
      - name: "Initial Claims in Texas"
        type: Int64
        rename: "Initial Jobless Claims"
  - id: 39
    rows:
      - "statefips == ${FIPS:48}"
    cols:
      - name: bg_posts
        type: float64
        format: ".1%"
        rename: "Percent Change in Job Postings Compared to Jan 2020"
    index:
      shift: '1D'

post-join:
  title: '${full_state:TX} Covid Cases, Deaths, and Initial Unemployment Claims'
  start: '2020-02-01'
  filter: strip_nan
```


### Before Queries

The "Before Queries" section contains the declaration of two constants which
define the desired characteristics of the result data set: its frequency and
origin. These constants are referted to later in the program.

#### Frequency

The frequency describes the desired granularity of the result data sat. If the
data set is a time series, the frequency may have the value for monthly or
yearly periodicity. The program will use this value in later instructions. If
the data set is geographic, the frequency might be "country-level" or "by
acre".


#### Origin

Let's say we want to transform a monthly time series to a weekly time series.
What day of the week do we want the dates to fall on? Mondays? Thursdays? That
is what the origin field is about. It's value could be "Thursday" or an example
Thursday (e.g. "2022-03-17").


### Queries

The "Queries" section presents a list of queries. Each query specifies
1. which data source to fetch data from
1. how to modify the data set's index
1. how to modify the data set's rows
1. how to modify the data set's columns

See the flow chart below:

![Queries Section](images/queries_section.png)

We'll deal with each of these steps in turn.


#### Identify Data Source

A unique identifier must be present in the AQL query to identify
each data source.
The AQL program takes these identifiers, looks up the data
sources in the DSDL DB, fetches the data according to the DSDL DB's
instructions, then transforms the data into a common format.


#### Index Specification

The AQL program may detail changes to the data's index (primary key).

For example, it may tell the AQL program to shift the index values. For
example, let's say we have the following time series whose dates fall on
Tuesdays.


| Date (Index Column) | Data Column |
| ------------------- | ----------- |
| 2022-03-09 | 1 |
| 2022-03-16 | 2 |
| 2022-03-23 | 3 |


The AQL program will move the index values forward 2 days so they fall on Fridays.


| Date (Index Column) | Data Column |
| ------------------- | ----------- |
| 2022-03-11 | 1 |
| 2022-03-18 | 2 |
| 2022-03-25 | 3 |


That is what an index shift in an AQL program does.


#### Row Specifictions

Describes which rows to keep and which to discard.
For example, rows with missing data might be discarded.


#### Columns Specification

A list of instructions, where each instruction selects a data set column and details
how to transform that column into a result column matching the required frequency.

Transformation of a column might include any of the following:
- Assign the column entries a type (floating-point number, integer, string, etc.)
- Specify a rule to change the column to the frequency given in the "before-queries" section. For instance let's suppose we have a column contains daily data. Further, let's suppose we desire to bring the column to have monthly frequency. A rule we could choose is to give each month the average value for the days of that month.
- Give formatting instructions: specify decimal precision, add a dollar sign to the beginning of each value in the column, etc.
- Rename the column header.

After the transformations are complete, the list of columns selected and transformed
are put into a new data set and outputted for use later in the AQL program.

See the diagram below.

![Columns Specification](images/columns_specification.png)


### Join Queries


Each query returns a single data set. In this section, we join the the queries' result data sets. We have two ways of doing so: Row Joins and Column Joins.

Row joins are executed first. Column Joins are executed after the row joins.


#### Row Joins

When joining rows, we stack one Data Set's rows on top of another's. AQL describes which datasets should have rows joined with others.

| Date (Index Column) | Column A |
| ------------------- | ----------- |
| 2022-01-01 | 1 |
| 2022-01-02 | 2 |
| 2022-01-03 | 3 |

| Date (Index Column) | Column A |
| ------------------- | ----------- |
| 2022-01-04 | 4 |
| 2022-01-05 | 5 |
| 2022-01-06 | 6 |

Row-joining these two datasets will result in the following dataset:

| Date (Index Column) | Column A |
| ------------------- | ----------- |
| 2022-01-01 | 1 |
| 2022-01-02 | 2 |
| 2022-01-03 | 3 |
| 2022-01-04 | 4 |
| 2022-01-05 | 5 |
| 2022-01-06 | 6 |


#### Column Joins

When joining columns, we take the columns from multiple datasets and put them into a single result Data Set. The rows of these columns align by matching them up on the value of the primary key column. So if we have these two data sets:

| Date (Index Column) | Column A |
| ------------------- | ----------- |
| 2022-01-01 | 1 |
| 2022-01-02 | 2 |
| 2022-01-03 | 3 |


| Date (Index Column) | Column B |
| ------------------- | ----------- |
| 2022-01-02 | a |
| 2022-01-03 | b |
| 2022-01-04 | c |

The result of joining these two will be

| Date (Index Column) | Column A | Column B |
| ------------------- | ----------- | --------- |
| 2022-01-01 | 1 | null |
| 2022-01-02 | 2 | a |
| 2022-01-03 | 3 | b |
| 2022-01-04 | null | c |

where "null" means "no value".


### Post Join

After the "Join Queries" step is finished, we have a single data set. This section provides operations to modify the result data set: some of the things we can do are: retitling the data set, filtering the data set's rows, reorient the data set, and sort the data set.

## Summary

In short, by combining a novel language for describing data sources with a
novel language for specifying how to combine them, we have created a uniquely
powerful machine for data analysts to easily incorporate diverse data sources 
into their research.
