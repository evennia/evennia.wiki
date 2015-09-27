Directory Overview
==================

This is an overview of the top-level packages making up the Evennia
library. If you cloned the GIT repo following the instructions, you will
find it as a folder named ``evennia``, containing two more folders
``bin/`` and ``evennia/`` (again).

Evennia library layout:
-----------------------

The ``bin/`` directory holds OS-specific binaries that not relevant once
you have installed Evennia with ``pip`` as per the `Getting started`_
instructions. The library itself is always accessed from the ``evennia``
folder and from your code you can always reach this simply by
``import evennia``.

-  evennia
-  ```__init__.py```_ - The “flat API” of Evennia resides here.
-  ```commands/```_ - The command parser and handler.

   -  ``default/`` - The default commands and cmdsets.

-  ```comms/```_ - Systems for communicating in-game.
-  ``contrib/`` - Optional plugins too game-specific for core Evennia.
-  ``game_template/`` - Copied to become the “game directory” when using
   ``evennia --init``.
-  ```help/```_ - Handles the storage and creation of help entries.
-  ``locale/`` - Language files (`i18n`_).
-  ```locks/```_ - Lock system for restricting access to in-game
   entities.
-  ```objects/```_ - In-game entities (all types of items and
   Characters).
-  ```players/```_ - Out-of-game Session-controlled entities (players,
   bots etc)
-  ```scripts/```_ - Out-of-game entities equivalence to Objects, also
   with timer support.
-  ```server/```_ - Core server code and Session handling.

   -  ``portal/`` - Portal proxy and connection protocols.

-  ```settings_default.py```_ - Root settings of Evennia. Copy settings
   from here to ``mygame/server/settings.py`` file.
-  ```typeclasses/```_ - Abstract classes for the typeclass storage and
   database system.
-  ```utils/```_ - Various miscellaneous useful coding resources.
-  ```web/```_ - Web resources and webserver. Partly copied into game
   directory on initialization.

All directories contain files ending in ``.py``. These are Python
*modules* and are the basic units of Python code. The roots of
directories also have (usually empty) files named ``__init__.py``. These
are required by Python so as to be able to find and import modules in
other directories. When you have run Evennia at least once you will find
that there will also be ``.pyc`` files appearing, these are pre-compiled
binary versions of the ``.py`` files to speed up execution.

The root of the ``evennia`` folder has an ``__init__.py`` file
containing the “`flat API`_”. This holds shortcuts to various subfolders
in the evennia library. It is provided to make it easier to find things;
it allows you to just import ``evennia`` and access things from that
rather than having to import from their actual locations inside the
source tree.

.. _Getting started: Getting-Started.html
.. _``__init__.py``: Evennia-API.html
.. _``commands/``: Commands.html
.. _``comms/``: Communications.html
.. _``help/``: Help-System.html
.. _i18n: Internationalization.html
.. _``locks/``: Locks.html
.. _``objects/``: Objects.html
.. _``players/``: Players.html
.. _``scripts/``: Scripts.html
.. _``server/``: Portal-and-Server
.. _``settings_default.py``: Server-Conf#Settings-file
.. _``typeclasses/``: Typeclasses.html
.. _``utils/``: Coding-Utils.html
.. _``web/``: Web-Features.html
.. _flat API: evennia-API
