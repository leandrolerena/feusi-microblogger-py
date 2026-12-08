# Microblogger

The migroblogger is a simple microblogging platform that allows users to post short messages and view a timeline of posts. 
It is built using Python and Streamlit, with an in-memory data store for simplicity. 

For students, it serves as a practical example of a web application which can be extended with more features like user authentication, message deletion, and more.

## Open in GitHub Codespaces

A codespace runs the project in your browser, so you don't have to install anything.

**For the course, open a codespace on your group's fork:** open the fork on GitHub and click the green "Code"
button → "Codespaces" → "Create codespace on main". Group members who did not fork the project first accept the
collaborator invitation, then do the same on the group's fork.

1. Choose "Trust" when VS Code asks whether you trust the authors of the files.
2. Wait until the setup in the terminal has finished (it installs Poetry and all dependencies).
   `poetry: command not found` means it isn't done yet.
3. Start the app with `poetry run app`.
4. Open the "Ports" tab and click the globe icon next to "Microblogger app" (port 8501).

Instead of step 3 you can open "Run and Debug" in the side bar, choose "Microblogger app" and click the green
arrow. The app then runs with the debugger, so it stops at breakpoints you set in the code. "Tests (pytest)"
runs the tests the same way.

Pylint, Pytest and Black work in the codespace's terminal with the same commands as below; there the short forms
`pytest`, `pylint ./app` and `black ./app` work too.

To try the project without forking (you cannot push there):
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/leandrolerena/feusi-microblogger-py)

### Working as a group

- Each person opens their own codespace on the shared fork; the free quota counts per person.
- Before you start, update `main` (`git switch main`, `git pull`) and create your own branch from it.
- Commit and push before you stop. A codespace stops after 30 minutes without activity and is deleted
  30 days after it stopped; work you have not pushed is lost.
- When you open a pull request, set "base repository" to your group's fork, not `leandrolerena/…`.
- Reopen your existing codespace at https://github.com/codespaces instead of creating a new one, and stop it
  after class.

## Work locally instead (optional)

Open a Terminal or PowerShell window and execute the following command.

```bash
git clone https://github.com/leandrolerena/feusi-microblogger-py.git
cd feusi-microblogger-py
code .
```

if you forked the project, then

```bash
git clone https://github.com/YOUR_USERNAME/feusi-microblogger-py.git
cd feusi-microblogger-py
code .
```


## Install and run the project

To install the project dependencies and run the application, follow these steps (make sure poetry is installed and in your PATH):

```bash
poetry install
poetry run app
```

## Run static code analysis (Pylint)

To run Pylint on the project, use the following command:

```bash
 poetry run pylint ./app
```

# Run automatic tests (Pytest)

To run the tests using Pytest, use the following command:

```bash
poetry run pytest
```

# Run the code formatter (Black)

To format the code using Black, use the following command:

```bash
poetry run black ./app
```