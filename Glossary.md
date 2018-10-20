[](Indexed-explanations-of-common-terms)

This explains common recurring terms used in the Evennia docs. It will be expanded as needed. 

- _[admin-site](#admin-site)_ - the Django web page for manipulating the database
- _[django](#django)_ - web framework Evennia uses for database access and web integration
- _[git](#git)_ - the version-control system we use
- _[github](#github)_ - the online hosting of our source code
- _[pip](#pip)_ - the Python installer
- _pyenv_ - see _[virtualenv](#virtualenv)_
- _[repository](#repository)_ - a store of source code + source history
- _[twisted](#twisted)_ - networking engine responsible for Evennia's event loop and communications
- _upstream_ - see [github](#github)
- _[virtualenv](#virtualenv)_ - a Python program and way to make an isolated Python install


---

### _admin-site_

This usually refers to [Django's](#django) *Admin site* or database-administration web page ([link to Django docs](https://docs.djangoproject.com/en/2.1/ref/contrib/admin/)). The admin site is an automatically generated web interface to the database (it can be customized extensively). It's reachable from the `admin` link on the default Evennia website you get with your server. 

### _django_

[Django](https://www.djangoproject.com/) is a professional and very popular Python web framework, similar to Rails for the Ruby language. It is one of Evennia's central library dependencies (the other one is [Twisted](#twisted)). Evennia uses Django for two main things - to map all database operations to Python and for structuring our web site.
 
Through Django, we can work with any supported database (SQlite3, Postgres, MySQL ...) using generic Python instead of database-specific SQL: A database table is represented in Django as a Python class (called a *model*). An Python instance of such a class represents a row in that table. 

There is usually no need to know the details of Django's database handling in order to use Evennia - it will handle most of the complexity for you under the hood using what we call [typeclasses](#typeclass). But should you need the power of Django you can always get it. Most commonly people want to use "raw" Django when doing more advanced/custom database queries than offered by Evennia's [default search functions](https://github.com/evennia/evennia/wiki/Tutorial:-Searching-For-Objects). One will then need to read about Django's _querysets_. Querysets are Python method calls on a special form that lets you build complex queries. They get converted into optimized SQL queries under the hood, suitable for your current database. [Here is our tutorial/explanation of Django queries](https://github.com/evennia/evennia/wiki/Tutorial:-Searching-For-Objects#queries-in-django).

> By the way, Django (and Evennia) does allow you to fall through and send raw SQL if you really want to. It's highly unlikely to be needed though; the Django database abstraction is very, very powerful.

The other aspect where Evennia uses Django is for web integration. On one end Django gives an infrastructure for wiring Python functions (called *views*) to URLs: the view/function is called when a user goes that URL in their browser, enters data into a form etc. The return is the web page to show. Django also offers templating with features such as being able to add special markers in HTML where it will insert the values of Python variables on the fly (like showing the current player count on the web page). [Here is one of our tutorials on wiring up such a web page](https://github.com/evennia/evennia/wiki/Add-a-simple-new-web-page). Django also comes with the [admin site](#admin-site), which automatically maps the database into a form accessible from a web browser. 

### _git_

[Git](https://git-scm.com/) is a [version control](https://en.wikipedia.org/wiki/Version_control) tool. It allows us to track the development of the Evennia code by dividing it into units called *commits*. A 'commit' is sort of a save-spot - you save the current state of your code and can then come back to it later if later changes caused problems. By tracking commits we know what 'version' of the code we are currently using. 

Evennia's source code + its source history is jointly called a [repository](#repository). This is centrally stored at our online home on [GitHub](#github). Everyone using or developing Evennia makes a 'clone' of this repository  to their own computer - everyone automatically gets everything that is online, including all the code history. 

> Don't confuse Git and [GitHub](#github). The former is the version control system. The latter is a website (run by a company) that allows you to upload source code controlled by Git for others to see (among other things). 

Git allows multiple users from around the world to efficiently collaborate on Evennia's code: People can make local commits on their cloned code. The commits they do can then be uploaded to GitHub and reviewed by the Evennia lead devs - and if the changes look ok they can be safely *merged* into the central Evennia code - and everyone can *pull* those changes to update their local copies. 

Developers using Evennia often uses Git on their own games in the same way - to track their changes and to help collaboration with team mates. This is done completely independently of Evennia's Git usage. 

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
- `pip install <package-name>` - install the given package along with all its dependencies.
- `pip search <name>` - search Python's central package repository [PyPi](https://pypi.org/) for a package of that name.
- `pip install --upgrade <package_name> - upgrade a package you already have to the latest version.
- `pip install <packagename>==1.5` - install exactly a specific package version.
- `pip install <folder>` - install a Python package you have downloaded earlier (or cloned using git).
- `pip install -e <folder>` - install a local package by just making a soft link to the folder. This means that if the code in `<folder>` changes, the installed Python package is immediately updated. If not using `-e`, one would need to run `pip install --upgrade <folder>` every time to make the changes available when you import this package into your code. Evennia is installed this way. 

For development, `pip` is usually used together with [virtualenv](#virtualenv) to install all packages and dependencies needed for a project in one, isolated location on the hard drive. 

### _repository_

A _repository_ is a version control/[git](#git) term. It represents a folder containing source code plus its versioning history. 

> In Git's case, that history is stored in a hidden folder `.git`. If you ever feel the need to look into this folder you probably already know enough Git to know why. 

The `evennia` folder you download from us with `git clone` is a repository. The code on [GitHub](#github) is often referred to as the 'online repository' (or the _upstream_ repository). If you put your game dir under version control, that of course becomes a repository as well. 

### _twisted_

[Twisted](https://twistedmatrix.com/trac/) is a heavy-duty asynchronous networking engine. It is one of Evennia's two major library dependencies (the other one is [Django](#django)). Twisted is what "runs" Evennia - it handles Evennia's event loop. Twisted also has the building blocks we need to construct network protocols and communicate with the outside world; such as our MUD-custom version of Telnet, Telnet+SSL, SSH, webclient-websockets etc. Twisted also runs our integrated web server, serving the Django-based website for your game. 

### _virtualenv_

The standard [virtualenv](https://virtualenv.pypa.io/en/stable/) program comes with Python. It is used to isolate all Python packages needed by a given Python project into one folder (we call that folder `pyenv` but it could be called anything). A package environment created this way is usually referred to as "a virtualenv". 

Usage: 
- `virtualenv <name>` - initialize a new virtualenv `<name>` in a new folder `<name>` in the current location. Called `pyenv` in these docs.
- `virtualenv -p path/to/alternate/python_executable <name>` - create a virtualenv using another Python version than default.
- `source <folder_name>/bin/activate`(linux/mac) - activate the virtualenv in `<folder_name>`.
- `<folder_name>\Scripts\activate` (windows) 
- `deactivate` - turn off the currently activated virtualenv.

A virtualenv is 'activated' only for the console/terminal it was started in, but it's safe to activate the same virtualenv many times in different windows if you want. Once activated, all Python packages now installed with [pip](#pip) will install to `pyenv` rather than to a global location like `/usr/local/bin` or `C:\Program Files`.

> Note that if you have root/admin access you *could* install Evennia globally just fine, without using a virtualenv. It's strongly discouraged and considered bad practice though. Experienced Python developers tend to rather create one new virtualenv per project they are working on, to keep the varying installs cleanly separated from one another. 

When you execute Python code within this activated virtualenv, *only* those packages installed within will be possible to `import` from your Python code. So if you installed a Python package globally on your computer, you'll need to install it again in your virtualenv.

> Virtualenvs *only* deal with Python programs/packages. Other programs on your computer couldn't care less if your virtualenv is active or not. So you could use `git` without the virtualenv being active, for example.

When your virtualenv is active you should see your console/terminal prompt change to 

    (pyenv) ...

... or whatever name you gave the virtualenv when you initialized it. 

> We sometimes say that we are "in" the virtualenv when it's active. But just to be clear - you never have to actually `cd` into the `pyenv` folder. You can activate it from anywhere and will still be considered "in" the virtualenv wherever you go until you `deactivate` or close the console/terminal. 

So, when do I *need* to activate my virtualenv? If the virtualenv is not active, none of the Python packages/programs you installed in it will be available to you. So at a minimum, *it needs to be activated whenever you want to use the `evennia` command* for any reason. If you get an error saying something like "the command 'evennia' is not available" it's probably because your virtualenv is not active yet.