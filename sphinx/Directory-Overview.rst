Directory Overview
==================

Evennia library layout:
-----------------------

-  evennia
-  `**init**.py`_ - The “flat API” of Evennia resides here.
-  `commands/`_ - The command parser and handler.

   -  commands/default/ - Holds the default commands.

-  `comms/`_ - Systems for communicating in-game.
-  contrib/ - Optional plugin systems that are too game-specific to
   include in the core Evennia.
-  [game\_template/] - This folder is copied and becomes the new “game
   directory” when using ``evennia --init``.
-  `help/`_ - Handles the storage and creation of help entries.
-  locale/ - Contains files needed for different languages (`i18n`_).
-  `locks/`_ - The lock system used for restricting access to various
   objects and functions.
-  `objects/`_ - In-game entities (all types of items and Characters).
-  `players/`_ - Out-of-game entities controlled by Sessions (game
   accounts and chat bots etc)
-  `scripts/`_ - Out-of-game entities equivalence to Objects, also with
   timer support.
-  `server/`_ - The core server code, holds all networking code and
   Session handling.
    Also defines the Portal and all connection protocols.
-  `settings\_default.py`_ - This is the root settings of Evennia. Copy
   settings from here
    to change the configuration of the server.
-  `typeclasses/`_ - This holds abstract classes defining the typeclass
   storage and database system.
-  utils/ - Various miscellaneous resources
-  | `web/`_ - Web integration files as well as templates that are
   automatically copied into game folder when
   |  doing ``evennia --init``.

| Evennia’s main repository (the folder you get when pulling from GIT)
| has two main directories, ``bin/`` and ``evennia/``. The ``bin/``
directory
| holds install-specific things are are not relevant once you have
| installed Evennia. The interesting stuff is in ``evennia``.

| All directories contain files ending in ``.py``. These are Python
| *modules* and are the basic units of Python code. The roots of
| directories also have empty files named ``__init__.py``. These are
| required by Python so as to be able to find and import modules in
| other directories. When you have run Evennia at least once you will
| find that there will also be ``.pyc`` files appearing, these are
| pre-compiled binary versions of the ``.py`` files to speed up
execution.

| The root of the ``evennia`` folder holds the “`flat API`_” in the
| ``__init__.py`` file. This holds shortcuts to various subfolders in
the
| evennia library and you can access these from just importing the
``evennia``
| library package rather than importing from their actual locations
inside
| the folder tree.

.. _**init**.py: Evennia-API.html
.. _commands/: Commands.html
.. _comms/: Communications.html
.. _help/: Help-System.html
.. _i18n: Internationalization.html
.. _locks/: Locks.html
.. _objects/: Objects.html
.. _players/: Players.html
.. _scripts/: Scripts.html
.. _server/: Portal-and-Server
.. _settings\_default.py: Server-Conf#Settings-file
.. _typeclasses/: Typeclasses.html
.. _web/: Web-Features.html
.. _flat API: evennia-API
