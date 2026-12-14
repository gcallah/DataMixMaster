# Setting up a new PythonAnywhere server

1. Create an account
2. [Setup ssh](https://help.pythonanywhere.com/pages/ExternalVCS/)
    - You must not only run ssh-keygen, but also add it to the ssh-agent
     See the [github documentation](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent#generating-a-new-ssh-key)
3. Clone the repo with ssh
4. BackEndCore is installed from the public repo https://github.com/gcallah/BackEndCore
5. Create the WSGI file, probably by copying an existing PA account's file and modifying it.
6. [Setup a virtual env.](https://help.pythonanywhere.com/pages/Virtualenvs/)
7. Enter the virtual env.
8. `pip install -r requirements.txt`
9. Modify `deploy.sh` and `rebuild.sh` appropriately.
10. Install the PA command line tools: `pip install pythonanywhere`
11. Generate an API token in the Account tab of PA.
12. Set that token in your login script: `export API_TOKEN=zzzzzzzzzz`
