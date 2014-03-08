[](How to control the Server and Portal process from the terminal and inside the game.)

<wiki:toc max_depth="3" />

You control Evennia from `game/` using the `evennia.py` program. Below are described the various management options. You can also start the program without any arguments or use the *menu* option to get a multiple-choice menu instead. 

     python evennia.py menu

## Starting Evennia

Evennia consists of two components, the Evennia [Server and Portal](Portal And Server). Briefly, the  *Server* is what is running the mud. It handles all game-specific things but doesn't care exactly how players connect, only that they have. The *Portal* is a gateway to which players connect. It knows everything about telnet, ssh, webclient protocols etc but very little about the game. Both are required for a functioning mud.

     python evennia.py start

The above command automatically starts both Portal and Server at the same time, logging to the log files in `game/log`.

If you rather see error messages etc directly in the terminal (useful for quickly debugging your code), you use the `-i` (interactive) flag:

     python evennia.py -i start 

This will start the *Server* in interactive mode. The Portal will continue to log to its log file. This is normally what you want unless you are debugging the Portal. 

You can also start the two components one at a time. 

     python evennia.py start server
     python evennia.py start portal

Adding `-i` to either of these explicit commands will start that component in interactive mode so it logs to the terminal rather than to log file.

## Reloading

The act of *reloading* means the *Server* program is shut down and then restarted again. With the default commands you initiate a reload with the `@reload` command from inside the game. Everyone will get a message and the game will be briefly paused for all players as the server reboots. Since they are connected to the *Portal*, their connections are not lost.

Reloading is as close to a "warm reboot" you can get. It reinitializes all code of Evennia, but doesn't kill "persistent" scripts. It also calls `at_server_reload()` hooks on all objects so you can save eventual temporary properties you want. 

You can also reload the server from outside the game (not available in Windows unless you use Python 2.7):

     python evennia.py reload

This is very useful when testing new functionality and getting a Syntax Error that causes the Server itself to traceback. A terminal-line reload (or even a start) will recover once the bug in your code is fixed.

## Resetting

*Resetting* is the equivalent of a "cold reboot" of the Server component - it will restart but will behave as if it was fully shut down. You initiate a reset using the `@reset` command from inside the game. As opposed to a "real" shutdown, no players will be disconnected during a reset. A reset will however purge all non-persistent scripts and will call `at_server_shutdown()` hooks. It can be a good way to clean unsafe scripts during development, for example. 

A reset is equivalent to

     python evennia.py stop server
     python evennia.py start server

## Shutting down

A full shutdown closes Evennia completely, both Server and Portal. All players will be booted and systems saved and turned off cleanly. From inside the game you initiate a shutdown with the `@shutdown` command. 

From command line you do 

     python.py evennia.py stop

You will see messages of both Server and Portal closing down. All players will see the shutdown message and then be disconnected. 
