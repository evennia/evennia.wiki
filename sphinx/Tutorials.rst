Tutorials
=========

Before continuing to read these tutorials (and especially before you
start to code or build your game in earnest) it’s strongly recommended
that you read the `Evennia coding introduction`_ as well as the
`Planning your own game`_ pages first.

Please note that it’s not within the scope of our tutorials to teach you
basic Python. If you are new to the language, expect to have to look up
concepts you are unfamiliar with. Usually a quick internet search will
give you all info you need. Furthermore, our tutorials tend to focus on
implementation and concepts. As such they give only brief explanations
to use Evennia features while providing ample links to the relevant
detailed documentation.

The main information resource for builders is the `Builder
Documentation`_. Coders should refer to the `Developer Central`_ for
further information.

Building
~~~~~~~~

*Help with populating your game world.*

-  `Tutorial: Building Quick-start`_ - helps you build your first rocks
   and crates using Evennia’s defaults.
-  `Tutorial: Understanding Color Tags`_- explains how you color your
   game’s text.
-  `Introduction: The Tutorial World`_ - this introduces the full (if
   small) solo-adventure game that comes with the Evennia distribution.
   It is useful both as an example of building and of coding.
-  `Tutorial: Building a Giant Mech`_ - this starts as a building
   tutorial and transitions into writing code.

General Development tutorials
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

*General code practices for newbie game developers.*

To use Evennia, you will need basic understanding of Python `modules`_,
`variables`_, `conditional statements`_, `loops`_, `functions`_, `lists,
dictionaries, list comprehensions`_ and `string formatting`_. You should
also have a basic understanding of `object-oriented programming`_ and
what Python `Classes`_ are.

-  `Python tutorials for beginners`_ - external link with tutorials for
   those not familiar with coding in general or Python in particular.
-  `Tutorial: Version Control`_ - use GIT to organize your code both for
   your own game project and for contributing to Evennia.
-  MIT offers free courses in many subjects. Their `Introduction to
   Computer Science and Programming`_ uses Python as its language of
   choice. Longer path, but more in-depth. Definitely worth a look.

Coding - First Step tutorials
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

*Starting tutorials for you who are new to developing with Evennia.*

<<<<<<< HEAD

-  `Python basic introduction`_ - (linked here too) - Python intro using
   Evennia.
-  .. rubric:: `Tutorial: First Steps Coding`_ - learn each basic
      feature on their own through step-by-step instruction.
      :name: tutorial-first-steps-coding---learn-each-basic-feature-on-their-own-through-step-by-step-instruction.

-  `Python basic introduction`_ (part 1) - Python intro using Evennia.
-  `Python basic
   introduction <https://github.com/evennia/evennia/wiki/Python-basic-tutorial-part-two>`__
   (part 2) - More on objects, classes and finding where things are.
-  `Tutorial: First Steps Coding`_ - learn each basic feature on their
   own through step-by-step instruction.

                               master

-  `Tutorial: A small first game`_ - learn basic features as part of
   building a small but working game from scratch.
-  `Tutorial: Adding new commands`_ - focuses specifically on how to add
   new commands.
-  `Tutorial: Parsing command argument`_.
-  `Tutorial: Adding new objects`_ - focuses specifically on how to add
   new objects.
-  `Tutorial: Searching objects in the database`_ - how to find existing
   objects so you can operate on them.

Custom objects and typeclasses
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

*Examples of designing new objects for your game world*

-  `Tutorial: Rooms with Weather`_
-  `Tutorial: Aggressive NPC’s`_
-  `Tutorial: Listening NPC’s`_
-  `Tutorial: Creating a vehicle`_
-  `Tutorial: Making an NPC shop`_ (also advanced `EvMenu`_ usage)
-  `Tutorial: Implementing a Static In Game Map`_ (also `Batch Code`_
   usage)
-  `Tutorial: Implementing a Dynamic In Game Map`_
-  `Tutorial: Writing your own unit tests`_

Game mechanics tutorials
~~~~~~~~~~~~~~~~~~~~~~~~

*Creating the underlying game mechanics of game play.*

-  `Hints: Implementing a game rule system`_
-  `Tutorial: Implementing a Combat system`_
-  `Tutorial: Evennia for running tabletop rpgs`_

Miscellaneous system tutorials
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

*Design various game systems and achieve particular effects.*

-  `FAQ`_: A place for users to enter their own hints on achieving
   various goals in Evennia.
-  `Tutorial: Adding a Command prompt`_
-  `Tutorial: Creating a Zoning system`_
-  `Tutorial: Letting players manually configure color settings`_
-  `Hints: Asking the user a question and dealing with the result`_
-  `Hints: Designing commands that take time to finish`_
-  `Hints: Adding cooldowns to commands`_
-  `Tutorial: Mass and weight for objects`_
-  `Hints: Show a different message when trying a non-existent exit`_
-  `Tutorial: Make automatic tweets of game statistics`_
-  `Tutorial: Handling virtual time in your game`_
-  `Tutorial: Setting up a coordinate system for rooms`_
-  `Tutorial: customize the way channels and channel commands work in
   your game`_
-  `Tutorial: Adding unit tests to your game project`_

Contrib
~~~~~~~

*This section contains tutorials linked with contribs. These contribs
can be used in your game, but you’ll need to install them explicitly.
They add common features that can earn you time in implementation.*

-  `list of contribs`_

-  `In-game Python: dialogues with characters`_.
-  `In-game Python: a voice-operated elevator`_.

Web tutorials
~~~~~~~~~~~~~

*Expanding Evennia’s web presence.*

-  `Tutorial: Add a new web page`_ - simple example to see how Django
   pages hang together.
-  `Tutorial: Website customization`_ - learn how to start customizing
   your game’s web presence.
-  `Tutorial: Bootstrap & Evennia`_ - Learn more about Bootstrap, the
   current CSS framework Evennia is using
-  `Tutorial: Build a web page displaying a game character`_ - make a
   way to view your character on the web page.
-  `Tutorial: access your help system from your website`_
-  `Tutorial: add a wiki on your website`_
-  `Tutorial: Web Character Generation`_ - make a web-based character
   application form.
-  `Tutorial: Bootstrap Components and Utilities`_ - Describes some
   common Bootstrap Components and Utilities that might help in
   designing for Evennia

Evennia for [Engine]-Users
~~~~~~~~~~~~~~~~~~~~~~~~~~

*Hints for new users more familiar with other game engines.*

-  `Evennia for Diku Users`_ - read up on the differences between Diku
   style muds and Evennia.
-  `Evennia for MUSH Users`_ - an introduction to Evennia for those
   accustomed to MUSH-style servers.

.. _Evennia coding introduction: Coding-Introduction.html
.. _Planning your own game: Game-Planning.html
.. _Builder Documentation: Builder-Docs.html
.. _Developer Central: Developer-Central.html
.. _`Tutorial: Building Quick-start`: Building-Quickstart.html
.. _`Tutorial: Understanding Color Tags`: Understanding-Color-Tags.html
.. _`Introduction: The Tutorial World`: Tutorial-World-Introduction.html
.. _`Tutorial: Building a Giant Mech`: Building-a-mech-tutorial.html
.. _modules: http://docs.python.org/3.7/tutorial/modules.html
.. _variables: http://www.tutorialspoint.com/python/python_variable_types.htm
.. _conditional statements: http://docs.python.org/tutorial/controlflow.html#if-statements
.. _loops: http://docs.python.org/tutorial/controlflow.html#for-statements
.. _functions: http://docs.python.org/tutorial/controlflow.html#defining-functions
.. _lists, dictionaries, list comprehensions: http://docs.python.org/tutorial/datastructures.html
.. _string formatting: http://docs.python.org/tutorial/introduction.html#strings
.. _object-oriented programming: http://www.tutorialspoint.com/python/python_classes_objects.htm
.. _Classes: http://docs.python.org/tutorial/classes.html
.. _Python tutorials for beginners: https://wiki.python.org/moin/BeginnersGuide/NonProgrammers
.. _`Tutorial: Version Control`: Version-Control.html
.. _Introduction to Computer Science and Programming: https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-00sc-introduction-to-computer-science-and-programming-spring-2011/
.. _Python basic introduction: https://github.com/evennia/evennia/wiki/Python-basic-introduction
.. _`Tutorial: First Steps Coding`: https://github.com/evennia/evennia/wiki/First%20Steps%20Coding
.. _`Tutorial: A small first game`: Tutorial-for-basic-MUSH-like-game.html
.. _`Tutorial: Adding new commands`: Adding-Command-Tutorial.html
.. _`Tutorial: Parsing command argument`: Parsing-command-arguments,-theory-and-best-practices.html
.. _`Tutorial: Adding new objects`: Adding-Object-Typeclass-Tutorial.html
.. _`Tutorial: Searching objects in the database`: https://github.com/evennia/evennia/wiki/Tutorial:-Searching-For-Objects
.. _`Tutorial: Rooms with Weather`: Weather-Tutorial.html
.. _`Tutorial: Aggressive NPC’s`: https://github.com/evennia/evennia/wiki/Tutorial:--Aggressive-NPCs
.. _`Tutorial: Listening NPC’s`: https://github.com/evennia/evennia/wiki/Tutorial:--NPC's-listening
.. _`Tutorial: Creating a vehicle`: https://github.com/evennia/evennia/wiki/Tutorial:--Vehicles
.. _`Tutorial: Making an NPC shop`: NPC-shop-Tutorial.html
.. _EvMenu: EvMenu.html
.. _`Tutorial: Implementing a Static In Game Map`: Static-In-Game-Map.html
.. _Batch Code: Batch-code-processor
.. _`Tutorial: Implementing a Dynamic In Game Map`: Dynamic-In-Game-Map.html
.. _`Tutorial: Writing your own unit tests`: https://github.com/evennia/evennia/wiki/Unit-Testing#testing-for-game-development-mini-tutorial
.. _`Hints: Implementing a game rule system`: Implementing-a-game-rule-system.html
.. _`Tutorial: Implementing a Combat system`: Turn-based-Combat-System.html
.. _`Tutorial: Evennia for running tabletop rpgs`: Evennia-for-roleplaying-sessions.html
.. _FAQ: Coding-FAQ.html
.. _`Tutorial: Adding a Command prompt`: Command-Prompt.html
.. _`Tutorial: Creating a Zoning system`: Zones.html
.. _`Tutorial: Letting players manually configure color settings`: https://github.com/evennia/evennia/wiki/Manually-Configuring-Color
.. _`Hints: Asking the user a question and dealing with the result`: https://github.com/evennia/evennia/wiki/EvMenu#ask-for-simple-input
.. _`Hints: Designing commands that take time to finish`: Command-Duration.html
.. _`Hints: Adding cooldowns to commands`: Command-Cooldown.html
.. _`Tutorial: Mass and weight for objects`: Mass-and-weight-for-objects.html
.. _`Hints: Show a different message when trying a non-existent exit`: Default-Exit-Errors.html
.. _`Tutorial: Make automatic tweets of game statistics`: https://github.com/evennia/evennia/wiki/Tutorial:-Tweeting-Game-Stats
.. _`Tutorial: Handling virtual time in your game`: Gametime-Tutorial.html
.. _`Tutorial: Setting up a coordinate system for rooms`: Coordinates.html
.. _`Tutorial: customize the way channels and channel commands work in your game`: Customize-channels.html
.. _`Tutorial: Adding unit tests to your game project`: https://github.com/evennia/evennia/wiki/Unit-Testing#testing-for-game-development-mini-tutorial
.. _list of contribs: https://github.com/evennia/evennia/blob/master/evennia/contrib/README.md
.. _`In-game Python: dialogues with characters`: Dialogues-in-events.html
.. _`In-game Python: a voice-operated elevator`: A-voice-operated-elevator-using-events.html
.. _`Tutorial: Add a new web page`: Add-a-simple-new-web-page.html
.. _`Tutorial: Website customization`: Web-Tutorial.html
.. _`Tutorial: Bootstrap & Evennia`: Bootstrap-&-Evennia.html
.. _`Tutorial: Build a web page displaying a game character`: Web-Character-View-Tutorial.html
.. _`Tutorial: access your help system from your website`: Help-System-Tutorial.html
.. _`Tutorial: add a wiki on your website`: Add-a-wiki-on-your-website.html
.. _`Tutorial: Web Character Generation`: https://github.com/evennia/evennia/wiki/Web-Character-Generation/
.. _`Tutorial: Bootstrap Components and Utilities`: https://github.com/evennia/evennia/wiki/Bootstrap-Components-and-Utilities
.. _Evennia for Diku Users: Evennia-for-Diku-Users.html
.. _Evennia for MUSH Users: Evennia-for-MUSH-Users.html
