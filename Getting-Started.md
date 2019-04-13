[](Explains-how-to-download,-install-and-start-Evennia-for-the-first-time.)

This will help you download, install and start Evennia for the first time.

> Note: You don't need to make anything visible to the 'net in order to run and test out Evennia. Apart from downloading and updating you don't even need an internet connection until you feel ready to share your game with the world.

- [Quick Start](#quick-start)
- [Requirements](#requirements)
- [Linux Install](#linux-install)
- [Mac Install](#mac-install)
- [Windows Install](#windows-install)
- [Running in Docker](https://github.com/evennia/evennia/wiki/Running-Evennia-in-Docker)
- [Where to Go Next](#where-to-go-next)
- [Troubleshooting](#troubleshooting)
- [Glossary of terms](Glossary)

## Quick Start

For the impatient. If you have trouble with a step, you should jump on to the more detailed instructions for your platform.

1. Install Python, GIT and python-virtualenv. Start a Console/Terminal.
2. `cd` to some place you want to do your development (like a folder `/home/anna/muddev/` on Linux or a folder in your personal user directory on Windows).
3. `git clone https://github.com/evennia/evennia.git`
4. `virtualenv evenv`
5. `source evenv/bin/activate` (Linux, Mac), `evenv\Scripts\activate` (Windows) 
6. `pip install -e evennia`
7. `evennia --init mygame`
8. `cd mygame`
9. `evennia migrate`
10. `evennia start` (make sure to make a  superuser when asked)
Evennia should now be running and you can connect to it by pointing a web browser to `http://localhost:4001` or a MUD telnet client to `localhost:4000` (use `127.0.0.1` if your OS does not recognize `localhost`).

We also release [Docker images](https://github.com/evennia/evennia/wiki/Running-Evennia-in-Docker) based on `master` and `develop` branches.

## Requirements

Any system that supports Python should work. We'll describe how to install everything in the following sections.
- Linux/Unix
- Windows (2000, XP, Vista, Win7, Win8, Win10)
- Mac OSX (>=10.5 recommended)

####
- [Python](http://www.python.org) (v2.7.11+, not supporting v3.x at this time - [progress-report towards py3 is here](https://groups.google.com/forum/#!category-topic/evennia/evennia-news/v9_axyMtfJw)).
  - [Pip](https://pypi.python.org/pypi/pip). Python installer, included with Python 2.7.9+ but can also be installed separately.
  - [virtualenv](http://pypi.python.org/pypi/virtualenv) for making isolated Python environments. Installed with `pip install virtualenv`.
  - Linux/Mac users may need the `gcc` and `python-dev` packages or equivalent.
  - Windows users need [MS Visual C++](http://aka.ms/vcpython27) and [pypiwin32](https://pypi.python.org/pypi/pypiwin32).

- [GIT](http://git-scm.com/) - version control software for getting and updating Evennia itself
  - Mac users can use the [git-osx-installer](http://code.google.com/p/git-osx-installer/) or the [MacPorts version](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac).
- [Twisted](http://twistedmatrix.com) (v18.0+)
  - [ZopeInterface](http://www.zope.org/Products/ZopeInterface) (v3.0+)  - usually included in Twisted packages
  - Windows users need [pypiwin32](https://pypi.python.org/pypi/pypiwin32).
  - Windows users need [MS Visual C++](http://aka.ms/vcpython27).
- [Django](http://www.djangoproject.com) (v1.11, not yet v2.0+), be warned that latest dev version is usually untested with Evennia)
  - [Pillow](http://python-imaging.github.io/) (Python Image Library). This is often distributed with Django. As a backup you can also try the older [PIL](http://www.pythonware.com/products/pil), on which Pillow is based.
    - Rasbian-Linux users also need to install 'libjpeg62-turbo-dev' as missing dependency to build Pillow.


## Linux Install

If you run into any issues during the installation and first start, please check out [Linux Troubleshooting](#linux-troubleshooting). Also, one of our devs made a [Linux install video](https://youtu.be/tjiS2Bx5xb0), check it out!

For Debian-derived systems (like Ubuntu, Mint etc), start a terminal and install the [dependencies](#requirements):

```
sudo apt-get update
sudo apt-get install python python-dev git python-pip python-virtualenv gcc
```

You should make sure to *not* be `root` after this step, running as `root` is a security risk. If your Linux distro defaults to Python3 (check with `python -V`) you need to install Python2.7+ explicitly (Evennia does not support Python3 at this time). Now create a folder where you want to do all your Evennia development:

```
mkdir muddev
cd muddev
```

Next we fetch Evennia itself:

```
git clone https://github.com/evennia/evennia.git
```
A new folder `evennia` will appear containing the Evennia library. This only contains the source code though, it is not *installed* yet. To isolate the Evennia install and its dependencies from the rest of the system, it is good Python practice to install into a _virtualenv_. If you are unsure about what a virtualenv is and why it's useful, see the [Glossary entry on virtualenv](Glossary#virtualenv). 

```
# if your linux defaults to python2:
virtualenv evenv
# if your linux defaults to python3, you must instead point to python2 explicitly:
virtualenv -p /usr/bin/python2.7 evenv
```

A new folder `evenv` will appear (we could have called it anything). This folder will hold a self-contained setup of Python packages without interfering with default Python packages on your system (or the Linux distro lagging behind on Python package versions). Activate the virtualenv:

```
source evenv/bin/activate
```

The text `(evenv)` should appear next to your prompt to show that the virtual environment is active. 

> Remember that you need to activate the virtualenv like this *every time* you start a new terminal to get access to the Python packages (notably the important `evennia` program) we are about to install.

Next, install Evennia into your active virtualenv. Make sure you are standing at the top of your mud directory tree (so you see the `evennia/` and `pydev/` folders) and run

```
pip install -e evennia
```

For more info about `pip`, see the [Glossary entry on pip](Glossary#pip). If install failed with any issues, see [Linux Troubleshooting](#linux-troubleshooting).

Next we'll start our new game, here called "mygame". This will create yet another new folder where you will be creating your new game:

```
evennia --init mygame
```

Your final folder structure should look like this:
```
./muddev
    evenv/
    evennia/
    mygame/
```

You can [configure Evennia](Server-Conf#settings-file) extensively, for example to use a [different database](Choosing-An-SQL-Server). For now we'll just stick to the defaults though.

```
cd mygame
evennia migrate      # (this creates the database)
evennia start        # (create a superuser when asked. Email is optional.)
```

> Note: In many linux distros you may get an error about a missing `zope.interface` module here. The solution for this is found in the [Linux Troubleshooting](#linux-troubleshooting) section. 

> Server logs are found in `mygame/server/logs/`. To easily view server logs live in the terminal, use `evennia -l` (exit the log-view with Ctrl-C).

Your game should now be running! Open a web browser at `http://localhost:4001` or point a telnet client to `localhost:4000` and log in with the user you created. Check out [where to go next](#where-to-go-next).


## Mac Install

The Evennia server is a terminal program. Open the terminal e.g. from *Applications->Utilities->Terminal*. [Here is an introduction to the Mac terminal](http://blog.teamtreehouse.com/introduction-to-the-mac-os-x-command-line) if you are unsure how it works. If you run into any issues during the installation, please check out [Mac Troubleshooting](#mac-troubleshooting).

* Python should already be installed. ([This](http://docs.python-guide.org/en/latest/starting/install/osx/) discusses how you may upgrade it). Remember that you need Python2.7.x, not Python3+!
* GIT can be obtained with [git-osx-installer](http://code.google.com/p/git-osx-installer/) or via MacPorts [as described here](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac).
* If your Python version is lower than 2.7.9 you will need to install `pip` manually with `sudo easy_install pip`.
* Fetch virtualenv with `pip install virtualenv`.
* If you run into issues with installing `Twisted` later you may need to install gcc and the python headers.

After this point you should not need `sudo` or any higher privileges to install anything. 

Now create a folder where you want to do all your Evennia development:

```
mkdir muddev
cd muddev
```

Next we fetch Evennia itself:

```
git clone https://github.com/evennia/evennia.git
```

A new folder `evennia` will appear containing the Evennia library. This only contains the source code though, it is not *installed* yet. To isolate the Evennia install and its dependencies from the rest of the system, it is good Python practice to install into a _virtualenv_. If you are unsure about what a virtualenv is and why it's useful, see the [Glossary entry on virtualenv](Glossary#virtualenv). 

```
# if your mac defaults to python2:
virtualenv evenv
# if your mac defaults to python3 you need to specify the python2 binary explicitly:
virtualenv -p /path/to/your/python2.7 evenv
```

A new folder `evenv` will appear (we could have called it anything). This folder will hold a self-contained setup of Python packages without interfering with default Python packages on your system. Activate the virtualenv:

```
source evenv/bin/activate
```

The text `(evenv)` should appear next to your prompt to show the virtual environment is active. 

> Remember that you need to activate the virtualenv like this *every time* you start a new terminal to get access to the Python packages (notably the important `evennia` program) we are about to install.

Next, install Evennia into your active virtualenv. Make sure you are standing at the top of your mud directory tree (so you see the `evennia/` and `pydev/` folders) and run

```
pip install --upgrade pip   # old pip versions may be an issue on mac
pip install -e evennia
```

For more info about `pip`, see the [Glossary entry on pip](Glossary#pip). If install failed with any issues, see [Mac Troubleshooting](#mac-troubleshooting).

Next we'll start our new game. We'll call it "mygame" here. This creates a new folder where you will be creating your new game:

```
evennia --init mygame
```

Your final folder structure should look like this:

```
./muddev
    evenv/
    evennia/
    mygame/
```

You can [configure Evennia](Server-Conf#settings-file) extensively, for example to use a [different database](Choosing-An-SQL-Server). We'll go with the defaults here.

```
cd mygame
evennia migrate  # (this creates the database)
evennia start    # (create a superuser when asked. Email is optional.)
```

> Server logs are found in `mygame/server/logs/`. To easily view server logs live in the terminal, use `evennia -l` (exit the log-view with Ctrl-C).

Your game should now be running! Open a web browser at `http://localhost:4001` or point a telnet client to `localhost:4000` and log in with the user you created. Check out [where to go next](#where-to-go-next).


## Windows Install

If you run into any issues during the installation, please check out [Windows Troubleshooting](#windows-troubleshooting).

The Evennia server itself is a command line program. In the Windows launch menu, start *All Programs -> Accessories -> command prompt* and you will get the Windows command line interface. Here is [one of many tutorials on using the Windows command line](http://www.bleepingcomputer.com/tutorials/windows-command-prompt-introduction/) if you are unfamiliar with it.

* Install Python [from the Python homepage](https://www.python.org/downloads/windows/). You will need to be a Windows Administrator to install packages. You want Python version 2.7+ (Evennia does not support Python3), ideally 2.7.9 or later. You should usually get the 64bit-version if your system supports it. **When installing, make sure to check-mark *all* install options, especially the one about making Python available on the path (you may have to scroll to see it)**. This allows you to just write `python` in any console without first finding where the `python` program actually sits on your hard drive.
* You need to also get [GIT](http://git-scm.com/downloads) and install it. You can use the default install options but when you get asked to "Adjust your PATH environment", you should select the second option "Use Git from the Windows Command Prompt", which gives you more freedom as to where you can use the program.
* Finally you should install the [Microsoft Visual C++ compiler for Python](http:aka.ms/vcpython27) as well as the [pypiwin32](https://pypi.python.org/pypi/pypiwin32) python headers.

You can install Evennia wherever you want. `cd` to that location and create a new folder for all your Evennia development (let's call it `muddev`).

```
mkdir muddev
cd muddev
```

> Hint: If `cd` isn't working you can use `pushd` instead to force the directory change.

Next we fetch Evennia itself:

```
git clone https://github.com/evennia/evennia.git
```

A new folder `evennia` will appear containing the Evennia library. This only contains the source code though, it is not *installed* yet. To isolate the Evennia install and its dependencies from the rest of the system, it is good Python practice to install into a _virtualenv_. If you are unsure about what a virtualenv is and why it's useful, see the [Glossary entry on virtualenv](Glossary#virtualenv). 

```
pip install virtualenv

# if your setup defaults to Python2.x (most likely)
virtualenv evenv

# if your setup defaults to Python3, specify path to python2 exe explicitly
virtualenv -p C:\Python27\python.exe evenv

```
A new folder `evenv` will appear (we could have called it anything). This folder will hold a self-contained setup of Python packages without interfering with default Python packages on your system. Activate the virtualenv:
```

# If you are using a standard command prompt, you can use the following
evenv/scripts/activate.bat
# If you are using a PS Shell, Git Bash, or other, you can use the following
.\evenv\scripts\activate

```
The text `(evenv)` should appear next to your prompt to show the virtual environment is active. 

> Remember that you need to activate the virtualenv like this *every time* you start a new console window if you want to get access to the Python packages (notably the important `evennia` program) we are about to install.

Next, install Evennia into your active virtualenv. Make sure you are standing at the top of your mud directory tree (so you see the `evennia` and `pydev` folders when you use the `dir` command) and run

```
pip install -e evennia
```
For more info about `pip`, see the [Glossary entry on pip](Glossary#pip). If the install failed with any issues, see [Windows Troubleshooting](#windows-troubleshooting). Next we'll start our new game, we'll call it "mygame" here. This creates a new folder where you will be creating your new game:

```
evennia --init mygame
```

Your final folder structure should look like this:

```
path\to\muddev
    evenv\
    evennia\
    mygame\
```

You can [configure Evennia](Server-Conf#settings-file) extensively, for example to use a [different database](Choosing-An-SQL-Server). We'll go with the defaults here.

```
cd mygame
evennia migrate    # (this creates the database)
evennia start      # (create a superuser when asked. Email is optional.)
```

> Server logs are found in `mygame/server/logs/`. To easily view server logs live in the terminal, use `evennia -l` (exit the log-view with Ctrl-C).

Your game should now be running! Open a web browser at `http://localhost:4001` or point a telnet client to `localhost:4000` and log in with the user you created. Check out [where to go next](#where-to-go-next).


## Where to Go Next

Welcome to Evennia! Your new game is fully functioning, but empty. If you just logged in, stand in the `Limbo` room and run

    @batchcommand tutorial_world.build

to build [Evennia's tutorial world](Tutorial-World-Introduction) - it's a small solo quest to explore. Only run the instructed `@batchcommand` once. You'll get a lot of text scrolling by as the tutorial is built. Once done, the `tutorial` exit will have appeared out of Limbo - just write `tutorial` to enter it.

Once you get back to `Limbo` from the tutorial (if you get stuck in the tutorial quest you can do `@tel #2` to jump to Limbo), a good idea is to learn how to [start, stop and reload](Start-Stop-Reload) the Evennia server. You may also want to familiarize yourself with some [commonly used terms in our Glossary](Glossary). After that, why not experiment with [creating some new items and build some new rooms](https://github.com/evennia/evennia/wiki/Building-Quickstart) out from Limbo.

From here on, you could move on to do one of our [introductory tutorials](Tutorials) or simply dive headlong into Evennia's comprehensive [manual](https://github.com/evennia/evennia/wiki). While Evennia has no major game systems out of the box, we do supply a range of optional *contribs* that you can use or borrow from. They range from dice rolling and alternative color schemes to barter and combat systems. You can find the [growing list of contribs here](https://github.com/evennia/evennia/blob/master/evennia/contrib/README.md).

If you have any questions, you can always ask in [the developer chat](http://webchat.freenode.net/?channels=evennia&uio=MT1mYWxzZSY5PXRydWUmMTE9MTk1JjEyPXRydWUbb) `#evennia` on `irc.freenode.net` or by posting to the [Evennia forums](https://groups.google.com/forum/#%21forum/evennia). You can also join the [Discord Server](https://discord.gg/NecFePw).

Finally, if you are itching to help out or support Evennia (awesome!) have an issue to report or a feature to request, [see here](how-to-get-and-give-help).

Enjoy your stay!


## Troubleshooting

If you have issues with installing or starting Evennia for the first time, check the section for your operating system below. If you have an issue not covered here, [please report it](https://github.com/evennia/evennia/issues) so it can be fixed or a workaround found!

Remember, the server logs are in `mygame/server/logs/`. To easily view server logs in the terminal,
you can run `evennia -l`, or (in the future) start the server with `evennia start -l`.

### Linux Troubleshooting

- If you get an error when installing Evennia (especially with lines mentioning failing to include `Python.h`) then try `sudo apt-get install python-setuptools`. Once installed, run `pip install -e evennia` again.
- Under some not-updated Linux distributions you may run into errors with a too-old `setuptools` or missing `functools`. If so, update your environment with `pip install --upgrade pip wheel setuptools`. Then try `pip install evennia` again.
- A common error on Ubuntu 16 and others is that you can't start the server but get an error saying "*Twisted requires zope.interface 3.6.0 or later: no module named zope.interface.*". This happens even though a much later version of `zope.interface` is clearly installed in the virtualenv (as verified with `pip list`). This appears to be due to a bug in the zope installer; it fails to install an empty `__init__.py` file. To fix this, issue the following command: `touch evenv/local/lib/python2.7/site-packages/zope/__init__.py`. That creates the file and things should then work correctly henceforth.
    - If creating a blank file doesn't fix the error, you can copy the `__init__.py` file from the `zope/interfaces` folder to the top `zope` folder, overwriting as necessary.
- One user reported a rare issue on Ubuntu 16 is an install error on installing Twisted; `Command "python setup.py egg_info" failed with error code 1 in /tmp/pip-build-vnIFTg/twisted/` with errors like `distutils.errors.DistutilsError: Could not find suitable distribution for Requirement.parse('incremental>=16.10.1')`. This appears possible to solve by simply updating Ubuntu with `sudo apt-get update && sudo apt-get dist-upgrade`.
- Users of Fedora (notably Fedora 24) has reported a `gcc` error saying the directory `/usr/lib/rpm/redhat/redhat-hardened-cc1` is missing, despite `gcc` itself being installed. [The confirmed work-around](https://gist.github.com/yograterol/99c8e123afecc828cb8c) seems to be to install the `redhat-rpm-config` package with e.g. `sudo dnf install redhat-rpm-config`.
- If you close the terminal window that Evennia is running in, when you reload the server Evennia will crash. To avoid this, use a package like screen or tmux.

### Mac Troubleshooting

- Mac users have reported a critical `MemoryError` when trying to start Evennia on Mac with a Python version below `2.7.12`. If you get this error, update to the latest XCode and Python 2 version. 
- Some mac users have reported not being able to connect to `localhost` (i.e. your own computer). If so, try to connect to `127.0.0.1` instead, which is the same thing. Use port 4000 from mud clients and port 4001 from the web browser as usual.

### Windows Troubleshooting

- If you installed Python but the `python` command is not available (even in a new console), then you might have missed installing Python on the path. In the Windows Python installer you get a list of options for what to install. Most or all options are pre-checked except this one, and you may even have to scroll down to see it. Reinstall Python and make sure it's checked.
- If your MUD client cannot connect to `localhost:4000`, try the equivalent `127.0.0.1:4000` instead. Some MUD clients on Windows does not appear to understand the alias `localhost`.
- If you run `virtualenv evenv` and get a `'virtualenv' is not recognized as an internal or external command,
operable program or batch file.` error, you can `mkdir evenv` then `python -m virtualenv .` as a workaround.
- If you are using an older version of Twisted than 16.x or if you are using an older version of Evennia with the latest version of Twisted you may get an error at startup. The error is due to the Twisted executable changing names on Windows from `twistd.py` to `twistd.exe`. Easiest is to upgrade Evennia with `pip install --upgrade -e evennia`. If you don't want that you can instead edit `evennia\evennia\server\twistd.bat`. This is a file containing a single line of text. Change the single occurrence of `twistd.py` to instead read `twistd.exe`. Save. Evennia should now start correctly.
- Some Windows users get an error installing the Twisted 'wheel'. A wheel is a pre-compiled binary package for Python. A common reason for this error is that you are using a 32-bit version of Python, but Twisted has not yet uploaded the latest 32-bit wheel. Easiest way to fix this is to install a slightly older Twisted version. So if, say, version `16.1` failed, install `16.0` manually with `pip install twisted==16.0`. Alternatively you could try to get a 64-bit version of Python (uninstall the 32bit one). If so, you must then `deactivate` the virtualenv, delete the `evenv` folder and recreate it anew (it will then use the new Python executable).
- If your server won't start, with no error messages (and indeed no log files at all when starting from scratch), try to start with `evennia ipstart` instead. If you then see an error about `system cannot find the path specified`, it may be that the file `evennia/evennia/server/twistd.bat` has the wrong path to the `twistd` executable. This file is auto-generated, so try to delete it and then run `evennia start` to rebuild it and see if it works. If it still doesn't work you need to open it in a text editor like Notepad. It's just one line containing within quotes the path to the `twistd.exe` executable as determined by Evennia. If you installed Twisted in a non-standard location this might be wrong and you should update the line to the real location. 
