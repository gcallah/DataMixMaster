# Handoff plan

## Code

The code used by SFA is broken up into 4 seperate repositories currently hosted on Github:
- Backendcore
- APIMixMaster
- journal
- APIFrontend
	
These need to either be branched and the repositories handed off to a Github account owned by SFA,
or the codebases themselves can be downloaded and handed off directly to SFA.
Estimated time: 1 hour.

## Infrastructure

The current infrastructure used by SFA includes:
- 1 PythonAnywhere server for the backend
- 1 Heroku server for the frontend
- 1 MongoDB Database server
- 1 Sendgrid account
		
The PythonAnywhere and Heroku servers could be directly handed off to SFA and they could take over
the monthly payments. Estimated time: 1 hour.

The MongoDB database could either be copied to a new MongoDB database instance, and passed on to SFA.
Alternatively the database could be downloaded and sent directly to SFA (aprox 260GB).
Depending on the method, estimated time could be 2-3 hours. Downloading and
sending the database would be somewhat complicated.

A new Sendgrid account would need to be made and setup. Estimated time: 1 hour.

In addition to these new accounts, their respective keys would need to be changed in setup/script files,
and some changes to the Github actions YAML file, and PythonAnywhere WSGI files would need to be made.
Estimated time: 3-4 hours.

Total estimated time 9-10 hours.

Potentially 2-3 additional hours to test full integration.

## Training and Support

Finally, we could provide optional training or any further support requested by SFA to maintain these
servers at an hourly rate.
