# Handoff plan

## Code

The code used by SFA is broken up into 4 separate repositories currently hosted on Github:
- Backendcore
- APIMixMaster
- journal
- APIFrontend
	
We will create new versions of these repositories and hand them off to a Github
account owned by SFA.

**Estimated time: 1 hour.**

## Infrastructure

The current infrastructure used by SFA includes:
- 1 PythonAnywhere server for the backend
- 1 Heroku server for the frontend
- 1 MongoDB Database server
- 1 Sendgrid account
		
The PythonAnywhere and Heroku servers could be directly handed off to SFA and they could take over
the monthly payments.

**Estimated time: 1 hour.**

The MongoDB database will be copied to a new MongoDB database instance, and passed on to SFA.
The entire current database, including all datasources and the 200 million HMDA
mortgage records will be turned over.

**Estimated time: 2 hours.**

A new Sendgrid account for emailing password resets will need to be made and setup.

**Estimated time: 1 hour.**

In addition to these new accounts, their respective keys would need to be changed in setup/script files,
and some changes to the Github actions YAML file, and PythonAnywhere WSGI files would need to be made.

**Estimated time: 3 hours.**

**Two additional hours to test full integration.**

**Total estimated time 10 hours.**

## Training and Support

Finally, we could provide optional training or any further support requested by SFA to maintain these
servers at our usual hourly rate.
