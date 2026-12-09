# Week 10 completion and test notes

## Completed code

- Filled every `# your code here` cell in Topic 1–5 walkthrough notebooks.
- Completed the SQL Basics notebook and the Week 10 Lab notebook.
- Completed the small package exercise and supplied the full `DEMO/project` package (`db.py`, `schema.py`, `users.py`, `records.py`, `load_data.py`).
- Made the walkthroughs safe to re-run, including duplicate-safe example inserts.
- The lab now runs immediately using the included `DEMO/project/DATA/raw.csv`. If you have your own `CST1510_CW2` folder, set `MY_FOLDER` in the first lab cell to use it instead.
- Password hashing prefers bcrypt, with a standard-library PBKDF2 fallback so the included demo and checks work offline. Existing Week 9 bcrypt hashes still need the optional `bcrypt` package to be verified.

## Tests performed

- All 7 notebooks were executed from top to bottom successfully; executed outputs are saved in the notebooks.
- All standalone example Python scripts were run successfully.
- The included `DEMO/project/load_data.py` was run successfully against the bundled CSV.
- The project package was imported and its user registration/login and record CRUD/search checks passed in the lab's temporary test database.
- Python source files were syntax-checked as part of execution.

## Network-dependent step

`DEMO/project/fetch_data.py` calls the live USGS earthquake API. The execution environment has no internet access, so the live API request was not run. The existing bundled `DATA/raw.csv` was used to test CSV loading and the full database migration instead. Run `python fetch_data.py` on your own computer if you want to refresh the live data.
