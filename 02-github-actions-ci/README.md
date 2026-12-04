# Task 2: GitHub Actions Workflow (ci.yml) That Runs Tests on Every Push

## **The Question**

The Software Engineering Unit wants every push to automatically run the project's test suite. Write a GitHub Actions workflow file (.github/workflows/ci.yml) that triggers on a push to the repository, checks out the code, sets up the correct language runtime, installs dependencies, and runs the test command.

## **Folder Structure**

calculator.py is the small Python project with two functions, add and subtract. test_calculator.py holds the tests that check those functions. requirements.txt lists the packages the project needs, which is only pytest. The workflow file is .github/workflows/ci.yml. In the main repository it sits at ~/All/.github/workflows/ci.yml, because GitHub only reads workflows from the root of a repository. That copy uses working-directory so the steps run inside this folder.

## **Part 1: The ci.yml Explained Line by Line**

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

The line name: CI is the name shown in the Actions tab on GitHub. The block on: push is the trigger the question asks for. It tells GitHub to start the workflow every time someone pushes code to the repository. The block jobs: test defines one job called test. The line runs-on: ubuntu-latest tells GitHub to run the job on a fresh Ubuntu virtual machine. Every job starts on a clean machine, so nothing from your computer is there until the steps bring it in.

The first step uses actions/checkout@v4, which downloads your repository code onto the virtual machine. This is the "checks out the code" requirement. Without it the machine would be empty. The second step uses actions/setup-python@v5 with python-version 3.12. This installs the correct language runtime, which is the "sets up the correct runtime" requirement. The third step upgrades pip and installs the packages from requirements.txt, which is the "installs dependencies" requirement. The last step runs pytest, which is the "runs the test command" requirement. The working-directory lines make the steps run inside 02-github-actions-ci, because the project is in a subfolder of the repository.

## **Part 2: Commands, Their Use and the Meaning of the Output**

**Command 1: Create a virtual environment**

    python3 -m venv venv

Use: Creates an isolated Python environment in a folder called venv, so the project packages do not mix with the packages of your whole system.

Output meaning: There is no output when it works. A new folder called venv appears, which you can see with ls. If you get an error about ensurepip, run sudo apt install python3-venv -y and try again.

**Command 2: Activate the virtual environment**

    source venv/bin/activate

Use: Switches your terminal to use the Python and pip inside venv.

Output meaning: The prompt now starts with (venv). This shows the environment is active. Leave it with the command deactivate.

**Command 3: Install the dependencies**

    pip install -r requirements.txt

Use: Reads requirements.txt and installs every package listed in it. The -r option means "read from this file".

Output meaning: You see lines such as "Collecting pytest" and at the end "Successfully installed pytest-9.2.0 pluggy-1.7.0" and a few others. This means the packages are ready. The versions on your machine may differ and that is fine.

**Command 4: Run the tests**

    pytest

Use: Finds every file named test_*.py, runs every function that starts with test_, and reports the result.

Output meaning: The header shows the platform and the Python and pytest versions. The line "collected 2 items" means pytest found two tests. The line "test_calculator.py .." shows one dot for each passed test. A dot means passed, F means failed. The last line "2 passed in 0.04s" is the final result and means all tests are fine. If a test fails, pytest prints the failing line and the values it compared, which tells you what to fix.

**Command 5: Make a test fail on purpose (to see the workflow catch it)**

    sed -i 's/== 5/== 6/' test_calculator.py
    pytest

Use: Changes the expected value in the add test from 5 to 6, which is wrong, and runs the tests again.

Output meaning: You see "1 failed, 1 passed" and a line showing assert 5 == 6. If you push this change, the GitHub workflow turns red. This proves the workflow really protects the project. Put it back with: sed -i 's/== 6/== 5/' test_calculator.py

**Command 6: Check what Git will push**

    cd ~/All
    git status

Use: Shows which files are new, changed or ignored.

Output meaning: Files in red are not yet added. Files in green are ready to commit. The folders venv and __pycache__ must not appear, because the .gitignore file hides them. If they appear, they would make the repository huge.

**Command 7: Commit and push**

    git add .
    git commit -m "Add CI workflow"
    git push

Use: git add . stages every change. git commit saves them with a message. git push sends them to GitHub, and the push is the event that triggers the workflow.

Output meaning: The commit output shows the number of files changed. The push output ends with a line like "main -> main", which means GitHub received the code.

**Command 8: Read the result on GitHub**

Open https://github.com/Alouzious/devops and click the Actions tab. You will see one line for each push. A green check means every step passed. A yellow circle means the run is still going. A red cross means a step failed. Click the run, then click the job called test, and you can open each step to read its log. In the log you can see Check out code, Set up Python, Install dependencies and Run tests, each one marked with a green tick when it passes.

## **Part 3: Answer to the Question**

The workflow file ci.yml answers all five requirements of the question. It triggers on a push because of on: push. It checks out the code with actions/checkout. It sets up the correct language runtime with actions/setup-python using Python 3.12. It installs the dependencies with pip install -r requirements.txt. It runs the test command with pytest. The result is that every time anyone pushes to the repository, GitHub starts a clean machine, builds the project from scratch and runs the full test suite. This is called Continuous Integration. It catches broken code early, before it reaches other developers, and it gives the team one shared proof that the tests pass.

## **Common Problems and Fixes**

If the workflow does not appear in the Actions tab, check that ci.yml is at .github/workflows/ci.yml at the root of the repository. GitHub ignores workflow files inside subfolders.

If the run fails with "No such file or directory" for requirements.txt, the working-directory line is missing or has the wrong folder name.

If pytest says "command not found" on your machine, you forgot to run source venv/bin/activate.

If the YAML fails to load, check the spaces. YAML uses spaces for structure and never tabs, and every level must be indented by the same amount.

## **Clean Up**

    deactivate
