
Introduction
------------

This is the manual of `Evennia`_, the open source Python MU\* creation
system. You should hopefully find all you need to know about coding
with, extending and using the code base among these pages. You can
`Search`_ the documentation as well as browse all pages alphabetically
in the `Index`_. If you have trouble with unclear documentation, please
get in contact on our mailing list, over `IRC`_ or by filling in our
quick `online form`_ and tell us so - maybe more details or a new
tutorial is needed!

The documentation is divided into several main categories. If you are
new, it might be an idea to browse the sections in the order they are
listed or to jump right on to the `Tutorials`_. If you get stuck or feel
the urge to help improve things, see the section on `How To Get And Give
Help`_.

.. toctree::

   Evennia-Introduction
   How-To-Get-And-Give-Help
   Contributing
   Soft-Code
   Using-MUX-as-a-Standard

.. _Evennia: http://www.evennia.com
.. _Search: Search|https://www.google.com/cse/publicurl?cx=010440404980795145992:6ztkvqc46je
.. _Index: Wiki-Index.html
.. _mailing list: https://groups.google.com/forum/#%21forum/evennia
.. _IRC: http://tinyurl.com/p22oofg


Installation and setup
----------------------

This chapter helps with installing and managing the server itself as well as figuring out where things go.

.. toctree::

   Getting-Started
   Start-Stop-Reload
   Choosing-An-SQL-Server
   Apache-Config
   Updating-Your-Game
   The-Settings-File
   Online-Setup


Admin Documentation
-------------------

   This chapter is aimed at game administrators – the higher-ups that possess shell access and are responsible for managing the game.

.. toctree::

   Banning
   IRC
   IMC2
   RSS
   Text-Encodings
   Internationalization


Builder Documentation
---------------------

This chapter contains information useful to world builders.

.. toctree::

   Building-Quickstart
   Colours
   Connection-Screen
   Batch-Processors
   Batch-Command-Processor
   Batch-Code-Processor
   Building-Permissions


Developer Documentation
-----------------------

This chapter details the inner workings of Evennia. It is useful both for game developers and for developers working on Evennia itself.

.. toctree::

   Coding-Introduction
   Game-Planning
   Version-Control
   Quirks
   Licensing


Server Components
-----------------

This chapter outline the technical components of Evennia.

.. toctree::

   ev-API
   Directory-Overview
   Server-Conf
   Portal-And-Server
   Sessions
   Session-Protocols
   Commands
   Command-Sets

   Typeclasses
   Objects
   Scripts
   Players
   Communications
   Attributes

   Locks
   Help-System
   Nicks
   Tags
   Portal-Sessions-and-Protocols
   Caches
   Web-Features
   TickerHandler
   Spawner
   OOB


Coding utilities
----------------

This chapter holds various coding utilities useful for working with Evennia.

.. toctree ::

   New-Models
   Execute-Python-Code
   Profiling
   Unit-Testing
   Coding-Utils
   Async-Process


Tutorials
---------

This chapter holds tutorials and step-by-step instructions on various Evennia topics.

.. toctree::

   First-Steps-Coding
   Tutorial-for-basic-MUSH-like-game

   Adding-Command-Tutorial
   Adding-Object-Typeclass-Tutorial
   Tutorial-World-Introduction
   Command-Duration
   Command-Prompt
   Default-Exit-Errors
   Implementing-a-game-rule-system
   Manually-Configuring-Colour
   Ticker-Scripts
   Weather-Tutorial
   Zones
   Web-Tutorial
   Web-Character-View-Tutorial


Appendix
--------

.. toctree::

   Links
   Default-Command-Help
   Evennia-Devel
    