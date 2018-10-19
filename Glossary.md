[](Indexed-explanations-of-common-terms)

This explains common recurring terms seen around the Evennia documentation. It will be expanded as needed. 

- _[admin-site](#admin-site)_ - the Django web page for manipulating the database
- _[django](#django)_ - web framework Evennia uses for database access and web integration
- _[git](#git)_ - the version-control system we use
- _[github](#github)_ - the online hosting of our source code
- _[pip](#pip)_ - the Python installer
- _pyenv_ - see _[virtualenv](#virtualenv)_
- _[repository](#repository)_ - a store of source code + source history
- _upstream_ - see [github](#github)
- _[twisted](#twisted)_ - networking engine responsible for Evennia's event loop and communications
- _[virtualenv](#virtualenv)_ - a Python program and way to make an isolated Python install


---

### _admin-site_

This usually refers to [Django's](#django) *Admin site* or database-administration web page ([link to Django docs](https://docs.djangoproject.com/en/2.1/ref/contrib/admin/)). The admin site is an automatically generated web interface to the database (it can be customized extensively). It's reachable from the `admin` link on the default Evennia website you get with your server. 

### _django_

[Django](https://www.djangoproject.com/) is a professional and very popular Python web framework, similar to Rails for the Ruby language. It is one of Evennia's central library dependencies (the other one is [Twisted](#twisted)).

Evennia uses Django for two main things - to operate on the database in Python and to structure our web site. 
Through Django, we can work with any supported database (SQlite3, Postgres, MySQL ...) using generic Python instead of database-sensitive SQL: A database table is in Django defined as a Python class (called a *model* in Django's terms). An instance of such a class is then a row in that table. 

There is usually no need to know Django in order to use Evennia - Evennia 'hides' away much of the complexity of Django - for example it further extends the database-model concept with what we refer to as a [typeclass](#typeclass). But should you need the power of Django you can always get it. The most common time for this is when wanting to make a more advanced database query than Evennia's default search functions and utilities allow. One will then need to read about [Django Querysets](https://docs.djangoproject.com/en/2.1/ref/models/querysets/). These are function calls on a special form that lets you build complex queries. They get converted into optimized SQL queries under the hood, suitable for your current database. 

> By the way, Django (and Evennia) does allow you to fall through and send raw SQL if you really want to. So far in Evennia's development no one ever found a need for that though. The Django database abstraction is very, very powerful.

The other aspect where Evennia uses Django is for web integration. This means for example that you specify which Python code to run when a user connects to a given URL with their browser and what to return to them. Django also supply HTML templating (to make dynamic web pages where parts of the HTML is replaced on-the-fly by the value from Python variables). Django also comes with the [admin site](#admin-site), which automatically maps the database into a form accessible from a web browser. 

### _git_

[Git](https://git-scm.com/) is a [version control](https://en.wikipedia.org/wiki/Version_control) tool. It allows us to track the development of the Evennia code by dividing it into units called *commits*. A 'commit' is sort of a save-spot - you save the current state of your code and can then come back to it later if later changes caused problems. By tracking commits we know what 'version' of the code we are currently using. 

Evennia's source code + its source history is jointly called a [repository](#repository). This is centrally stored at our online home on [GitHub](#github). Everyone using or developing Evennia makes a 'clone' of this repository  to their own computer - everyone automatically gets everything that is online, including all the code history. 

> Don't confuse Git and [GitHub](#github). The former is the version control system. The latter is a website (run by a company) that allows you to upload source code controlled by Git for others to see (among other things). 

Git allows multiple users from around the world to efficiently collaborate on Evennia's code: People can make local commits on their cloned code. The commits they do can then be uploaded to GitHub and reviewed by the Evennia lead devs - and if the changes look ok they can be safely *merged* into the central Evennia code - and everyone can *pull* those changes to update their local copies. 

Developers using Evennia often uses Git on their own games in the same way - to track their changes and to help collaboration. This can be done completely independently of Evennia's Git usage. 

Common usage (for non-Evennia developers): 
- `git clone <github-url>` - clone an online repository to your computer. This is what you do when you 'download' Evennia. You only need to do this once. 
- `git pull` (inside local copy of repository) - sync your local repository with what is online.

> Full usage of Git is way beyond the scope of this glossary. See [Tutorial - version control](Version-Control) for more info and links to the Git documentation.

### _github_

[Github](https://github.com/evennia) is where Evennia's source code and documentation is hosted. This online [repository](#repository) of code we also sometimes refer to as _upstream_. 

GitHub is a business, offering free hosting to Open-source projects like Evennia. Despite the similarity in name, don't confuse GitHub the website with [Git](#git), the versioning system. Github hosts Git [repositories](#repository) online and helps with collaboration and infrastructure. Git itself is a separate project.

### _pip_

_[pip](https://pypi.org/project/pip/)_ comes with Python and is the main tool for installing third-party Python packages from the web. Once a python package is installed you can do `import <packagename>` in your Python code.

Common usage:
- `pip install <package-name>` - this will install the given package along with all its dependencies.
- `pip search <name>` - will search Python's central package repository [PyPi](https://pypi.org/) for a package of that name (no,there is no downloadable `evennia` package at this time - we will probably add one in the future though but we rely on people reading our source code so it's not clear how best to do this). 
- `pip install --upgrade <package_name> - to upgrade a package you already have to the latest version.
- `pip install <packagename>==1.5` - install exactly a specific package version.
- `pip install <folder>` - install a Python package you have downloaded earlier (or cloned using git).
- `pip install -e <folder>` - install a local package by just making a soft link to the folder. This means that if the code in `<folder>` changes, the installed Python package is immediately updated. If not using `-e`, one would need to run `pip install --upgrade <folder>` every time to make the changes available when you import this package into your code. Evennia is installed this way. 

For development, `pip` is usually used together with [virtualenv](#virtualenv) to install all packages and dependencies needed for a project in one, isolated location on the hard drive. 

### _repository_

A _repository_ is a version control/[git](#git) term. It represents a folder containing source code plus its versioning history. 

> In Git's case, that history is stored in a hidden folder `.git`. If you ever need to look into this folder you already know Git enough to know why. 

The `evennia` folder you download from us with `git clone` is a repository. The code on [GitHub](#github) we refer to the 'online repository' (or the _upstream_ repository). If you put your game dir under version control, that then becomes a repository as well. 

### _twisted_

[Twisted](https://twistedmatrix.com/trac/) is a heavy-duty asynchronous networking engine. It is one of Evennia's two major library dependencies (the other one is [Django](#django)). Twisted is what "runs" Evennia - it handles Evennia's event loop. Twisted also has the building blocks we need to construct network protocols and communicate with the outside world; such as our MUD-custom version of Telnet, Telnet+SSL, SSH, webclient-websockets etc. Twisted also runs our integrated web server, serving the Django-based website for your game. 

### _virtualenv_

The standard [virtualenv](https://virtualenv.pypa.io/en/stable/) program comes with Python. It is used to isolate all Python packages installed/needed for a given Python project into one folder (we call that folder `pyenv` but it could be called anything). A package environment created this way is usually referred to as "a virtualenv". 

Usage: 
- `virtualenv <name>` - initialize a new virtualenv `<name>` in a new folder `<name>` in the current location. The `<name> we use is `pyenv` in these docs.
- `virtualenv -p path/to/alternate/python_executable <name>` - create a virtualenv using another Python version than default.
- `source <folder_name>/bin/activate`(linux/mac) - activate the virtualenv in `<folder_name>`.
- `<folder_name>\Scripts\activate` (windows) 
- `deactivate` - turn off the currently activated virtualenv.

A virtualenv is 'activated' only for that one console/terminal. Closing the console/terminal deactivates the virtualenv, same as using `deactivate`. Only one virtualenv can be active at a time in each console/terminal, but it's safe to activate the same virtualenv in multiple windows.

Once activated, all Python packages installed with [pip](#pip) will install to `pyenv` rather than to the computer's global install location (like `/usr/local/bin` or `C:\Program Files`). 

> Prolific Python developers often create one virtualenv per project they are working on, to keep the varying installs of needed versions and dependencies cleanly separated from one another. 

When you execute Python code within this activated virtualenv, *only* those packages installed within will be possible to `import` in your source code. So if you installed a Python package globally on your computer, you'll need to install it again in your virtualenv.

> Note that virtualenvs *only* deal with Python programs/packages. Other programs on your computer know and care nothing about if your virtualenv is active or not. 

When your virtualenv is active you should see your console/terminal prompt change to 

    (pyenv) ...

... or whatever name you gave the virtualenv when you initialized it. 

> We sometimes sloppily refer to an activated virtualenv as being "in" the virtualenv. Note however that you never have to actually `cd` into the `pyenv` folder. You can activate it from anywhere and will still be considered "in" the virtualenv wherever you go, until you `deactivate` or close the terminal. 

So, when do I need to have an activated virtualenv? As a simple rule, it needs to be activated *whenever you want to use the `evennia` command* in any capacity. If you get an error to the effect of "the command 'evennia' is not available", the problem is likely because you opened a new console/terminal and forgot to activate the virtualenv there. Simply put, if the virtualenv is not active, none of the Python packages/programs you installed in it will be available. 

> To be clear, [git](#git) is not a Python program. It is installed globally on your computer and you don't need to activate any virtualenv to use the `git` command to update code etc. That said, activating your virtualenv, even when not really needed, is harmless. 