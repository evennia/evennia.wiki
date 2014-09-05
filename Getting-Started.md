[](Explains how to download, install and start Evennia for the first time.)
This will help you download, install and start Evennia for the first time.

*Note: You don't need to make anything visible to the 'net in order to run and test out Evennia. Apart from installing and updating you don't even need to have an internet connection. Of course you'll probably want to put your game online once it matures enough, but until then it works fine to develop and play around completely in the sanctity and isolation of your local machine.* 

<wiki:toc max_depth="2" />


### Quick start

For you who are extremely impatient, here's the gist of getting a vanilla Evennia install running.

1. Get the pre-requisites (Python, Django, Twisted, South and GIT).
1. Start a command terminal/dos prompt and change directory to where you want to have your `evennia` folder appear.
1. `git clone https://github.com/evennia/evennia.git` or `git clone git@github.com:evennia/evennia.git`
1. `cd evennia/game`
1. `python manage.py`
1. `python manage.py syncdb`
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

You'll need the following packages and minimum versions in order to run Evennia:

- [Python](http://www.python.org) (v2.6+, not supporting v3.x).
 - Windows users are recommended to use [ActivePython](http://www.activestate.com/activepython/downloads) instead (but that may have issues with outdated packages, see notes under Windows installation).
- [Twisted](http://twistedmatrix.com) (v11.0+)
 - [ZopeInterface](http://www.zope.org/Products/ZopeInterface) (v3.0+)  - usually included in Twisted packages
 - Windows users might also need [pywin32](http://sourceforge.net/projects/pywin32).
- [Django](http://www.djangoproject.com) (v1.5+, be warned that latest dev version is usually untested with Evennia)
 - [Pillow](http://python-imaging.github.io/) (Python Image Library). This is often distributed with Django. As a backup you can also try the older [PIL](http://www.pythonware.com/products/pil), on which Pillow is based.
- [South](http://south.aeracode.org/) (v0.8.4+)
 - South is used to track and apply changes to the database's structure.

To download/update Evennia:
- [GIT](http://git-scm.com/)
 - Windows users are recommended to use [GIT for Windows](http://msysgit.github.io/)
 - Mac users can use the [git-osx-installer](http://code.google.com/p/git-osx-installer/) or MacPorts as described [here](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac).

Optional:
- [virtualenv](http://pypi.python.org/pypi/virtualenv) 
 - Easily install required Python packages without affecting default system versions.
- [PyPy](http://pypy.org) (v1.7+)
 - Optional faster implementation of Python. See [here](GettingStarted#Optional:_Running_under_PyPy) for how to run Evennia under PyPy.

### Installing pre-requisites

#### All platforms

All platforms should be able to use [virtualenv](http://pypi.python.org/pypi/virtualenv) to set up their Evennia environment. Virtualenv requires Python. GIT also needs to be installed separately.

A virtualenv setup allows you to install a local version of a Python package without affecting globally installed versions you may have. This can be important for some platforms where the "official" distributions are lagging behind. For production servers a virtualenv is highly recommended in order to easily track security updates. Using a virtual environment may also be your *only* option if you don't have permission to install system-wide programs on the machine (such as when running on a remote server).

Virtualenv is a command line program:

``` 
    virtualenv mudenv
    source mudenv/bin/activate # linux/mac 
    <path_to_this_place>mudenv\Scripts\activate.bat  # Windows
    pip install django twisted south pillow
```
See [A separate installation environment with virtualenv](https://github.com/evennia/evennia/wiki/Getting-Started#wiki-optional-a-separate-installation-environment-with-virtualenv) for more detailed instructions.

#### Linux

Linux package managers usually handle everything for you. On Debian-derived systems (such as Ubuntu) you can do something like this (as root) to get all you need: 

     apt-get install python python-django python-twisted python-django-south git

*Gentoo (and maybe other distros?) seems to distribute Twisted in multiple packages. Beyond the main `twisted` package you will need to get at least `twisted-conch` and `twisted-web`.* 

Distributions quite often lag behind and may ship packages too old or unsupported by Evennia. They may also be slow with security fixes. So make sure to check so your distro is not installing too old versions, this may lead to later unexpected errors even if the install first appears to work. If you find your distro offers unsupported versions of dependencies, use a virtualenv instead.

#### Mac

Mac users should use a [virtual environment](https://github.com/evennia/evennia/wiki/Getting-Started#wiki-optional-a-separate-installation-environment-with-virtualenv) to avoid conflicts with any Twisted versions installed by the system. GIT can be obtained with [git-osx-installer](http://code.google.com/p/git-osx-installer/) or otherwise via MacPorts as described [here](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac).

All interaction is done from a terminal window. You might need to get the [Xcode](https://developer.apple.com/xcode/) development system to install some packages (like Twisted) that requires extension compiling. You can also retrieve the dependencies directly and install them through their native installers or python setups.

#### Windows

Windows users should first and foremost recognize that the Evennia server is run from the command line, something which some might not be familiar with (based on the questions we have received). In the Windows launch menu, just start *All Programs -> Accessories -> command prompt* and you will get the Windows command line interface. There are plenty of online tutorials on using the Windows command line, one example is found [here](http://www.bleepingcomputer.com/tutorials/windows-command-prompt-introduction/).

##### Windows ActivePython

*Note: Currently (June 2014), ActivePython is offering old versions of Django and a buggy version of South in its repository. So Windows users are for the moment not recommended to use ActivePython.*

Windows users have the option of using [ActivePython](http://www.activestate.com/activepython/downloads)  instead of the usual Python. This has the advantage of easier pre-compiled Windows packages. Get the 32-bit version (it seems the 64-bit one won't let you download any packages without paying for a "Business" license). If ActivePython is installed, you can use [pypm](http://docs.activestate.com/activepython/2.6/pypm.html) in the same manner as `pip` above. This *greatly* simplifies getting started on Windows - this platform defaults to lacking sane developer tools and package management.

After installing ActivePython you may need to restart the terminal/DOS window to make the pypm command available on the command line. Then write: 

     pypm install Django Twisted Pillow South

This installs almost everything you need in one go. You then just need to get GIT. Windows users are recommended to use [GIT for Windows](http://msysgit.github.io/). 

##### Windows Virtual environment 

This works the same as for other operating systems. It may be that Twisted fails to install due to requiring compilation. If so you may need to look into setting up a C compiler like [MinGW](http://sourceforge.net/projects/mingw/files/MSYS/Extension/). If this feels too cumbersome you probably just want to install Twisted from its normal Windows installer as mentioned in the next section.

##### Windows separate install of packages

You can also manually download and install all the Python packages individually. You also need to separately get each package's dependencies as listed above. This is straight forward and just takes a little more time. Most libraries have normal Windows installers: Just download, run them and follow the instructions. In some cases there may not be a clickable installer but instead a `setup.py` file. Just use the Windows command line to `cd` to the downloaded (and unpacked) folder on your hard drive. Enter `python setup.py install` to install it - that's it. 

### Step 1: Obtaining the Server

To download Evennia you need the GIT client to grab a copy of the latest version.

For command-line GIT users, something like this will do the trick (first place yourself in a directory where you want a new folder `evennia` to be created):
 
     git clone https://github.com/evennia/evennia.git     

If you have ssh keys set up in github you might want to use

     git clone git@github.com:evennia/evennia.git

instead. In the future, you do  

     git pull     

from your `evennia/` directory to automatically obtain the latest updates. 

If you use a graphical GIT client, use the equivalent buttons to perform the above operations. 

*Note: Once you actively decide to go ahead with developing your game and/or want to contribute to Evennia itself it is a good idea to read our [recommendations](Version Control) for setting up a sane development environment using Git.* 

### Step 2: Setting up the Server

From within the Evennia `game` directory (`evennia/game/`, if you followed the GIT instructions above) type the following to trigger the automatic creation of an empty `settings.py` file. 

     python manage.py

Your new `settings.py` file will just be an empty template initially. In `evennia/src/settings_default.py` you will find the settings that may be copied/pasted into your `settings.py` to override the defaults. This will be the case if you want to adjust paths or use something other than the default SQLite3 database engine. You *never* want to modify `settings_default.py` directly - as the server is developed, this file will be overwritten with new versions and features. 

If you would like to use something other than the default SQLite3 setup (which works "out of the box"), you'll need to copy the `DATABASE_*` variables from `settings_defaults.py` and paste them to `settings.py`, making your modifications there.

*Note that the settings.py file is in fact a normal python module which imports the default settings. This means that all variables have been set to default values by the time you get to change things. So to customize a particular variable you have to copy&paste it to your settings file - and you have to do so also for variables that depend on that variable (if any), or the dependent variables will remain at the default values.*

Next, enter the following command in a terminal or shell to create the database file (in the case of SQLite3) and populate the database with the tables Evennia needs:

     python manage.py syncdb

You will see a lot of spammy install messages. If all goes well, you're ready to continue to the next step. If not, look at the error messages and double-check your `settings.py` file.

Finally you migrate the database to the current revision (this is using the `South` migration system):

     python manage.py migrate

The migration can take a while and will output even more text. Warnings shown are usually benign and can be ignored. If there is an actual error (so the migration stops prematurely), first and foremost check your installed version of `South` (`django-south`) as well as `Django`.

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

### Optional: A separate installation environment with virtualenv

You can set up a very easy self-contained Evennia install using the [virtualenv](http://pypi.python.org/pypi/virtualenv) program. To use virtualenv the only thing you need pre-installed is Python. If you are unsure of how to install the virtualenv program, just grab the [virtualenv.py](https://raw.github.com/pypa/virtualenv/master/virtualenv.py) file and run it directly in the terminal with `python virtualenv.py`.   

Virtualenv sets aside a folder on your harddrive as a stand-alone Python environment. It should work both on Linux/Unix and Windows. First, install Python as normal, then get virtualenv and install it so you can run it from the command line.

This is an example for storing the virtual environment data in a new folder *mudenv*:

    virtualenv mudenv

Or, if you grabbed `virtualenv.py` and is running it directly:

    python virtualenv.py mudenv 

You now have to activate the virtual environment: 

    # for Linux/Unix:
    source mudenv/bin/activate
    # for Windows:
    <path_to_this_place>mudenv\Scripts\activate.bat

You should usually see `(mudenv)` appear next to your command prompt. Things will not seem to have changed very much, and indeed they haven't - the only difference is that when you install and run python programs under the virtual environment they will install to and look for things in the `mudenv` folder instead of system-centric locations. 

Next we get all the requirements with *pip*, which is included with virtualenv (as long as the virtual environment is active you don't even need to go to the `mudenv` folder for this):

    pip install django twisted south pillow

Alternatively, if you already have Python and have downloaded Evennia, the package comes with a `requirements.txt` file. This can be used with `pip` to install all dependencies to the required versions. This is useful for automated build systems:

     pip install -r requirements.txt 

Note that if you get an error `fatal error: Python.h: No such file or directory` it means the Python headers are not installed. Twisted requires this to build its core components. If so you need to globally install the `python-dev` package under Linux. Under Windows the Python.h is usually a part of the python install but you may instead maybe be required to set up a C compiler like the free [MinGW](http://www.mingw.org/).

These newly installed packages are *only* localized to the virtual environment, they do not affect the normal versions of programs you run in the rest of your system. Use the `deactivate` command to turn off the virtual environment. So you could for example experiment with bleeding-edge, unstable libraries or go back to older versions without having to worry about messing up other things. It's also very easy to uninstall the whole thing in one go - just delete your `mudenv` folder.

You can now refer to **Step 1** above and continue on from there to install Evennia (you need to install GIT separately). You *don't* have to install Evennia to the `mudenv` folder. As long as you have first activated the virtual environment you can store and work wherever you want. 

### Optional: Running under PyPy

Evennia can also be run under [PyPy](http://pypy.org), a fast alternative implementation of standard Python. Evennia under PyPy generally takes longer to start but may run faster once its up (just how much is currently untested so feel free to report your findings). 

You first need to download and install PyPy. See the [PyPy](http://pypy.org) homepage for instructions. This may be the most tricky step depending on your operating system. Read the instructions on the PyPy homepage carefully.  

The easiest way to set up Evennia for running under pypy is to do so in a separate *virtualenv*. First get the virtualenv program as described in the previous section and create your virtual environment like this: 

    virtualenv mudenv --python=/usr/bin/pypy

Replace `/usr/bin/pypy` with the full path to your PyPy binary on your system.

Next you activate the virtual environment as normal. Make sure to install all dependencies within the virtual environment. If `pip` aborts with a message about "dependence is already satisfied", use the `--upgrade` option. This way PyPy-enhanced versions of the dependencies will be installed wherever applicable. 

Download and configure Evennia as usual. Then just start it like this: 

     pypy evennia.py -i start

Inside the game you can do the following (as superuser) to test that PyPy is working: 

     @py import __pypy__

If this works Evennia is running under pypy. If you get an ImportError there was some problem and normal cPython is still being used.  
