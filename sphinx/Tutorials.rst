This is a summary of Evennia documentation available on a step-by-step
or tutorial-like format. Before continuing (and especially before you
start to code or build) it’s strongly recommended that you read the
`Evennia coding introduction`_ as well as the `Planning your own game`_
pages.

The main resource for coders is the `Developer Central`_ - refer to that
if a tutorial mentions a feature you are not familiar with.

Building
--------

-  `Tutorial: Building Quick-start`_
-  More building details are found in the `Builder Docs`_.

Coding basics
-------------

These instructions go into specific details are how to set things up,
code and use some basic features.

-  `Tutorial: First Steps Coding`_ - start here.

These tutorials reiterate details from the above tutorial with more
examples.

-  `Tutorial: Adding a new default command`_
-  `Tutorial: Adding new Object typeclasses and defaults`_

These tutorials represent more worked examples.

-  `Making a simple MUSH-like game from scratch`_ starts from a new
   Evennia install and builds a small but functioning MUSH. This is a
   good game type to start with to learn the ropes, even if you are not
   interested in MUSH:es per se.
-  `The Tutorial World`_ is a full (if small) solo-adventure game that
   comes with the Evennia distribution.
-  See also the ``contrib/`` folder and the ``example/`` subdirectories
   inside the various folders of ``game/gamesrc/``.

Specific Implementation ideas
-----------------------------

These tutorials answers some often asked how-to questions and known
stumbling blocks. Some of these are for more advanced users who knows to
refer to the `Developer Central`_ to lookup unfamiliar concepts.

-  `Different message when trying a non-existent exit`_
-  `Tutorial: Rooms with Weather`_
-  `Tutorial: Letting players manually configure colour settings`_
-  `Tutorial: Adding a Command prompt`_
-  `Tutorial: Creating a Zoning system`_
-  `Hints: Implementing cooldowns for commands`_
-  `Hints: Designing commands that take time to finish`_

.. _Evennia coding introduction: Coding-Introduction.html
.. _Planning your own game: Game-Planning.html
.. _Developer Central: Developer-Central.html
.. _`Tutorial: Building Quick-start`: Building-Quickstart.html
.. _Builder Docs: Builder-Docs.html
.. _`Tutorial: First Steps Coding`: First-Steps-Coding.html
.. _`Tutorial: Adding a new default command`: Adding-Command-Tutorial.html
.. _`Tutorial: Adding new Object typeclasses and defaults`: Adding-Object-Typeclass-Tutorial.html
.. _Making a simple MUSH-like game from scratch: Tutorial-for-basic-MUSH-like-game.html
.. _The Tutorial World: Tutorial-World-Introduction.html
.. _Different message when trying a non-existent exit: Default-Exit-Errors.html
.. _`Tutorial: Rooms with Weather`: Weather-Tutorial.html
.. _`Tutorial: Letting players manually configure colour settings`: Manually-Configuring-Colour.html
.. _`Tutorial: Adding a Command prompt`: Command-Prompt.html
.. _`Tutorial: Creating a Zoning system`: Zones.html
.. _`Hints: Implementing cooldowns for commands`: Command-Cooldown.html
.. _`Hints: Designing commands that take time to finish`: Command-Duration.html
