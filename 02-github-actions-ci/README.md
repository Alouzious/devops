# Task 2: GitHub Actions Workflow (ci.yml) That Runs Tests on Every Push

## **The Question**

The Software Engineering Unit wants every push to automatically run the project's test suite. Write a GitHub Actions workflow file (.github/workflows/ci.yml) that triggers on a push to the repository, checks out the code, sets up the correct language runtime, installs dependencies, and runs the test command.

## **Folder Structure**

calculator.py is the small Python project with two functions, add and subtract. test_calculator.py holds the tests that check those functions. requirements.txt lists the packages the project needs, which is only pytest. The workflow file is .github/workflows/ci.yml.

## **Part 1: The ci.yml Explained**

    name: CI

    on:
      push:

    jobs:
      test:
        runs-on: ubuntu-latest
        steps:
          - name: Check out code
            uses: actions/checkout@v4

          - name: Set up Python
            uses: actions/setup-python@v5
            with:
              python-version: "3.12"

          - name: Install dependencies
            working-directory: 02-github-actions-ci
            run: |
              python -m pip install --upgrade pip
              pip install -r requirements.txt

          - name: Run tests
            working-directory: 02-github-actions-ci
            run: pytest

The line name: CI is the name shown in the Actions tab on GitHub. The block on: push is the trigger the question asks for. It starts the workflow every time someone pushes code to the repository. The block jobs: test defines one job called test. The line runs-on: ubuntu-latest tells GitHub to run the job on a fresh Ubuntu virtual machine.

The first step uses actions/checkout@v4, which downloads the repository code onto the virtual machine. This is the "checks out the code" requirement. The second step uses actions/setup-python@v5 with python-version 3.12. This installs the correct language runtime. The third step upgrades pip and installs the packages from requirements.txt, which is the "installs dependencies" requirement. The last step runs pytest, which is the "runs the test command" requirement. The working-directory lines make the steps run inside 02-github-actions-ci, because the project sits in a subfolder of the repository.

## **Part 2: Commands, Their Use and the Meaning of the Output**

**Command 1: Create a virtual environment**

    python3 -m venv venv

Use: Creates an isolated Python environment in a folder called venv, so the project packages do not mix with the packages of the whole system.

Output meaning: There is no output when it works. A new folder called venv appears, which can be seen with ls.

**Command 2: Activate the virtual environment**

    source venv/bin/activate

Use: Switches the terminal to use the Python and pip inside venv.

Output meaning: The prompt now starts with (venv), which shows the environment is active.

**Command 3: Install the dependencies**

    pip install -r requirements.txt

Use: Reads requirements.txt and installs every package listed in it. The option -r means read from this file.

Output meaning: Lines such as "Collecting pytest" appear, and at the end "Successfully installed pytest" with its helper packages. This means the packages are ready.

**Command 4: Run the tests**

    pytest

Use: Finds every file named test_*.py, runs every function that starts with test_, and reports the result.

Output meaning: The line "collected 2 items" means pytest found two tests. The line "test_calculator.py .." shows one dot for each passed test. The last line "2 passed" is the final result and means all tests are fine.

**Command 5: Check what Git will push**

    cd ~/All
    git status

Use: Shows which files are new or changed.

Output meaning: New files appear as ready to add. The folders venv and __pycache__ do not appear, because the .gitignore file hides them.

**Command 6: Commit and push**

    git add .
    git commit -m "Add CI workflow"
    git push

Use: git add . stages every change. git commit saves them with a message. git push sends them to GitHub, and the push is the event that triggers the workflow.

Output meaning: The commit output shows the number of files changed. The push output ends with "main -> main", which means GitHub received the code.

**Command 7: Read the result on GitHub**

Open https://github.com/Alouzious/devops and click the Actions tab. Each push has one line. A green check means every step passed. Click the run and then the job called test to open each step. The steps Check out code, Set up Python, Install dependencies and Run tests each show a green tick.

## **Part 3: Answer to the Question**

The workflow file ci.yml answers all five requirements of the question. It triggers on a push because of on: push. It checks out the code with actions/checkout. It sets up the correct language runtime with actions/setup-python using Python 3.12. It installs the dependencies with pip install -r requirements.txt. It runs the test command with pytest. The result is that every time anyone pushes to the repository, GitHub starts a clean machine, builds the project from scratch and runs the full test suite. This is called Continuous Integration. It catches broken code early and gives the team one shared proof that the tests pass.

## **Clean Up**

    deactivate
