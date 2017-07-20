# Prerequisites and Warnings
There is no guarantee this tutorial won't cause your device harm - You will be installing an app from the Play Store, and of course, these apps are vetted, but you will be running a full server on your phone. In some unknown way, Evennia may be vulnerable, or one of the libraries Evennia uses may have a flaw that allows an attacker access to your files.

Having said that, this is very unlikely and applies on any platform as well.
This tutorial does not require a rooted device - the app we will be using installs a "full" version of linux.

***
## First Steps
The first thing to do is install a terminal emulator that allows a "full" version of linux to be run.
Android actually is essentially running on top of linux, and with a rooted phone, you may be able to skip this step.

As we presumably do not have root, we will install [Termux](https://play.google.com/store/apps/details?id=com.termux&hl=en).
Termux provides a base installation of linux essentials, including apt and Python, and makes them available under a writeable directory. By default, Android doesn't give you permissions to the root folder, so Termux pretends its own installation directory is the root directory.

***
## Set Up Termux and build-essentials
Termux will set up a base system for us on first launch, but we will need to install some prerequisites for Evennia.

Commands you should run in Termux will look like this:

```
$ cat file.txt
```
The $ symbol is your prompt - do not include it when running commands.

### Prerequisites

To install some of the libraries Evennia requires, namely Pillow and Twisted, we have to first install some packages they depend on. In Termux, run the following commands:
```
$ pkg update
$ pkg install -y clang git
```

### Python and Virtualenv
Termux ships with Python 3, and we need Python 2 for Evennia. To install Python 2, run the following:

```
$ pkg install python2 python2-dev -y
```

This will install Python 2 and pip.

Next, we need to install virtualenv.
```
$ pip2 install virtualenv
```

### Directory Setup
Before we continue installing prerequisites, let's start setting up our project folders.

```
$ mkdir projects && cd projects
$ mkdir mud_dev && cd mud_dev
```

Next, let's set up our virtualenv. This keeps the python packages we install separate from the system versions.

```
$ virtualenv pyenv
```

This will create a new folder, called pyenv, containing the new python executable.
Next, let's activate our new virtualenv. Every time you want to work on Evennia, you need to run the following command.

```
$ source pyenv/bin/activate
```

Your prompt will change to look like this:
```
(pyenv) $ 
```

### Installing Evennia

Now that we have everything in place, we're ready to download and install Evennia.
Make sure you're in the right directory first:
```
(pyenv) $ cd ~/projects/mud_dev
```
If you haven't changed directories, this step is, of course, optional.

Next, we'll download Evennia's source and install it
```
(pyenv) $ git clone https://github.com/evennia/evennia.git
(pyenv) $ pip install -e evennia
```
This step will possibly take quite a while - it's downloading Evennia and then installing it, building all of the requirements for Evennia to run. If you run into trouble on this step, please see [Troubleshooting](#troubleshooting).

### Final Steps
At this point, Evennia is installed. The original Evennia install directions will suffice, but they are repeated here for clarity.

We'll start a new game:
```
(pyenv) $ evennia --init mygame
(pyenv) $ ls
evennia mygame pyenv
```

Next, we'll start your game for the first time!
```
(pyenv) $ cd mygame
(pyenv) $ evennia migrate
(pyenv) $ evennia start
```
Your game should now be running! Open a web browser at http://localhost:8000 or point a telnet client to localhost:4000 and log in with the user you created.

## Running Evennia
When you wish to run Evennia, make sure you've activated your virtualenv first, and that you're in your game's directory. Then you can run evennia start as normal.
```
$ cd ~/projects/mud_dev && source pyenv/bin/activate
(pyenv) $ cd mygame
(pyenv) $ evennia start
```

You may wish to look at the [Linux Instructions](https://github.com/evennia/evennia/wiki/Getting-Started#linux-install) for more.

## Caveats

- Android's os module doesn't support certain functions - in particular getloadavg. Thusly, running the command @server in-game will throw an exception. So far, there is no fix for this problem.
- As you might expect, performance is not amazing.
- Android is fairly aggressive about memory handling, and you may find that your server process is killed if your phone is heavily taxed. Termux seems to keep a notification up to discourage this.

## Troubleshooting
As time goes by and errors are reported, this section will be added to.

Some steps to try anyway:
* Make sure your packages are up-to-date, try running `pkg update && pkg upgrade -y`
* Make sure you've installed the clang package. If not, try `pkg install clang -y`
* Make sure you're in the right directory. `cd ~/projects/mud_dev/`
* Make sure you've sourced your virtualenv. After running the command above, type `source pyenv/bin/activate`
