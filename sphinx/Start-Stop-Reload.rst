Start Stop Reload
=================

| You control Evennia from your game folder (we refer tot it as
| ``mygame/`` here), using the ``evennia`` program. If the ``evennia``
program
| is not available on the command line you must first install Evennia as
described
| in the `Getting Started`_ page. Below are described the
| various management options.

::

    evennia -h 

Will give you a brief help and

::

    evennia menu

Will give you a menu with options.

Starting Evennia
----------------

| Evennia consists of two components, the Evennia `Server and Portal`_.
| Briefly, the *Server* is what is running
| the mud. It handles all game-specific things but doesn’t care exactly
| how players connect, only that they have. The *Portal* is a gateway to
| which players connect. It knows everything about telnet, ssh,
| webclient protocols etc but very little about the game. Both are
| required for a functioning mud.

::

     evennia start

| The above command automatically starts both Portal and Server at the
| same time, logging to the log files in ``mygame/server/log``.

| During development it is recommended that you log error messages to
| the terminal rather than to a log. This is done with the ``-i``
| (interactive) flag:

::

     evennia -i start 

| This will start the *Server* in interactive mode. The Portal will
| continue to log to its log file. This is normally what you want unless
| you are debugging the Portal.

You can also start the two components one at a time:

::

     evennia start server
     evennia start portal

| Adding ``-i`` to either of these explicit commands will start that
| component in interactive mode.

Reloading
---------

| The act of *reloading* means the *Server* program is shut down and
| then restarted again. With the default commands you initiate a reload
| with the ``@reload`` command from inside the game. Everyone will get a
| message and the game will be briefly paused for all players as the
| server reboots. Since they are connected to the *Portal*, their
| connections are not lost.

| Reloading is as close to a “warm reboot” you can get. It reinitializes
| all code of Evennia, but doesn’t kill “persistent” scripts. It also
| calls ``at_server_reload()`` hooks on all objects so you can save
| eventual temporary properties you want.

| You can also reload the server from outside the game (not available in
| Windows unless you use Python 2.7):

::

     evennia reload

| This is very useful when testing new functionality and getting a
| Syntax Error that causes the Server itself to traceback. A
| terminal-line reload (or even a start) will recover once the bug in
| your code is fixed.

Resetting
---------

| *Resetting* is the equivalent of a “cold reboot” of the Server
| component - it will restart but will behave as if it was fully shut
| down. You initiate a reset using the ``@reset`` command from inside
the
| game. As opposed to a “real” shutdown, no players will be disconnected
| during a reset. A reset will however purge all non-persistent scripts
| and will call ``at_server_shutdown()`` hooks. It can be a good way to
| clean unsafe scripts during development, for example.

A reset is equivalent to

::

     evennia stop server
     evennia start server

Shutting down
-------------

| A full shutdown closes Evennia completely, both Server and Portal. All
| players will be booted and systems saved and turned off cleanly. From
| inside the game you initiate a shutdown with the ``@shutdown``
command.

From command line you do

::

     evennia stop

| You will see messages of both Server and Portal closing down. All
| players will see the shutdown message and then be disconnected.

Django options
--------------

| The ``evennia`` program will also pass-through options used by
| the ``django-admin``. These operate on the database in various ways.

.. code:: bash


     evennia migrate # migrate the database 
     evennia shell   # launch an interactive, django-aware python shell
     evennia dbshell # launch database shell
     

For (many) more options, see `the django-admin docs`_.

Advanced handling of Evennia processes
--------------------------------------

| If you should need to manually manage Evennia’s processors (or view
| them in a task manager program such as Linux’ ``top`` or the more
| advanced ``htop``), you will find the following processes to be
related
| to Evennia:

-  2 x ``runner.py`` - These are two processes started by the
    ``evennia.py`` launcher. The ``runner.py`` watches the Server and
    Portal processes respectively and makes sure to auto-restart one
    or both of them whenever they shut down. The arguments visible to
    this process will be different depending on what arguments you
    start Evennia with (interactive/daemon mode etc).
-  2 x ``twistd ... server.py`` - One of these processes manages
    Evennia’s Server component, the main game. The second process
    (with the same name but different process id) handle’s Evennia’s
    internal web server. You can look at ``game/server.pid`` to
    determine which is the main process of the two.
-  2 x ``twistd ... portal.py`` - One of these processes maintains the
    Portal component and all external-facing protocols. The second
    process (with the same name but a different process id) handles
    the AMP client that communicates data between the Portal and the
    Server. You can look at ``game/portal.pid`` to determine which is
    the main process of two.

Syntax errors during live development
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| During development, you will usually modify code and then reloading
| the server to see your changes. This is done by Evennia re-importing
| your custom modules from disk. Usually bugs in a module will just have
| you see a traceback in the game or in the log or on the command line.
| For some really serious syntax errors though, your module might not
| even be recognized as valid Python and Evennia may fail to restart
| correctly.

| From inside the game you see an image of the Server restarting
| followed by an ever growing list of “…”. If you see this, it means
| the Portal is still running (you are still connected to the game) but
| the Server-component of Evennia failed to restart (that is, it is in a
| shut-down state). Look at the log/command line to see what the problem
| is.

Fix your bug then run

::

    evennia -i start

| Assuming the bug was fixed, this will start the Server manually (while
| not restarting the Portal). In-game you should get a message that the
| Server has successfully restarted.

Recovering from critical shutdowns
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| If your server died unexpectedly it may not have had time to clean up
| after itself correctly. This can happen if you shut down your computer
| with Evennia running or force-killing the process (such as with
| ``killall -9 twistd`` under Linux). What then happens is that two
small
| files that should have been deleted remain behind. These are
| ``mygame/server/server.pid`` and ``mygame/server/portal.pid``.

| You notice this by Evennia telling you that the Server/Portal is
| “already running” despite it clearly does not. Try to stop it
| manually:

::

    evennia stop

| If there is a problem Evennia will tell you it cannot signal the
| system to close and that the pid files are “stale”. Fixing this is
| simple - just delete ``portal.pid`` and ``server.pid`` and start
| the server anew.

Optional: init.d script (Linux (Ubuntu) Only; Advanced)
-------------------------------------------------------

| An init.d script is a useful thing for a few reasons. The script can
| be set to automatically run when your server is started. This means
| that if your server is restarted when you aren’t available, or if you
| don’t realize it was down, your MUD can be started without any input.
| Also, it gives a way to start, stop, and reload your MUD from anywhere
| in the file system; you don’t need to be in the game directory to do
| so.

| This script makes use of a virtual Python environment (virtualenv)
| and a separate evennia `user and usergroup`_.

**Note: This script has only been tested on Ubuntu 14.04. It may
require modification to work on your system, and may not work at all
if you don’t have start-stop-daemon available for your distribution.**

.. code:: bash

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

| What this script is doing is first enabling the virtual environment,
| then it’s using start-stop-daemon to start the server as a particular
| user (evennia) rather than root. The other options are just using the
| standard evennia.py commands.

| Copy this script to ``/etc/init.d/evennia``, and then make sure it’s
owned
| by the root user and is executable.

::

    sudo chown root:root evennia
    sudo chmod 755 evennia

| Once that’s done, you can start Evennia with
``sudo service evennia start``, and make sure it’s running with
``ps aux | grep evennia``.
| Test the other commands to make sure they’re working
(``sudo service evennia stop``, ``sudo service evennia reload``). Once
you’re sure
| everything is fine, you can add this to your startup scripts with
| update-rc.d.

::

    sudo update-rc.d evennia defaults 91

| A priority of 91 means it’s among the last items to startup and among
| the first to shut down when starting and stopping the server. A full
| explanation of
| `update-rc.d`_
| is beyond this guide. For a final test, ``reboot`` your server, and
| when it comes back up, Evennia should start on its own.

.. _Getting Started: Getting-Started.html
.. _Server and Portal: Portal-And-Server.html
.. _the django-admin docs: https://docs.djangoproject.com/en/1.7/ref/django-admin/#usage
.. _user and usergroup: https://www.linode.com/docs/tools-reference/linux-users-and-groups
.. _update-rc.d: http://manpages.ubuntu.com/manpages/hardy/man8/update-rc.d.8.html
