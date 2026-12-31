# 7. Set up GitHub and the database

**Why this chapter matters.** GitHub does three jobs for you. It keeps every version of your work, so you cannot lose it. It runs your code on a clean computer, which proves it works. And it is public, so an employer can see what you built without taking your word for it.

Go slowly here. Setting up is the most annoying part of the whole guide, and it only happens once.

## The five words you need

| Word | Meaning |
|---|---|
| **Repository** (repo) | A project folder that remembers its history |
| **Commit** | A saved snapshot, with a short note on what you changed |
| **Push** | Send your commits to GitHub |
| **Terminal** | A window where you type commands |
| **Codespace** | A computer in your browser, run by GitHub, with everything already installed |

## Step 1: put the practice repo on GitHub

1. Create a free account at [github.com](https://github.com). Choose a username you would be happy to put on a resume.
2. Unzip `pricing-bootcamp.zip` somewhere you will find it again.
3. Install [GitHub Desktop](https://desktop.github.com) and sign in.
4. Choose **File**, then **Add local repository**, and pick the `pricing-bootcamp` folder. It will say this is not a repository yet and offer to create one. Accept.
5. Click **Publish repository**. Uncheck "Keep this code private", so that employers can see it.

Use GitHub Desktop and not drag-and-drop on the website. The folder contains hidden files that make the automatic checks work, and drag-and-drop often misses them.

## Step 2: open it and build the database

**The easy way, in your browser.** On your repo's page, click **Code**, then **Codespaces**, then **Create codespace on main**. The first start takes a few minutes, because it installs everything and builds the database for you. A free account includes 120 core hours a month, which is 60 hours on the smallest machine ([GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)). Stop the codespace when you finish for the day.

**On your own computer.** Install [Python](https://www.python.org/downloads/) 3.11 or newer and [VS Code](https://code.visualstudio.com). Open the folder in VS Code, choose **Terminal**, then **New Terminal**, and type these one at a time:

```
pip install -r requirements.txt
python scripts/build_database.py
python scripts/make_excel_pack.py
```

On a Mac, type `python3` wherever you see `python`.

The build script downloads about 62 MB of public data and creates one file, `data/pricing.db`. You should see this:

```
Tables ready:
  juice_products         11 rows
  juice_stores           83 rows
  juice_sales       106,139 rows
  hotel_bookings    119,390 rows
  shop_lines        541,909 rows
  b2b_invoices        2,400 rows
```

## Step 3: ask your first question

```
python run.py "SELECT * FROM juice_products"
```

You have just queried a database. To see every table and column:

```
python run.py --tables
```

You cannot break anything. The database opens in read-only mode, and if the file is ever damaged you can build it again.

## Step 4: check your progress and push it

```
python check.py
```

This lists every exercise with `[x]` for right, `[!]` for needs another look, and `[ ]` for not started. Then save your work to GitHub:

1. In GitHub Desktop, write a short note such as "Finish SQL exercise 1".
2. Click **Commit to main**, then **Push origin**.

In a codespace, use the **Source Control** button on the left instead. It has the same two steps.

After every push, GitHub builds the database from nothing and runs `check.py` again. Look under the **Actions** tab. Green means your answers work on a computer that is not yours. This is free for public repositories ([GitHub](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)).

**Commit every time you study**, even if it is one query. A history of small, steady commits shows an employer more than one big upload the night before you applied.

## When something goes wrong

| You see | It means | Do this |
|---|---|---|
| `python: command not found` | Your computer calls it `python3` | Type `python3` instead |
| `No module named pandas` | The tools are not installed | Run `pip install -r requirements.txt` |
| `No database yet` | You skipped the build | Run `python scripts/build_database.py` |
| `Could not download ...` | Your network blocked it | Try another network, or follow the link it prints |
| A red cross on GitHub | An answer is wrong, or a file is missing | Click the cross and read the last few lines |

If you are stuck for more than 20 minutes, copy the exact error into a search engine or an AI assistant. That is not cheating. It is how professionals do it.

## What's in the repo

| Folder | What it holds |
|---|---|
| `guide/` | This guide, one file per chapter |
| `exercises/` | Where you write your SQL, Python and Excel answers |
| `exams/` | Three exams and the files for your answers |
| `projects/` | Where your portfolio goes, with a template |
| `solutions/` | Answers. Nobody will stop you, but looking early costs you the learning |
| `data/README.md` | What every column means, and who owns the data |
