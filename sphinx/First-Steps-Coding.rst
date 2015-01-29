First Steps Coding
==================

This section gives a brief step-by-step introduction on how to set up
Evennia for the first time so you can modify and overload the defaults
easily. You should only need to do these steps once. It also walks
through you making your first few tweaks.

Before continuing, make sure you have Evennia installed and running by
following the `Getting Started`_ instructions. It might be a good idea
to eye through the brief `Coding Introduction`_ too (especially the
recommendations in the section about the ``ev`` interface will help you
here and in the future).

To follow this tutorial you need to know the basics of operating your
computer’s terminal/command line. You also need to have a text editor to
edit and create source text files. There are plenty of online tutorials
on how to use the terminal and plenty of good free text editors. We will
assume these things are already familiar to you henceforth.

Initial setups - change defaults
--------------------------------

*You only need to do the steps in this section once*.

Note that when you are told to modify your settings, you modify
``game/settings.py`` (see `The Settings File`_ for more info).

Prepare for modifying default objects
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before you can tweak Objects, Characters, Rooms and Exits, you must
re-point Evennia away from its default to the place where you will make
your changes.

#. Go to ``game/gamesrc/objects/examples/``
#. *Copy* one or more of the files ``character.py``, ``room.py``,
   ``exit.py`` and ``player.py`` up one level to
   ``game/gamesrc/objects/``. You can rename them to whatever you want,
   but for now we assume you don’t. Note that you should only copy what
   you know you want to change – if you don’t plan to change Exits and
   Players, leave those templates behind (you can always copy them
   later).
#. Open the files you copied and familiarize yourself with them. They
   each contain a Typeclass inheriting from the respective default
   original (so they will behave like the defaults until you overload
   them).
#. Modify your settings file for those files you copied by adding one or
   all of the following:

   .. code:: python

           BASE_CHARACTER_TYPECLASS = "game.gamesrc.objects.character.Character"
           BASE_ROOM_TYPECLASS = "game.gamesrc.objects.room.Room"
           BASE_EXIT_TYPECLASS = "game.gamesrc.objects.exit.Exit"
           BASE_PLAYER_TYPECLASS = "game.gamesrc.objects.player.Player"

#. `Reload`_ the server (noone will be disconnected by doing this)

New objects will now be created based on these new modules (you
shouldn’t see any difference unless you changed something).

You normally don’t need to change the ``Object`` default, this is the
root for all in-game objects (including Characters, Rooms and Exits),
but if you do, re-point using ``BASE_OBJECT_TYPECLASS``. Note that if
you want for example your own Rooms to inherit from your own custom base
``Object``, you have to change the Room’s class parent yourself (Evennia
can’t know how you want to do it).

If you look at ``src/settings_default.py`` you will find that there is
also a line pointing to the typeclass of `Scripts`_. You normally don’t
need to change the default typeclass of Scripts, but if you do, you
would follow the same procedure (but put your copied file in the
``game/gamesrc/scripts`` folder and point to it using
``BASE_SCRIPT_TYPECLASS`` instead).

Prepare for modifying default commands
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you want to modify the default `command set`_, you must first
re-point Evennia to use your new custom one.

#. Go to ``game/gamesrc/commands/examples/``.
#. *Copy* ``cmdset.py`` up one level, to ``game/gamesrc/commands``. You
   can rename it to anything you like but for now we assume you don’t.
#. Open the file you copied and look at it. ``cmdset.py`` contains three
   cmdsets inheriting from the default ones.
#. Modify your settings file by re-pointing the sets you know you may
   want to change:

   .. code:: python

           CMDSET_UNLOGGEDIN = "game.gamesrc.commands.cmdset.UnloggedinCmdSet"
           CMDSET_CHARACTER = "game.gamesrc.commands.cmdset.CharacterCmdSet"
           CMDSET_PLAYER = "game.gamesrc.commands.cmdset.PlayerCmdSet"

#. `Reload`_ the server (noone will be disconnected by doing this).

Objects with default cmdsets will now be using these new modules (you
shouldn’t see any difference unless you changed something).

Prepare to change the login screen (and other plugins)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Evennia allows changing which modules are loaded for a range of
different functions. Here we use the example of the login screen.

#. Go to ``game/gamesrc/conf/examples/``.
#. *Copy* ``connection_screen.py`` up one level to
   ``game/gamesrc/conf/``. You can rename it as you please, but for now
   we assume you don’t.
#. Modify your settings file by adding

   .. code:: python

           CONNECTION_SCREEN_MODULE = "game.gamesrc.conf.connection_screens"

#. `Reload`_ the server (noone will be disconnected by doing this).

The connection screen is now taken from this new module (you shouldn’t
see any difference unless you changed it). See the `Connection Screen`_
page for more details.

The *pluggable modules* section of ``src/settings_default.py`` lists all
the pluggable modules Evennia looks for. Most (not all) have templates
in ``game/gamesrc/conf/examples/`` and installing them follows the same
principle.

Caveat on changing already created objects
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you do the above changes -after- you have added data to your
database, you may not see the effects on already created objects. This
is due to the object storing the path it needs at creation and not
knowing it has been updated.

Evennia actually tries to convert existing objects once the default
changes, but in some situations it may not know what to do and will fail
on the side of safety. If you do find this to be an issue (and don’t yet
have anything valuable in your database), the fastest fix is to simply
`reset your database`_ and restart. The new database will start with
your new settings.

If you don’t want to reset the database, you need to manually loop over
your objects (for example using the ``@py`` command] and update things.
It is not difficult (and only needs to be done once) but it requires
some Django knowledge. Ask on the mailing list or on IRC if you have
trouble.

Your first changes
------------------

Below are some first things to try with your new custom modules. You can
test these to get a feel for the system. See also `Tutorials`_ for more
step-by-step help and special cases.

Tweak default Character
~~~~~~~~~~~~~~~~~~~~~~~

We will add some simple rpg attributes to our default Character. In the
next section we will follow up with a new command to view those
attributes.

#. Edit ``game/gamesrc/objects/character.py`` and add to the empty
   ``Character`` class:

   .. code:: python

       class Character(DefaultCharacter)
           # [...]
           def at_object_creation(self):
               """
               Called only at initial creation. This is a rather silly
               example since ability scores should vary from Character to
               Character and is usually set during some character 
               generation step instead.
               """
               #set persistent attributes
               self.db.strength = 5
               self.db.agility = 4
               self.db.magic = 2

           def get_abilities(self):
               "simple hook to return ability scores as a tuple (str,agi,mag)"
               return self.db.strength, self.db.agility, self.db.magic

#. `Reload`_ the server (noone will be disconnected by doing this).

Note that the new `Attributes`_ will only be stored on *newly* created
characters (``at_object_creation`` is only called when the object is
first created). So if you call the ``get_abilities`` hook on yourself at
this point (as superuser, try ``@py self.get_abilities()``), it will
just return ``(None, None, None)``. This is because you were already
created and thus the ``at_object_creation()`` hook will not be called
again (see the previous section).

To have something to test with for next section, you can create a new
character with ``@charcreate <charname>`` (you then change to it with
``@ic <charname>``). From this character you should be able to use
``@py self.get_abilities()`` and get your abilities displayed back to
you.

Alternatively you can add the needed Attributes on your existing
Character object using the ``@set`` command.

::

    @set self/strength = 2

and so on. Or directly in Python code using ``@py`` (as
superuser/Immortal):

::

    @py self.db.strength = 2

The values should now be returned by ``@py self.get_abilities()``.

See the `Object Typeclass tutorial`_ for more help and the
`Typeclasses`_ and `Attributes`_ page for detailed documentation about
Typeclasses and Attributes.

Add a new default command
~~~~~~~~~~~~~~~~~~~~~~~~~

The ``@py`` command is only available to privileged users. Let’s add a
new `command`_ to list the abilities we added in the previous section.

#. Go to ``game/gamesrc/commands/examples``.
#. Copy ``command.py`` up one level, to ``game/gamesrc/commands/``. You
   can rename it whatever you like, but for now we assume you don’t.

#. Edit your newly copied ``command.py`` file:

   .. code:: python

           from ev import default_cmds

           class CmdAbilities(default_cmds.MuxCommand):
               """
               List abilities

               Usage:
                 abilities

               Displays a list of your current ability values.
               """
               key = "abilities"
               aliases = ["abi"]
               lock = "cmd:all()"
               help_category = "General"

               def func(self):
                   "implements the actual functionality"

                    str, agi, mag = self.caller.get_abilities() 
                    string = "STR: %s, AGI: %s, MAG: %s" % (str, agi, mag)
                    self.caller.msg(string)

Next edit ``game/gamesrc/commands/cmdset.py`` (you should have copied
this one from ``game/gamesrc/commands/examples`` earlier, if not do it
now).

#. To the imports at the top of ``cmdset.py``, add

   .. code:: python

           from game.gamesrc.commands.command import CmdAbilities

#. In the ``CharacterCmdSet`` class, add the following near the bottom
   (it says where):

   .. code:: python

           self.add(CmdAbilities())

#. `Reload`_ the server (noone will be disconnected by doing this).

You should now be able to use ``abilities`` (or its alias ``abi``) as
part of your normal commands. See the `Adding a Command tutorial`_ for
more examples and the `Commands`_ section for detailed documentation
about the Command system.

Make an object of a new Typeclass
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Let’s test to make a new type of object. This example is an object that
returns some random comment when you look at it.

#. Create a new module in ``game/gamesrc/objects``. Name it
   ``wiseobject.py`` for this example.
#. In the module import the base ``Object`` typeclass. This is either
   the module you copied containing the ``Object`` base typeclass or the
   default ``ev.Object``. Here we will assume the latter.
#. Make a new class inheriting from ``Object``. Overload hooks on it to
   add new functionality. Here is an example of how the file could look:

   .. code:: python

       from random import choice
       from ev import Object

       class WiseObject(Object):
           "An object speaking when someone looks at it"
           def at_object_creation(self):
               "Called when object is first created"
               self.db.wise_texts = \
                      ["Stones have feelings too.",
                       "To live like a stone is to not have lived at all.",
                       "The world is like a rock of chocolate."]

           def return_appearance(self, looker):
               "Called by the look command"
               string = super(WiseObject, self).return_appearance(looker)
               wisewords = "\n\n%s looks back at you and says: '%s'" 
               wisewords = wisewords % (self.key, choice(self.db.wise_texts))
               return string + wisewords

#. Check your code for bugs. Tracebacks will appear on your command line
   or log. If you have a grave Syntax Error in your code, the source
   file itself will fail to load which can cause issues with the entire
   cmdset. If so, fix your bug and `reload the server from the command
   line`_ (noone will be disconnected by doing this).
#. Use ``@create/drop stone:wiseobject.WiseObject`` to create a
   talkative stone. If the @create command spits out a warning or cannot
   find the typeclass (it will tell you which paths it searched),
   re-check your code for bugs and that you gave the correct path. The
   ``@create`` command starts looking for Typeclasses in
   ``game/gamesrc/objects/``.
#. Use ``look stone`` to test. You will see the default description
   (“You see nothing special”) followed by a random message of stony
   wisdom. Use ``@desc stone = This is a wise old stone.`` to make it
   look nicer. See the `Builder Docs`_ for more information.

Where to go from here?
----------------------

There are more `Tutorials`_, including one for building a `whole little
MUSH-like game`_ - that is instructive also if you have no interest in
MUSHes per se. A good idea is to also get onto the `IRC chat`_ and the
`mailing list`_ to get in touch with the community and other developers.

.. _Getting Started: Getting%20Started.html
.. _Coding Introduction: Coding%20Introduction.html
.. _The Settings File: The-Settings-File.html
.. _Reload: Start-Stop-Reload.html
.. _Scripts: Scripts.html
.. _command set: Command-Sets.html
.. _Connection Screen: Connection-Screen.html
.. _reset your database: Updating-Your-Game.html
.. _Tutorials: Tutorials.html
.. _Attributes: Attributes.html
.. _Object Typeclass tutorial: Adding%20Object%20Typeclass%20tutorial
.. _Typeclasses: Typeclasses.html
.. _command: Commands.html
.. _Adding a Command tutorial: Adding-Command-Tutorial.html
.. _Commands: Commands.html
.. _reload the server from the command line: Start-Stop-Reload.html
.. _Builder Docs: Builder-Docs.html
.. _whole little MUSH-like game: Tutorial-for-basic-MUSH-like-game.html
.. _IRC chat: http://webchat.freenode.net/?channels=evennia
.. _mailing list: https://groups.google.com/forum/#!forum/evennia
