# Microblogger

The migroblogger is a simple microblogging platform that allows users to post short messages and view a timeline of posts. 
It is built using Python and Streamlit, with an in-memory data store for simplicity. 

For students, it serves as a practical example of a web application which can be extended with more features like user authentication, message deletion, and more.

## Open in GitHub Codespaces

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/leandrolerena/feusi-microblogger-py)

A codespace runs the project in your browser, so you don't have to install anything. After you click the badge,
wait until the setup in the terminal has finished (it installs Poetry and all dependencies), then run

```bash
poetry run app
```

To open the app, click "Open in Browser" in the notification that appears, or go to the "Ports" tab and click
the globe icon next to "Microblogger app" (port 8501).
Pylint, Pytest and Black work in the codespace's terminal with the same commands as below.

If you forked the project, open your fork on GitHub and click the green "Code" button → "Codespaces" →
"Create codespace on main". It works the same way.

## Open the application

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