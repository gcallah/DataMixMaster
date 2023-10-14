# SFA worksheet

## May 28 - June 4:

### Gene

- Optimized Income / AMI script
- Added county endpoints
- Added menu endpoint
- New design for Create Report use of HMDA data.

### Kris

- Loaded Income / AMI data
- Began work on script to load 2022 LAR data (adding derived and other fields)
- Cleaning up various scripts
- Creating average aggregate for LTV data, and working on it's endpoint implementation

### Sam

- Added better pick list for HMDA aggregate state choice.
- Implemented new generic Collection and Table components (this should make adding new miscellaneous data easier)
- Added new "Area Median Income" lookup using new Collection / Table components
- Added pagination and sorting to the new Table (these features will eventually be added to HMDA Raw and Aggregate data)


### Aman

- Loaded additional county data
- Periodic status reports will be going out to Jessica
- Weekly check on client requirements/deliverables status
- Added FRED railroads data sources

## June 5 - June 12:

### Gene

- Additional data loaded for all counties
- Backend coding done for field-level links
- Engaged UI/UX consultant
- Re-organizing endpoints for maintainability

### Kris
- Writing mongodb aggregations for calculations (income over ami, various means)
- Writing automatic tests for hmda data and batch job running

### Sam
- Bugfixes

### Aman


## June 13 - June 20:

### Gene

- Imported MSAs to DB and built MSA browser.
- Enabled links from HMDA listings to county and MSA info.
- Created "More Info" feature; used in counties, MSAs coming.

### Kris
- Set up LTV Average APIs
- Continued income over ami calculations

### Sam
- Tables can low have tooltips generated from embedded links (this enables more detail on counties and MSAs)
- Style improvements

### Aman




## June 21 - June 28:

### Gene
- Put divisions in DB
- Put regions in DB
- Implemented browser for all US geographical data

### Kris
- All income over AMI uploaded
- Standardized mean and median aggregate creation
- Standardized aggregate API creation


### Sam
- SFA Frontend now sends codes to backend which allow the backend to determine whether to authorize requests for HMDA data.
- Bufixes
- Visual improvements

### Aman


## June 29 - July 5:

### Gene
- Added links between geographical entities.
- Secured HMDA data from non-SFA use.
- Began loading census tract data.
- Added field types to API returns for better display of numbers.
- Added graph hints for fields.
-

### Kris
- Added bucketed linear distrubion median
- Added ethnicity aggregates
- Created script for quickly adding future aggregate fields


### Sam
- Formatting improvements for tables
- Table headers use brand colors

### Aman




## June 6 - July 13:

### Gene

- Loaded 87,000 census tract records
- Built user interface to census tract data
- Cut over more info links to use Data Commons
- Eliminated dead links to Data Commons from census tracts.


### Kris
- Fully standardized rollup aggregates
- Added US division and region aggregates
- Began re-work on hmda aggr_query format

### Sam
- All tables can now link to other tables or to external sites
- All tables can be downloaded as a CSV
- All tables support the addition of new columns with mathematical expressions

### Aman


## June 14 - July 21:

### Gene



### Kris
- Added new fields/form/query format for HMDA data
- Began implementation of UN Regions/Subregions/countries geo data

### Sam


### Aman

## Work done Between July 21st and October 9th:

### Kris
- Full implementation of UN Regions/Subregions/countries
- Began moving over parts of old report to new fields/form/query format
- Changes to report and context providor to fully seperate HMDA and Standard
  Report
- Created Combined HMDA Aggregate/Individual states report page
- Set up EC2 instance for processing data
- Downloaded and processed 2022 HMDA data on Amazon EC2 instance
- Simplified how data and header pathing is handled for new datasources
- Working on moving all previous sources to this format

### Boaz
- Created and styled Knowledge Hub homepage and SFA site header/footer
- Created and styled Trends page
- Added state statistics to States page
- Updated custom graph legends and titles for line graphs and bar graphs across the site
- Wrote smoke tests for various components
- Updated Dialogs across site
- Fixed some crashes on the Create a Report page

### Sam
- Expanded functionality of tables
  - Can easily embed HTML content into table cells via markdown. This allows the backend to easily link between tables (e.g. drill down from HMDA aggregates to individual mortgages).
  - Can dynamically load tooltips, making it easy to show information about the content of a cell (e.g, FIPS code shows county info when hovered).
  - Users can download table content as CSVs.
  - Users can add columns to tables, containing formulas which operate on other columns (e.g. add table column C, the contents of which are A / B, where A and B are other columns).
- Improved Report data source selection page. This improvement in functionality allowed us to add thousands of data sets.
- Added tokens to network requests to ensure that only the SFA frontend can access the HMDA data.
- Improved graph functionality: graphs can be toggled between bar/line, users can choose which aggregates/regions to chart, and can fine-tune the date ranges.
- Implementation of state page on Knowledge Hub: addition of a map with which to select states, and graphs displaying info on that state.
- Various bug fixes.
- Various graphical improvements.
- Various user experience improvements.
- Huge improvement in speed of deployment: deploying a new version of the site went from taking an hour on my laptop to 4 minutes. This came alongside elimination of a bug (previous workarounds to this bug had caused deployment time to increase rapidly, leading to the hour-long time).

### Gene
- Loaded state debt data into DB
- Loaded state delinquency data into DB
- Loaded state balance data into DB
- Wrote report endpoints for each of the above
- Eliminate year sorting on HMDA ind. mortgages (superfluous)
- Multi-select on countries and states enabled in 'Create a Report'
- Added help tooltips for 'Create a Report' fields.
- Cleaned up API records.
- Added the ability for SFA to save multiple reports.
- Added PESTEL categorization of categories.
- Added citation to data source footnotes. (Req. 1)
- Implemented improved data caching.
- General code refactoring.

## Oct. 10 - Oct. 16
### Gene
- Implemented request tracking system (Req. 0)
- Show state agency balances in millions (Req. 2)
- Fixed spelling error in state data page (Bug fix)

