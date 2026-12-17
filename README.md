# Titanic EDA — Project 01

Exploratory Data Analysis using Python, Pandas, Matplotlib, Seaborn and Streamlit.

## Requirements covered
- DataFrame operations: `head()`, `info()`-style column summary and `describe()`.
- Missing-value analysis, duplicate detection/removal and common Titanic imputations.
- Grouping and aggregation: survival by gender, passenger class and age group.
- Charts and cleaned CSV download.

## Files
- `app.py` — interactive Streamlit dashboard.
- `Titanic_EDA.ipynb` — step-by-step Jupyter Notebook.
- `requirements.txt` — dependencies.
- `.gitignore` — excludes local environment files.

## Run locally (Windows / VS Code)
1. Install Python 3.10+ from https://www.python.org/downloads/.
2. Open this folder in VS Code and select Terminal → New Terminal.
3. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   If activation is blocked:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```
4. Install packages:
   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Run:
   ```powershell
   python -m streamlit run app.py
   ```
   Open the local URL printed in the terminal (normally http://localhost:8501).

The app loads the classic Titanic training CSV from a public GitHub raw URL. Internet access is required for this default dataset. Alternatively, upload a CSV in the sidebar.

## Upload to GitHub
1. Sign in at https://github.com/ and click **New repository**.
2. Name it `titanic-eda-project`; choose **Public** if your evaluator needs access.
3. Click **Create repository**. Do not add another README because this folder already has one.
4. Extract this ZIP. Open the extracted project folder.
5. In the empty GitHub repository, choose **Add file → Upload files**.
6. Drag all files inside the project folder into the upload area (including README.md and .gitignore).
7. Enter commit message `Add Titanic EDA project`, then click **Commit changes**.
8. Your repository URL will be `https://github.com/YOUR-USERNAME/titanic-eda-project`. Replace `YOUR-USERNAME` with your GitHub username and verify the repo is public.

## Get a live project URL (if submission asks for a working website)
A GitHub repository URL is a code link, not a running app. To get a live dashboard:
1. Push this project to a public GitHub repository.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app**, choose your repository, branch `main`, and main file path `app.py`.
4. Click **Deploy**. After deployment succeeds, copy the generated `https://....streamlit.app` address.
5. Test the live link in a private/incognito browser window before submitting.

Do not submit `localhost`; it only works on your own computer.
