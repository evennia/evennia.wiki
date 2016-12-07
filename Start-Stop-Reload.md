[](How to control the Server and Portal process from the terminal and inside the game.)

You control Evennia from your game folder (we refer to it as `mygame/` here), using the `evennia` program. If the `evennia` program is not available on the command line you must first install Evennia as described in the [Getting Started](Getting Started) page. Below are described the various management options. Run

    evennia -h 

to give you a brief help and 

    evennia menu

to give you a menu with options. 


## Starting Evennia

Evennia consists of two components, the Evennia [Server and Portal](Portal And Server).  Briefly, the  *Server* is what is running the mud. It handles all game-specific things but doesn't care exactly how players connect, only that they have. The *Portal* is a gateway to which players connect. It knows everything about telnet, ssh, webclient protocols etc but very little about the game. Both are required for a functioning mud.

     evennia start

The above command automatically starts both Portal and Server at the same time. The Server will log to the terminal (`stdout`), while the Portal will log to its log file in `mygame/server/log`. This is the most useful mode for development since you see logged errors directly in the terminal.

You can also start the two components one at a time:

     evennia start server
     evennia start portal

You can also start the server in *interactive mode* with the `-i` flag:

     evennia -i start 

This will start Evennia as a foreground process. You can then stop it completely with `Ctrl-C`. 

## Reloading

The act of *reloading* means the *Server* program is shut down and then restarted again. With the default commands you initiate a reload with the `@reload` command from inside the game. Everyone will get a message and the game will be briefly paused for all players as the server reboots. Since they are connected to the *Portal*, their connections are not lost.

Reloading is as close to a "warm reboot" you can get. It reinitializes all code of Evennia, but doesn't kill "persistent" scripts. It also calls `at_server_reload()` hooks on all objects so you can save eventual temporary properties you want. 

You can also reload the server from outside the game:

     evennia reload

This is very useful if you are testing new functionality and introduce some critical error that makes it impossible for Evennia to load your module. If the module in question is, for example, describing your in-game Character, this may mean that you can't enter commands in-game anymore. A terminal-line `evennia reload` (or `evennia start` if the server itself couldn't recover from the error) will get everything going again once the bug in your code is fixed.

> External reloading from the command line is not supported on the Windows platform. This is due to limitations in Windows signal handling. To reload the server on Windows, use `@reload` from in-game. You can also use `evennia stop && evennia start` for a cold restart. A cold restart will kick everyone but may be necessary if you introduced a syntax error causing the in-game `@reload` command to not be possible to load.  

## Resetting

*Resetting* is the equivalent of a "cold reboot" of the Server component - it will restart but will behave as if it was fully shut down. You initiate a reset using the `@reset` command from inside the game. As opposed to a "real" shutdown, no players will be disconnected during a reset. A reset will however purge all non-persistent scripts and will call `at_server_shutdown()` hooks. It can be a good way to clean unsafe scripts during development, for example. 

A reset is equivalent to

     evennia stop server
     evennia start server

## Shutting down

A full shutdown closes Evennia completely, both Server and Portal. All players will be booted and systems saved and turned off cleanly. From inside the game you initiate a shutdown with the `@shutdown` command. 

From command line you do 

     evennia stop

You will see messages of both Server and Portal closing down. All players will see the shutdown message and then be disconnected. The same effect happens if you press `Ctrl+C` while the server runs in interactive mode. 

> If you run Windows you will be asked "Terminate batch job (Y/N)?" multiple times in a row. This is an annoying practice of Windows console that can't be turned off. Instead of entering `Y` over and over you can press `Ctrl+C` once to bypass the questions. There are supposedly third-party replacements for the Windows Console that allows to turn this off, report your findings!

## Django options

The `evennia` program will also pass-through options used by the `django-admin`. These operate on the database in various ways. 

```bash

 evennia migrate # migrate the database 
 evennia shell   # launch an interactive, django-aware python shell
 evennia dbshell # launch database shell
 
```

For (many) more options, see [the django-admin docs](https://docs.djangoproject.com/en/1.7/ref/django-admin/#usage).

## Advanced handling of Evennia processes

If you should need to manually manage Evennia's processors (or view them in a task manager program such as Linux' `top` or the more advanced `htop`), you will find the following processes to be related to Evennia:

* 2 x `runner.py` - These are two processes started by the `evennia.py` launcher. These `runner.py` instances watches the Server and Portal processes respectively and makes sure to auto-restart one or both of them whenever they shut down. The arguments visible to this process will be different depending on what arguments you start Evennia with (interactive/daemon mode etc). 
* 2 x `twistd ... server.py` - One of these processes manages Evennia's Server component, the main game. The second process (with the same name but different process id) handle's Evennia's internal web server. You can look at `mygame/server/server.pid` to determine which is the main process of the two.  
* 2 x `twistd ... portal.py` - One of these processes maintains the Portal component and all external-facing protocols. The second process (with the same name but a different process id) handles the AMP client that communicates data between the Portal and the Server. You can look at `mygame/server/portal.pid` to determine which is the main process of two. 

### Syntax errors during live development 

During development, you will usually modify code and then reloading the server to see your changes. This is done by Evennia re-importing your custom modules from disk. Usually bugs in a module will just have you see a traceback in the game or in the log or on the command line.  For some really serious syntax errors though, your module might not even be recognized as valid Python. Evennia may then fail to restart correctly. 

From inside the game you see a text about the Server restarting followed by an ever growing list of "...". Usually this only lasts a very short time (up to a few seconds). If it seems to go on, it means the Portal is still running (you are still connected to the game) but the Server-component of Evennia failed to restart (that is, it remains in a shut-down state). Look at your log files or terminal to see what the problem is - you will usually see a clear traceback showing what went wrong. 

Fix your bug then run 

    evennia start

Assuming the bug was fixed, this will start the Server manually (while not restarting the Portal). In-game you should now get the message that the Server has successfully restarted. 

### Recovering from critical shutdowns

If your server died unexpectedly it may not have had time to clean up after itself correctly. This can happen if you shut down your computer with Evennia running or force-killed the process (such as with `killall -9 twistd` under Linux). What then happens is that two small files that should have been deleted remain behind. These are `mygame/server/server.pid` and `mygame/server/portal.pid`. 

You notice this by Evennia telling you that the Server/Portal is "already running" despite it clearly does not. First try to stop it manually: 

    evennia stop

If there is a problem Evennia will tell you it cannot signal the system to close and that the pid files are "stale". Fixing this is simple - just delete `portal.pid` and/or `server.pid` and start anew.

## Optional: GNU Screen script

_This is considered an advanced section._

When running Evennia on a remote server you may want to disconnect from the server while keeping Evennia running. The problem with disconnecting from the terminal you started Evennia in is that you may find that your `@reload` command no longer works - Evennia will shut down and won't come back up again. The reason for this is, briefly, that besides the Portal and Server, a third program starts, called the *runner*. All this does is to monitor the Server for if it shuts down - and if it does in a particular way it restarts it. This is why `@restart` (or `evennia reload`) works. If you kill the terminal though, you will kill the little runner program so it cannot catch the reload. 

Enter [Gnu Screen](https://en.wikipedia.org/wiki/GNU_Screen). Screen is a standard Linux/Unix program for managing terminal sessions. If you control the server you can install it (on Debian derivatives) with `apt-get install screen`. Most remote server solutions will offer screen by default or you should easily be able to request it be installed. Screen allows you to disconnect from a terminal and instead of killing it, just keep it running in the background. You can later "attach" to it again and continue where you were. 

First, make sure that you can start Evennia manually. Next copy the following code to a new text file named `start_evennia.sh`.

```bash
# /bin/bash 
#------------------------------------------------------------
#
# GNU Screen startup script
#
# This script is meant for auto-starting Evennia on a Linux server
# with the standard GNU Screen program installed. Evennia will be
# launched inside a detached Screen session, you can then connect
# to with screen -r <gamename>. This will make sure that the 
# runner reload process is not killed when logging out of the server.
#
# Make sure Evennia can be started manually before using this,
# then change the GAMENAME, VIRTUALENV and GAMEDIR vars below
# to match your game.
# 
#------------------------------------------------------------

# Change to fit your game

GAMENAME="YourGameName"
VIRTUALENV="/full/path/to/your/python/virtual/env"
GAMEDIR="/full/path/to/your/game/dir"

#------------------------------------------------------------

# start GNU Screen then run it with this same script, making sure to
# not start Screen on the second call (the stuff on the later lines
# will then be fed to the Script session)
if [ -z "$STY" ]; then exec screen -d -m -S $"GAMENAME" /bin/bash "$0"; fi

# We start Evennia inside the GNU Screen session
source $"VIRTUALENV"/bin/activate
cd $"GAMEDIR"
evennia start 

# We have to do this final call to make sure Screen 
# doesn't exit at the end of this script
exec sh
``` 

Make sure to read it and change the strings for `GAMENAME`, `VIRTUALENV` and `GAMEDIR` to the ones relevant for your game. Note that you *cannot* add extra spaces around the `=` in a bash script. To use, make the script executable (you only need to do this once) with 

    chmod u+x start_evennia.sh

Then call the script with

    ./start_evennia.sh

Nothing will seem to be happening since Screen is started in the background. 

    screen -ls
 
You will get back something like `32615.gamename	(12/07/2016 10:57:26 PM)	(Detached)` where `gamename` is what you named your game. The session is currently "detached" which means it's running quietly in the background. To reconnect to it, do

    screen -r gamename

Boom - you have now connected to the Session and should see the server output from Evennia. Even if you close this terminal and logs off, this session will just become detached and keep running. You can reconnect in the same way next time you log on.

Screen has a lot of other functionality, and you are wise to learn it if you are working on a remote server. There are plenty of tutorials and info online. Press `Ctrl-a ?` for a list of keyboard shortcut (all must start with `Ctrl-a` by default).

## Optional: init.d script

_This is considered an advanced section._ 

> Note: This script has only been tested on Ubuntu 14.04. It may require modification to work on your system, and may not work at all if you don't have start-stop-daemon available for your distribution.

An init.d script is a useful thing for a few reasons. The script can be set to automatically run when your server is started. This means that if your server is restarted when you aren't available, or if you don't realize it was down, your MUD can be started without any input.  Also, it gives a way to start, stop, and reload your MUD from anywhere in the file system; you don't need to be in the mygame directory to do so.

This script makes use of a virtual Python environment (virtualenv) and a separate evennia [user and usergroup](https://www.linode.com/docs/tools-reference/linux-users-and-groups) that you need to set up yourself beforehand.

```bash
#!/bin/sh

DIR="/path/to/evennia/mygame"
APP="evennia"
VIRTUALENV="/path/to/virtualenv"

. $VIRTUALENV/bin/activate

case $1 in
        start)
                echo "Starting Evennia"
                start-stop-daemon --start --chuid "evennia:evennia" --chdir $DIR --exec $APP start &
        ;;
        stop)
                cd $DIR
                $APP stop
        ;;
        reload | restart)
                cd $DIR
                $APP reload
        ;;
        *)
        # Refuse to do other commands
        echo "Usage: /etc/init.d/evennia {start|stop|restart|reload}"
        exit 1
        ;;
esac

exit 0
```

You need to modify the above script with the paths used on your system. The script first enables the virtual environment. It the then uses `start-stop-daemon` to start the server as a particular user (evennia) rather than root. The other options are just using the standard evennia.py commands.

Move the script into your system as a file `/etc/init.d/evennia`, and then make sure it's owned by the root user and is executable.

    sudo chown root:root evennia
    sudo chmod 755 evennia

Once that's done, you can start Evennia with `sudo service evennia start`, and make sure it's running with `ps aux | grep evennia`.  Test the other commands to make sure they're working (`sudo service evennia stop`, `sudo service evennia reload`). Once you're sure everything is fine, you can add this to your startup scripts with update-rc.d.

    sudo update-rc.d evennia defaults 91

A priority of `91` means Evennia will be among the last items to start up and among the first to shut down when the computer reboots (see [update-rc.d](http://manpages.ubuntu.com/manpages/hardy/man8/update-rc.d.8.html) for more explanations). For a final test, reboot your computer. When it comes back up, Evennia should start on its own.

## Optional: Start script with rebuilt virtualenv

If you have trouble with errors about not finding Evennia in your start script, some users have found that it helps to rebuld the virtualenv inside the script. Here is a stand-alone start script that also recreates the virtualenv:

```bash
#!/bin/sh

cd /home/user/mud
virtualenv pyenv
cd /home/user/mud
source pyenv/bin/activate
cd /home/user/mud/mygame
evennia start
```