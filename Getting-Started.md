[](Explains how to download, install and start Evennia for the first time.)
This will help you download, install and start Evennia for the first time.

*Note: You don't need to make anything visible to the 'net in order to run and test out Evennia. Apart from installing and updating you don't even need to have an internet connection. Of course you'll probably want to put your game online once it matures enough, but until then it works fine to develop and play around completely in the sanctity and isolation of your local machine.* 

<wiki:toc max_depth="2" />


### Quick start

For you who are extremely impatient, here's the gist of getting a vanilla Evennia install running.

1. Download and install Python and GIT. Start a Console/Terminal
1. `pip install virtualenv`
1. `cd` to some place to put your virtualenv
1. `virtualenv pyenv`
1. `source pyenv/bin/activate` (Linux, Mac), `pyenv\Scripts\activate` (Windows)
1. `cd` to some place to put evennia
1. `git clone https://github.com/evennia/evennia.git` or `git clone git@github.com:evennia/evennia.git`
1. `pip install -r requirements.txt`
1. `cd evennia/game` (Linux, Mac), `cd evennia\game` (Windows)
1. `python manage.py`
1. `python manage.py migrate`
1. `python evennia.py -i start`
Evennia should now be running and you can connect to it by pointing a web browser to `http://localhost:8000` or a MUD telnet client to `localhost:4000`.

Read on for more detailed instructions. 

### Prerequisites

As far as operating systems go, any system with Python support should work.
- Linux/Unix
- Windows (2000, XP, Vista, Win7, Win8)
- Mac OSX (>=10.5 recommended) 

If you run into problems, or have success running Evennia on another platform, please let us know. 

You'll need the following packages and minimum versions in order to run Evennia (you *don't* need to install most of them manually though, read on):

- [Python](http://www.python.org) (v2.7+, not supporting v3.x).
- [Twisted](http://twistedmatrix.com) (v12.0+)
 - [ZopeInterface](http://www.zope.org/Products/ZopeInterface) (v3.0+)  - usually included in Twisted packages
 - Windows users need [pypiwin32](https://pypi.python.org/pypi/pypiwin32).
- [Django](http://www.djangoproject.com) (v1.7+, be warned that latest dev version is usually untested with Evennia)
 - [Pillow](http://python-imaging.github.io/) (Python Image Library). This is often distributed with Django. As a backup you can also try the older [PIL](http://www.pythonware.com/products/pil), on which Pillow is based.
 - [Pip](https://pypi.python.org/pypi/pip) (Python Installer). This is packaged with Python starting with Python2.7.9. 
- [virtualenv](http://pypi.python.org/pypi/virtualenv) - the defacto standard way of keeping any mix of Python library versions updated on the same computer without conflicts. 
- [GIT](http://git-scm.com/) - version control software for getting and updating Evennia itself
 - Windows users are recommended to use [GIT for Windows](http://msysgit.github.io/)
 - Mac users can use the [git-osx-installer](http://code.google.com/p/git-osx-installer/) or MacPorts as described [here](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac).

Optional:

- [PyPy](http://pypy.org) (v1.7+)
 - Optional faster implementation of Python. See [here](#optional-running-under-pypy) for how to run Evennia under PyPy.

### Step 1: Installing pre-requisites

Generally, you only need to "manually" download and install Python and GIT, the rest is handled by Python's installers. 

#### Linux

Most Linux systems already have Python installed out of the box. Starting with Python 2.7.9 and later, `pip`, the python install manager, is packaged with Python. If your Python version is lower than 2.7.9 you need to install pip separately. In Debian-derived systems (like Ubuntu, Mint etc) this will work (as root): 

```
apt-get install python git python-pip
```

If you don't have root access, these are standard packages you should easily be able to request your sysadmin to install for you. If you later get errors with a missing `Python.h` when installing `Pillow`, you should `apt-get install python-dev` as well.

We will henceforth use `pip` to install the remaining python packages we need. Go to a directory where you want to host your python development: 

```
cd /path/to/my/pythondevel/
pip install virtualenv 
virtualenv pyenv
```

This will first download and install the [virtualenv](https://virtualenv.pypa.io/en/latest/) program. This allows us to install new Python packages without interfering with default packages on your system. Activate the virtual environment:

```
source pyenv/bin/activate
```

The text `(pyenv)` should appear next to your prompt to show the virtual environment is active (use `deactivate` to turn it off). We need to activate the virtual environment like this every time we start a new terminal if we want to have access to the Evennia-related environment. We don't have to be "inside" the `pyenv` folder though, as long as the environment is active we can do everything else without caring about `pyenv`. Now go to a place where you want a folder `evennia` to be created and download evennia itself: 

```
git clone https://github.com/evennia/evennia.git     
```

If you have ssh keys set up in github you might want to use this instead:

```
git clone git@github.com:evennia/evennia.git
```

Henceforth you just stand in the `evennia` directory and use `git pull` to get the latest updates. Next we get Evennia's dependencies:

```
cd evennia 
pip install -r requirements.txt 
```

Evennia and all its dependencies are now installed.

#### MacOSX

Users of recent MacOSX have Python 2.7 installed from the onset ([this](http://docs.python-guide.org/en/latest/starting/install/osx/) discusses how you may upgrade it). GIT can be obtained with [git-osx-installer](http://code.google.com/p/git-osx-installer/) or otherwise via MacPorts as described [here](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac). 

If your Python version is lower than 2.7.9 you will need to install `pip` manually:

```
sudo easy_install pip
```

From there on, use `pip` to get virtualenv and set things up the same way as described for Linux above. 

#### Windows

Windows users should first and foremost recognize that the Evennia server is run from the command line, something which some might not be familiar with (based on the questions we have received). In the Windows launch menu, just start *All Programs -> Accessories -> command prompt* and you will get the Windows command line interface. There are plenty of online tutorials on using the Windows command line, one example is found [here](http://www.bleepingcomputer.com/tutorials/windows-command-prompt-introduction/). 

Install Python from the Python homepage [here](https://www.python.org/downloads/windows/). You will need to be a Windows Administrator to install packages. You want Python version 2.7+ (Evennia does not support Python3), ideally 2.7.9 or later. When installing, make sure to checkmark all install options, especially the one about making Python available on the path (this allows you to just write `python` in any console without first finding where the `python` program actually sits on your hard drive). You need to also get [GIT](http://git-scm.com/downloads) and install it.

Next `cd` to a place where you want to set up your Python development. If you installed Python 2.7.9 or later, the `pip` program will be available to you (otherwise it can be downloaded separately with `easy_install pip` as Administrator in a Console). 

```
cd path\to\my\pythondev
pip install virtualenv
virtualenv pyenv
```

A new folder `pyenv` will be created in your current directory. This is where we will install all our Python packages. We need to activate this "[virtual environment](https://virtualenv.pypa.io/en/latest/)" so that Python and `pip` knows to install things here: 

```
pyenv\Scripts\activate
```

If the prompt changes to show `(pyenv)` then the virtual environment is active (you can turn it off with the single command `deactivate` later if you want). We must activate `pyenv` like this every time we start a new Console in order to have access to the Python environment. Once active we don't have to care about the `pyenv` folder itself though - we can put our other files wherever we want. So, with the virtual environment active, `cd` somewhere you want to install evennia and run: 

```
git clone https://github.com/evennia/evennia.git     
```

If you have ssh keys set up in github you might want to use this instead:

```
git clone git@github.com:evennia/evennia.git
```

A new folder `evennia` appeared. In the future, just stand in this folder and do `git pull` to get the latest updates. Now we will use `pip` to install all of Evennia's dependencies. Windows users will need to install the `pypiwin32` package in addition to the other dependencies.

```
pip install pypiwin32
cd evennia
pip install -r requirements.txt
```

Evennia and all its dependencies are now installed. If you don't have a compiler installed (most Windows users don't) you might get a warning about "unoptimized" modules with links to installing the Visual C++ compiler. This is optional, it is currently unknown if these "unoptimized" modules have any bearing on performance.


### Step 2: Setting up the Server

From within the Evennia `game` directory (`evennia/game/`, if you followed the GIT instructions above) type the following to trigger the automatic creation of an empty `settings.py` file. 

     python manage.py

Your new `settings.py` file will just be an empty template initially. In `evennia/src/settings_default.py` you will find the settings that may be copied/pasted into your `settings.py` to override the defaults. This will be the case if you want to adjust paths or use something other than the default SQLite3 database engine. You *never* want to modify `settings_default.py` directly - as the server is developed, this file will be overwritten with new versions and features. 

If you would like to use something other than the default SQLite3 setup (which works "out of the box"), you'll need to copy the `DATABASE_*` variables from `settings_defaults.py` and paste them to `settings.py`, making your modifications there.

*Note that the settings.py file is in fact a normal python module which imports the default settings. This means that all variables have been set to default values by the time you get to change things. So to customize a particular variable you have to copy&paste it to your settings file - and you have to do so also for variables that depend on that variable (if any), or the dependent variables will remain at the default values.*

Next, enter the following command in a terminal or shell to create the database file (in the case of SQLite3) and populate the database with the tables Evennia needs:

     python manage.py migrate

You will see a lot of spammy install messages. If all goes well, you're ready to continue to the next step. If not, look at the error messages and double-check your `settings.py` file.

When we make changes to the database schema in the future you just need to re-run the `manage.py migrate` command to have your existing database updated for you. We announce schema updates on the [mailing list](https://groups.google.com/forum/#!forum/evennia). The mailing list is also viewable from the evennia homepage.

### Step 3: Starting and Stopping the Server

To start the server, make sure you're in the directory `evennia/game` and execute `evennia.py` like this:

     python evennia.py -i start

(The `-i` flag means that the server starts in *interactive mode*, as a foreground process. You will see debug/log messages directly in the terminal window instead of logging them to a file.)

You should be asked to create a superuser. Make **sure** you create a superuser here when asked, this becomes your login name for the superuser (owner) account in game. It will ask for email address and password. The email address does not have to exist (evennia does not check it).

After entering the superuser information, the server and portal will start for the first time. Evennia will quickly run some first-time configurations (notably pre-create an in-game Character with the same name as your superuser), restart once and then be running.   

To stop Evennia later, do:

     python evennia.py stop

See [Running Evennia](Start Stop Reload) for more advanced options on controlling Evennia's processes. 

### Step 4: Connecting to the server

The Evennia server is now up and running. You should be able to login with any traditional mud client or telnet client using the name and password you specified when syncing the database. If you are just testing the server out on your local machine, the server name will most likely be `localhost` whereas the port used by default is `4000`. 

If the defaults are not changed, Evennia will also start its own Twisted-based web server on port 8000. Point  your web browser to `http://localhost:8000/`. The *admin interface* allows you to edit the game database online and you can connect directly to the game by use of our web client.

Welcome to Evennia! Why not try [building something](Building Quickstart) next?


### Optional: Running under PyPy

Evennia can also be run under [PyPy](http://pypy.org), a fast alternative implementation of standard Python. Evennia under PyPy generally takes longer to start but may run faster once its up (just how much is currently untested so feel free to report your findings). 

You first need to download and install PyPy. See the [PyPy](http://pypy.org) homepage for instructions. This may be the most tricky step depending on your operating system. Read the instructions on the PyPy homepage carefully.  

Next you should create a new, separate virtual environment for your pypy-powered server:

    virtualenv mudenv --python=/usr/bin/pypy

Replace `/usr/bin/pypy` with the full path to your PyPy binary on your system.

Next you activate the virtual environment as normal. Make sure to install all dependencies within the virtual environment. If `pip` aborts with a message about "dependence is already satisfied", use the `--upgrade` option. This way PyPy-enhanced versions of the dependencies will be installed wherever applicable. 

Download and configure Evennia as usual. Then just start it like this: 

     pypy evennia.py -i start

Inside the game you can do the following (as superuser) to test that PyPy is working: 

     @py import __pypy__

If this works Evennia is running under pypy. If you get an ImportError there was some problem and normal cPython is still being used.  
