
Introduction
------------

This is the manual of `Evennia`_, the open source Python MU\* creation system.
You should hopefully find all you need to know about coding with, extending and
using the code base among these pages.  If you have further questions you are
welcome to ask them in the `Developer online chat`_ or, if you don't have time
to hang around for an answer, on the `Mailing list`_.

Please note that this ReadTheDocs version of the documentation is
auto-converted from the original documentation found in the `Evennia wiki`_. It
represents the wiki as it looked on *Monday September 30, 2019, at 14:53 (GMT+1)*.

The converted version is supplied as a service for those wanting to have access
to the documentation in an offline format, on their tablet or printed on paper.
The conversion unfortunately means that there are occational conversion
artifacts. Notably inter-documentation links and images may not work. This
should hopefully not affect readability or understanding, but is something to
keep in mind.

.. _Evennia: http://www.evennia.com
.. _Evennia wiki: https://github.com/evennia/evennia/wiki
.. _Developer online chat: http://webchat.freenode.net/?channels=evennia&uio=MT1mYWxzZSY5PXRydWUmMTE9MTk1JjEyPXRydWUbb
.. _Mailing list: https://groups.google.com/forum/#!forum/evennia


.. toctree::
   :maxdepth: 2

   Evennia-Introduction
   How-To-Get-And-Give-Help
   Contributing
   Soft-Code
   Using-MUX-as-a-Standard
   Game-Planning



Installation and setup
----------------------

This chapter helps with installing and managing the server itself as well as figuring out where things go.

.. toctree::
   :maxdepth: 2

   Getting-Started
   Start-Stop-Reload
   Choosing-An-SQL-Server
   Apache-Config
   Updating-Your-Game
   Server-Conf
   Online-Setup


Admin Documentation
-------------------

This chapter is aimed at game administrators – the higher-ups that possess shell access and are responsible for managing the game.

.. toctree::
   :maxdepth: 2

   Banning
   IRC
   IMC2
   RSS
   Text-Encodings
   Internationalization
   Client-Support-Grid


Builder Documentation
---------------------

This chapter contains information useful to world builders and designers.

.. toctree::
   :maxdepth: 2

   Building-Quickstart
   TextTags
   Building-Permissions
   Connection-Screen
   Batch-Processors
   Batch-Command-Processor
   Batch-Code-Processor
   Spawner
   Tutorial-World-Introduction


Developer Basics
----------------

This chapter gives an introduction to coding with Evennia.

.. toctree::
   :maxdepth: 2

   Coding-Introduction
   Execute-Python-Code
   Quirks
   Licensing


Server Components
-----------------

This chapter details the inner workings of Evennia. It is useful both for game developers and for developers working on Evennia itself.


.. toctree::
   :maxdepth: 2

   ev-API
   Directory-Overview

   Server-Conf
   Portal-And-Server
   Sessions
   Messagepath
   OOB
   Inputfuncs
   Custom-Protocols

   Commands
   Command-Sets

   Typeclasses
   Objects
   Scripts
   Accounts
   Communications
   Signals

   Attributes
   Nicks
   Tags

   Locks
   Help-System
   TickerHandler
   MonitorHandler
   Spawner
   EvMenu
   EvMore
   EvEditor

   Web-Features


Coding utilities
----------------

This chapter explains various coding utilities and coding practices useful for working with Evennia.

.. toctree ::
   :maxdepth: 2

   New-Models
   Coding-Utils
   Version-Control
   Profiling

   Unit-Testing
   Setting-up-PyCharm
   Using-Travis
   Async-Process


Tutorials
---------

This chapter holds tutorials and step-by-step instructions on various Evennia topics.

.. toctree::
   :maxdepth: 2

   Python-basic-introduction
   Python-basic-introduction-part-two

   Version-Control

   First-Steps-Coding
   Tutorial-for-basic-MUSH-like-game

   Adding-Command-Tutorial
   Adding-Object-Typeclass-Tutorial
   Tutorial:-Searching-For-Objects

   Command-Prompt
   Tutorial:--Aggressive-NPCs
   Tutorial:--NPC's-listening
   Tutorial:--Vehicles
   NPC-shop-Tutorial

   Static-In-Game-Map
   Dynamic-In-Game-Map

   Implementing-a-game-rule-system
   Turn-based-Combat-System
   Evennia-for-roleplaying-sessions

   Command-Prompt
   Zones
   Command-Duration
   Command-Cooldown
   Mass-and-weight-for-objects
   Default-Exit-Errors
   Tutorial:-Tweeting-Game-Stats
   Gametime-Tutorial
   Coordinates

   Dialogues-in-events
   A-voice-operated-elevator-using-events

   Add-a-simple-new-web-page
   Web-Tutorial

   Web-Character-View-Tutorial
   Help-System-Tutorial
   Add-a-wiki-on-your-website
   Web-Character-Generation

   Bootstrap-&-Evennia
   Bootstrap-Components-and-Utilities

   Evennia-for-Diku-Users
   Evennia-for-MUSH-Users


Appendix
--------

This chapter groups various extra resources and pieces of information.

.. toctree::
   :maxdepth: 2

   Links
   Default-Command-Help
   Evennia-Devel

    