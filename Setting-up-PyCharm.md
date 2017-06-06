# Directions for setting up PyCharm with Evennia on Windows

1. Install Evennia on your local machine IAW [[Getting Started]].
1. If you're new to PyCharm, loading your project is as easy as selecting the Open option when PyCharm starts, and browsing to your project's folder.

If you want to be able to examine evennia's code or the scripts inside your virtualenv, you'll need to add them.
1. Go to File > Open...
1. Select the folder (i.e. the evennia root)
1. Select "Open in current window" and "Add to currently opened projects"

## Setting up the project interpreter
It's a good idea to do this before attempting anything below. This page assumes your project is already configured in PyCharm.

1. Go to File > Settings... > Project: \<mygame\> > Project Interpreter
1. Click the Gear symbol > Add local
1. Navigate to your pyenv/scripts directory, and select Python.exe

Enjoy seeing all your imports checked properly, setting breakpoints, and live variable watching!

## Attaching PyCharm debugger to Evennia
1. Launch Evennia in your preferred way
1. Open your project in PyCharm
1. Go to Run > Attach to Local Process...
1. Pick the twistd process with the server.py parameter (Example: twistd.exe --nodaemon --logfile=\<mygame\>\server\logs\server.log --python=\<evennia repo\>\evennia\server\server.py)

Of course you can attach to the portal process as well.  If you want to debug the Evennia launcher or runner for some reason (or just learn how they work!), see Run Configuration below.

> NOTE: Whenever you reload Evennia, or restart it, you will have to detach then reattach the process.

## Setting up an Evennia run configuration
This allows you to launch Evennia from inside PyCharm. Besides convenience, it also allows suspending and debugging evennia_launcher or evennia_runner at points earlier than you could by running them externally and attaching. In fact by the time the server and/or portal are running the launcher will have exited already.

1. Go to Run > Edit Configutations...
1. Click the plus to add a new configuration and choose Python
1. Add the script: \<yourrepo\>\pyenv\Scripts\evennia_launcher.py (substitute your virtualenv if it's not named pyenv)
1. Set script parameters to: start -i (-i enables console logging)
1. Ensure the chosen interpreter is from your virtualenv
1. Set Working directory to the location of your *game* repro; not pyenv or evennia
1. You can refer to PyCharm documentation for general info, but you'll want to set at least a name like: MyMUD start

Now set up a stop configuration by following the same steps as above, but set your Script parameters to: stop.

A dropdown box holding your new configurations should appear next to your PyCharm run button.  Select MyMUD start and press the debug icon to begin debugging.  Depending on how far you let the program run, you may need to run your "MyMUD stop" config to actually stop the server, before you'll be able start it again.
