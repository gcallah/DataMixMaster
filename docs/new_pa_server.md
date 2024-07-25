# Setting up a new PythonAnywhere server

1. Create an account
2. [Setup ssh](https://help.pythonanywhere.com/pages/ExternalVCS/)
3. Clone the repo with ssh
4. You need another ssh key for backendcore.
5. Create the WSGI file, probably by copying an existing PA account's file and modifying it.
6. [Setup a virtual env.](https://help.pythonanywhere.com/pages/Virtualenvs/)
7. Enter the virtual env.
8. `pip install -r requirements.txt`
9. Modify `deploy.sh` and `rebuild.sh` appropriately.
10. Install the PA command line tools: `pip install pythonanywhere`
11. Generate an API token in the Account tab of PA.
12. Set that token in your login script: `export API_TOKEN=zzzzzzzzzz`
