Developer Central
=================

This page serves as a central nexus for information on using Evennia as
well as developing the library itself.

General Evennia development information
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

-  `Introduction to coding with Evennia`_
-  `Evennia Licensing FAQ`_
-  `Contributing to Evennia`_
-  `Code Style Guide`_ (Important!)
-  `Policy for ‘MUX-like’ default commands`_
-  `Setting up a Git environment for coding`_
-  `Getting started with Travis and Github for continuous integration
   testing`_
-  `Planning your own Evennia game`_
-  `First steps coding Evennia`_
-  `Translating Evennia`_
-  `Evennia Quirks`_ to keep in mind.
-  `Directions for configuring PyCharm with Evennia on Windows`_

Evennia API
~~~~~~~~~~~

-  `Directory Overview`_
-  `evennia - the flat API`_
-  `Running and Testing Python code`_

Core components and protocols
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  `Server and Portal`_
-  `Sessions`_
-  `Configuration and module plugins`_
-  `The message path`_
-  `OOB`_ - Out-of-band communication
-  `Inputfuncs`_
-  `Adding new protocols (client APIs) and services`_
-  `Adding new database models`_
-  `Running and writing unit tests`_
-  `Running profiling`_
-  `Debugging your code`_

In-game Commands
^^^^^^^^^^^^^^^^

-  `Command System overview`_
-  `Commands`_
-  `Command Sets`_
-  `Command Auto-help`_

Typeclasses and related concepts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

-  `General about Typeclasses`_
-  `Objects`_
-  `Characters`_
-  `Rooms`_
-  `Exits`_
-  `Accounts`_
-  `Communications`_
-  `Channels`_
-  `Scripts`_
-  `Global Scripts`_
-  `TickerHandler`_
-  `utils.delay`_
-  `MonitorHandler`_
-  `Attributes`_
-  `Nicks`_
-  `Tags`_
-  `Tags for Aliases and Permissions`_

Web
^^^

-  `Web features overview`_
-  `The Webclient`_
-  `Web tutorials`_

Other systems
^^^^^^^^^^^^^

-  `Locks`_
-  `Permissions`_
-  `Help System`_
-  `Signals`_
-  `General coding utilities`_
-  `Utils in evennia.utils.utils`_
-  `Game time`_
-  `Game Menus`_ (EvMenu)
-  `Text paging/scrolling`_ (EvMore)
-  `Text Line Editor`_ (EvEditor)
-  `Text Tables`_ (EvTable)
-  `Text Form generation`_ (EvForm)
-  `Spawner and Prototypes`_
-  `Inlinefuncs`_
-  `Asynchronous execution`_

Developer brainstorms and whitepages
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

-  `API refactoring`_, discussing what parts of the Evennia API needs a
   refactoring/cleanup/simplification
-  `Docs refactoring`_, discussing how to reorganize and structure this
   wiki/docs better going forward
-  `Webclient brainstorm`_, some ideas for a future webclient gui
-  `Roadmap`_, a tentative list of future major features
-  `Change log`_ of big Evennia updates over time

.. _Introduction to coding with Evennia: Coding-Introduction.html
.. _Evennia Licensing FAQ: Licensing.html
.. _Contributing to Evennia: Contributing.html
.. _Code Style Guide: https://github.com/evennia/evennia/blob/master/CODING_STYLE.md
.. _Policy for ‘MUX-like’ default commands: Using-MUX-As-a-Standard
.. _Setting up a Git environment for coding: Version-Control.html
.. _Getting started with Travis and Github for continuous integration testing: Using-Travis.html
.. _Planning your own Evennia game: Game-Planning.html
.. _First steps coding Evennia: First-Steps-Coding.html
.. _Translating Evennia: Internationalization#translating-evennia
.. _Evennia Quirks: Quirks.html
.. _Directions for configuring PyCharm with Evennia on Windows: Setting-up-PyCharm.html
.. _Directory Overview: Directory-Overview.html
.. _evennia - the flat API: Evennia-API.html
.. _Running and Testing Python code: Execute-Python-Code.html
.. _Server and Portal: Portal-and-Server
.. _Sessions: Sessions.html
.. _Configuration and module plugins: Server-Conf.html
.. _The message path: Messagepath.html
.. _OOB: OOB.html
.. _Inputfuncs: Inputfuncs.html
.. _Adding new protocols (client APIs) and services: Custom-Protocols.html
.. _Adding new database models: New-Models.html
.. _Running and writing unit tests: Unit-Testing.html
.. _Running profiling: Profiling.html
.. _Debugging your code: Debugging.html
.. _Command System overview: Command-System.html
.. _Commands: Commands.html
.. _Command Sets: Command-Sets.html
.. _Command Auto-help: Help-System#command-auto-help-system
.. _General about Typeclasses: Typeclasses.html
.. _Objects: Objects.html
.. _Characters: Objects#characters
.. _Rooms: Objects#rooms
.. _Exits: Objects#exits
.. _Accounts: Accounts.html
.. _Communications: Communications.html
.. _Channels: Communications#channels
.. _Scripts: Scripts.html
.. _Global Scripts: Scripts#Global-Scripts
.. _TickerHandler: TickerHandler.html
.. _utils.delay: https://github.com/evennia/evennia/wiki/Coding-Utils#utilsdelay
.. _MonitorHandler: MonitorHandler.html
.. _Attributes: Attributes.html
.. _Nicks: Nicks.html
.. _Tags: Tags.html
.. _Tags for Aliases and Permissions: Tags#using-aliases-and-permissions
.. _Web features overview: Web-features
.. _The Webclient: Webclient.html
.. _Web tutorials: Web-tutorial
.. _Locks: Locks.html
.. _Permissions: Locks#permissions
.. _Help System: Help-System.html
.. _Signals: Signals.html
.. _General coding utilities: Coding-Utils.html
.. _Utils in evennia.utils.utils: evennia.utils.utils
.. _Game time: Coding-Utils#game-time
.. _Game Menus: EvMenu.html
.. _Text paging/scrolling: EvMore.html
.. _Text Line Editor: EvEditor.html
.. _Text Tables: https://github.com/evennia/evennia/wiki/evennia.utils.evtable
.. _Text Form generation: https://github.com/evennia/evennia/wiki/evennia.utils.evform
.. _Spawner and Prototypes: https://github.com/evennia/evennia/wiki/Spawner-and-Prototypes
.. _Inlinefuncs: TextTags#inline-functions
.. _Asynchronous execution: Async-Process.html
.. _API refactoring: API-refactoring.html
.. _Docs refactoring: Docs-refactoring.html
.. _Webclient brainstorm: Webclient-brainstorm.html
.. _Roadmap: Roadmap.html
.. _Change log: https://github.com/evennia/evennia/blob/master/CHANGELOG.md
