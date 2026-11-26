BACHAY MEHFOOZ PROTOTYPE ON STREAMLIT: GITHUB + FREE DEPLOYMENT
================================================================

THREE FILES MAKE THE APP
  streamlit_app.py   the Python file Streamlit runs (it shows the page)
  index.html         the clickable prototype itself
  requirements.txt   tells Streamlit what to install

All three must sit at the TOP LEVEL of the GitHub repository, with exactly
these names. The page sends nothing and stores nothing. It is a research
prototype, not a service for reporting real cases.


PART 1: PUT THE FILES ON GITHUB
-------------------------------
1. Unzip this folder on your computer.
2. Check the file names. Windows hides extensions, so in File Explorer
   click View > Show > File name extensions. You must see exactly:
   streamlit_app.py, index.html and requirements.txt
   (not streamlit_app.py.txt, and not "Bachay Mehfooz Prototype.html").
3. Sign in at https://github.com (create a free account if needed).
4. Click the + button at the top right > "New repository".
   Name it, for example: bachay-mehfooz-streamlit
   Choose PUBLIC. Click "Create repository".
5. Click "uploading an existing file" (or Add file > Upload files).
6. Drag in the THREE FILES, not the folder. Drag only the files so they
   sit at the top level.
   (.gitignore and this README are optional.)
7. Click "Commit changes".
8. Check: the repository page should list streamlit_app.py, index.html
   and requirements.txt directly, with no folder in front of them.


PART 2: DEPLOY ON STREAMLIT COMMUNITY CLOUD (FREE)
--------------------------------------------------
1. Go to https://share.streamlit.io
2. Click "Continue with GitHub" and allow access when asked.
3. Click "Create app", then choose to deploy from an existing repository
   on GitHub. (Button names may change slightly over time.)
4. Fill in:
   Repository:       YOUR-USERNAME/bachay-mehfooz-streamlit
   Branch:           main
   Main file path:   streamlit_app.py
5. Optional: open "Advanced settings" to choose a short app address
   (a "custom subdomain") such as bachay-mehfooz.
6. Click "Deploy".
7. Wait 2 to 5 minutes while it installs. You will see a log. When it
   finishes, your app opens at an address like
   https://bachay-mehfooz.streamlit.app


IF SOMETHING GOES WRONG
-----------------------
- "File not found" for streamlit_app.py:
  The file is inside a folder, or misnamed. Move it to the top level.
- The page area is blank or says index.html is missing:
  index.html must be in the same folder as streamlit_app.py.
- "No module named streamlit" or install errors:
  requirements.txt is missing or misnamed. It must contain the single
  line:  streamlit>=1.38,<2
- The app says it is "sleeping" or asks to be woken:
  Free Streamlit apps go to sleep when nobody uses them for a while.
  Click the button to wake it. This is normal on the free plan.
- You cannot see your repository in the list:
  Streamlit needs permission to read it. In Streamlit, open Settings and
  check the GitHub connection, or re-allow access on GitHub under
  Settings > Applications.
- The app address does not work for other people:
  Open the app, click Share (or check Settings > Sharing) and make sure
  it is public.


TO UPDATE LATER
---------------
Upload a new index.html to the same repository (Add file > Upload files).
Streamlit redeploys automatically within a minute or two.


TO RUN IT ON YOUR OWN COMPUTER FIRST (OPTIONAL)
-----------------------------------------------
  pip install -r requirements.txt
  streamlit run streamlit_app.py
It opens in your browser at http://localhost:8501


BEFORE YOU SHARE THE LINK
-------------------------
- The page asks search engines not to list it, so only people with the
  link will find it.
- Keep the "research prototype" wording. Nobody monitors it. Never present
  it as a way to report real cases.
- Every translation is an unreviewed draft. Balochi is a first draft and
  the Balti entry reuses Urdu. Have native speakers check them before any
  testing with people.
- The page loads its fonts from Google, so it needs an internet connection
  to look its best.
- This wrapper only shows the clickable prototype. The Python Flask app
  (with reports, a staff queue and a database) is a different project and
  does NOT run on Streamlit. Keep it private until safeguarding is in place.
