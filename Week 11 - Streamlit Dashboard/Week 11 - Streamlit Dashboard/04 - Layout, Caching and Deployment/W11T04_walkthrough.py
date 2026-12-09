# %% [markdown]
# # Week 11 · Topic 4 — Layout, Caching and Deployment
# 
# **Box we are building: OUTPUT, organised and shipped**
# 
# A page with more than one thing on it needs structure. And once it works
# locally, someone else needs to be able to open it.
# 
# > **Already know this?** Skip to the *Topic 4 Challenge*.

# %% [markdown]
# > These cells show Streamlit code for reading, the way every walkthrough
# 
# 
# 
# > has — but Streamlit pages only really come alive with `streamlit run`.
# 
# 
# 
# > Try each idea by running the matching `examples/` file that way, not by
# 
# 
# 
# > executing these cells directly.

# %% [markdown]
# ---
# ## 1. Columns, sidebar, tabs, expander

# %%
import streamlit as st
import pandas as pd
left, right = st.columns(2)
left.metric("Online", 11)
right.metric("Offline", 1)

st.sidebar.selectbox("Region", ["UK", "EU", "US"])

tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Summary")

with st.expander("Advanced"):
    st.write("Extra options")

# %% [markdown]
# ### Your turn
# Put two `st.metric()` calls side by side using `st.columns(2)`.

# %%
left, right = st.columns(2)
left.metric("Active users", 24)
right.metric("Open alerts", 3)


# %% [markdown]
# ---
# ## 1b. Page title, and a quick chart
# 
# `st.set_page_config()` sets the browser tab's title — call it once, as the very first Streamlit command in the file, before anything else runs. `st.bar_chart()` turns a DataFrame straight into a chart, no separate plotting library needed.

# %%
st.set_page_config(page_title="My Dashboard")

chart_data = pd.DataFrame(
    {"open_issues": [4, 1, 9]}, index=["repo-a", "repo-b", "repo-c"]
)
st.bar_chart(chart_data)

# %% [markdown]
# ### Your turn
# Add `st.set_page_config(page_title=...)` as the first line of a page of your own, then draw one of its numeric columns with `st.bar_chart()`.

# %%
st.set_page_config(page_title="Repository Dashboard", layout="wide")

import pandas as pd
chart_data = pd.DataFrame({"commits": [5, 8, 3]}, index=["Monday", "Tuesday", "Wednesday"])
st.bar_chart(chart_data)


# %% [markdown]
# ---
# ## 1c. Two widgets that look identical need a `key`
# 
# Streamlit tracks each widget by its type, label and position on the page. Two `st.button("Click me")` calls with the same label crash with `StreamlitDuplicateElementId` — give each one a unique `key=` (or vary the label) so Streamlit can tell them apart.

# %%
st.button("Click me", key="click_left")
st.button("Click me", key="click_right")

# %% [markdown]
# ### Your turn
# Reproduce the crash on purpose: put two identical `st.button("Click me")` calls on the same page with no `key=`. Read the error Streamlit shows on the page, then fix it by adding a different `key=` to each.

# %%
st.button("Refresh", key="refresh_button")
st.button("Export", key="export_button")


# %% [markdown]
# ---
# ## 2. `@st.cache_data` — slow work runs once, not on every rerun

# %%

import streamlit as st
import pandas as pd
import time

@st.cache_data
def slow_load(n):
    time.sleep(1)   # pretend this is a real, slow load
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)
st.dataframe(df)


# %% [markdown]
# ### Your turn
# Add your own cached function and confirm it is only slow on its first call.

# %%
@st.cache_data
def load_status_data():
    time.sleep(1)
    return pd.DataFrame({"service": ["Web", "Database"], "status": ["Online", "Online"]})

status_df = load_status_data()
st.dataframe(status_df)


# %% [markdown]
# ---
# ## 3. Secrets — `st.secrets`, the Streamlit-flavoured version of Week 9's `os.environ`

# %%
# .streamlit/secrets.toml (never committed):
#   AI_API_KEY = "sk-..."
#
# api_key = st.secrets["AI_API_KEY"]
print("see the comment - nothing to run here")

# %% [markdown]
# ### Your turn
# Write what your own `.streamlit/secrets.toml` would contain, without actually putting a real key in it.

# %%
# Example .streamlit/secrets.toml file (use a placeholder, never a real key here):
# AI_API_KEY = "replace-with-your-key"

# In the Streamlit app, read it with:
# api_key = st.secrets["AI_API_KEY"]


# %% [markdown]
# ---
# ## 4. Deploying — the real steps
# 
# Push to GitHub, add `requirements.txt`, add secrets and `.db` files to
# `.gitignore`, connect the repo on `share.streamlit.io`.

# %% [markdown]
# ### Your turn
# Write a `requirements.txt` for your own project, listing every library you actually import.

# %% [markdown]
# ---
# ## 5. Several pages: the `pages/` folder
# 
# A Streamlit app with several pages is a folder of ordinary files. Put a folder called `pages` **next to** your main file, and every `.py` file inside it
# becomes an entry in the menu on the left. A number at the start of the file name sets the order; the rest becomes the label.
# 
# ```
# CST1510_CW2/
#   main.py                 <- home page, run with:  streamlit run main.py
#   app_model/              <- your package (session.py holds require_login)
#   pages/
#     1_Data.py             <- menu entry "Data"
#     2_Dashboard.py        <- menu entry "Dashboard"
#     3_Manage.py           <- menu entry "Manage"
# ```
# 
# Three facts to remember:
# - Run Streamlit from the folder that holds `main.py`. Then `from app_model.session import require_login` works from every page.
# - `st.session_state` is shared by all pages, so a login made on the home page is visible on the others.
# - Each page runs from the top on its own, so each protected page must call the guard itself.
# 
# `examples/03_multipage_app/` is a two-page app. Run `streamlit run app.py` from inside it.

# %% [markdown]
# ### Your turn
# Run the example, press the button on the home page three times, and open the second page. Then add a third page and look at the menu.

# %% [markdown]
# ---
# ## Topic 4 Challenge
# 
# Take a page you have already built this week and organise it with at least
# one `st.columns()` and one `st.sidebar` element. Add one `@st.cache_data`
# function if you do not already have one.

# %%
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Ops Console", layout="wide")

@st.cache_data
def load_metrics():
    return pd.DataFrame({"alerts": [2, 5, 1]}, index=["Network", "Application", "Database"])

selected_area = st.sidebar.selectbox("Area", ["All", "Network", "Application", "Database"])
left, right = st.columns(2)
left.metric("Total alerts", int(load_metrics()["alerts"].sum()))
right.metric("Selected area", selected_area)
st.bar_chart(load_metrics())


# %% [markdown]
# ---
# ## Same idea, three fields
# 
# | Field | Looks like |
# |---|---|
# | **AI / Data Science** | a sidebar of dataset filters, tabs per analysis view |
# | **Cyber Security** | tabs separating incidents by severity, a cached feed refresh |
# | **IT** | a sidebar of environment filters, columns of key metrics |

# %% [markdown]
# ---
# ## Common mistakes
# 
# | Mistake | What you see | Fix |
# |---|---|---|
# | reloading the same slow data on every rerun | the page feels sluggish on every click | `@st.cache_data` |
# | running with `python app.py` | no page appears | `streamlit run app.py` |
# | committing `.db` or `secrets.toml` | real secrets or user data in a public repo | `.gitignore`, before the first commit that includes them |
# | forgetting `requirements.txt` | the deployed cloud app fails to even start | list every library you import |
# | two widgets with the same type, label and position | `StreamlitDuplicateElementId` | give each one a unique `key=` |
# | calling `st.set_page_config()` after other Streamlit output | `StreamlitAPIException` | it must be the very first Streamlit command in the file |
# | the menu shows no pages | `pages` is misspelt or not next to the file you ran | the folder must be named exactly `pages`, beside your main file (`main.py` in the project) |
# 
# ## Go deeper
# 
# `examples/01_layout_and_caching.py` — columns, sidebar, tabs, expander, caching, page config, bar_chart, key=
# `examples/02_secrets_and_deployment.py` — st.secrets, requirements.txt, the real deploy steps

# %% [markdown]
# ---
# ## Recap
# 
# | You can now | Using |
# |---|---|
# | organise a page | `st.columns()`, `st.sidebar`, `st.tabs()`, `st.expander()` |
# | set the tab title, and chart a DataFrame | `st.set_page_config()`, `st.bar_chart()` |
# | tell two identical widgets apart | `key="..."` |
# | avoid re-doing slow work | `@st.cache_data` |
# | keep a secret out of your code | `st.secrets` |
# | deploy for real | GitHub + `requirements.txt` + `share.streamlit.io` |
# | make a multipage app | a `pages/` folder next to your main file (`main.py` in the project) |
# 
# **You now have all of Week 11's OUTPUT.** Turn your project into a real page
# in the lab. It carries on from the previous weeks and is not restarted.


