# Task 2: GitHub Actions workflow (.github/workflows/ci.yml)

## What the workflow does
1. Triggers on every push to the repository
2. Checks out the code (actions/checkout)
3. Sets up the Python runtime (actions/setup-python)
4. Installs dependencies from requirements.txt
5. Runs the test command (pytest)

## Test locally first
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest

## Push to GitHub (own repo so .github is at the root)
git init
git add .
git commit -m "Add CI workflow"
git branch -M main
git remote add origin https://github.com/Alouzious/ci-demo.git
git push -u origin main

Then open the repo on GitHub and click the Actions tab to see it run.
