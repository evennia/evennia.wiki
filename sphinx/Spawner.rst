Spawner
=======

The *spawner* is a system for defining and creating individual objects
from a base template. It is only designed for use with in-game
`Objects`_, not any other type of entity.

Using @spawn
------------

The spawner can be used from inside the game by use of the Builder-only
``@spawn`` command:

::

    @spawn {"key":"Orc shaman", \
            "typeclass": "game.gamesrc.commands.monsters.Orc", \
            "weapon": "wooden staff", \
            "health": 20}

(The command is all on one line, it’s split here for readability). The
dictionary should be a valid Python dictionary. We refer to this as a
“prototype” containing named “slots”. Each slot is parsed and used to
create the object, much like a blueprint.

The prototype dictionary allows the following (optional) keys and
corresponding values:

-  “key” - the main object identifier. Defaults to “Spawned Object *X*”,
   where *X* is a random integer.
-  “typeclass” - python-path to the typeclass to use, if not set, will
   use ``settings.BASE_OBJECT_TYPECLASS``.
-  “location” - this should be a ``#dbref``. If not specified, the
   object will be created in the same location as the one calling
   ``@spawn``. Can be None if created OOC. Note that if you use the
   spawner functionality in code (see below), no ``location`` will be
   set by default.
-  “home” - a valid
   ``#dbref. Defaults to``\ location\ ``or``\ settings.DEFAULT\_HOME\`
   if location does not exist.
-  “destination” - a valid ``#dbref``. Only used by exits.
-  “permissions” - string or list of permission strings, like
   ``["Players", "may_use_red_door"]``
-  “locks” - a `lock-string`_.
-  “aliases” - string or list of strings for use as aliases,
-  “prototype” - points to the name of a parent prototype dictionary.
   The parent slots are used if not overloaded in this prototype.
   Inheritance will recursively follow the tree until it comes to a
   prototype without the “prototype” property. Be careful to avoid
   inheritance loops! The prototype can also be a list for multiple
   inheritance. Multiple inheritance goes from left to right, with
   rightmost overloading leftmost parent. The parent prototypes are
   pre-defined as global variables in a module set by
   ``settings.PROTOTYPE_MODULES`` (see below).
-  “ndb\_” - sets the value of a non-persistent attribute (“ndb\_” is
   stripped from the name).
-  any other keywords are interpreted as `Attributes`_ and their values.

To have some example prototypes to inherit from, do the following:

-  Copy ``game/gamesrc/world/examples/prototypes.py`` up one level, to
   ``game/gamesrc/world/``.
-  Add the following to ``game/settings.py``:

   .. code:: python

           PROTOTYPE_MODULES = ["game.gamesrc.world.prototypes"]

   You can add prototypes from any number of modules in this way (they
   are added from left to right). All *globally defined dictionaries* in
   these modules (that is, all dictionaries assigned to variables in the
   outermost scope of the module) will be read in and interpreted as
   prototypes. The spawner will import them into a global dictionary
   where the variable names are keys, and so they can be accessed by
   their variable name using the ``prototype`` slot.

In a module the prototype dictionary can be more advanced since you are
not limited to input on the command line. Instead of just giving
``#dbrefs`` you could import and assign objects directly if you wanted
to. Each value can also be a callable to allow for dynamic allocation
and look-up. The callable takes no argument and should return the value
to use for the slot. It will be called every time the prototype is used.

Below is an example of a prototype module (we assume a ``Troll``
typeclass already exists):

.. code:: python

    # a file my_prototypes.py

    from random import randint

    # a base troll creature
    TROLL = {"key": "Troll warrior",
             "typeclass": "game.gamesrc.objects.monsters.Troll",
             "health": lambda:randint(20, 40) # random value between 20-40
             "attacks": ["fists"]
             "resists": ["poison", "cold"]
             "weaknesses": ["fire", "light"],
             "regeneration_speed": 1}

    # A troll with a different weapon
    TROLL_SMASHER = {"prototype": "TROLL",
                     "key": "Troll smasher",               
                     "attacks": ["giant club"]}

    # Troll magic user
    TROLL_SHAMAN = {"prototype": "TROLL",
                    "key": "Troll shaman",
                    "spells": ["ice cone", "poison dart"]}
    # Boss creature
    ELITE_TROLL = {"health": randint(40, 50),
                   "attacks": ["fists", "charge"],
                   "regeneration_speed": 2}
    # Magical boss
    SHAMAN_BOSS = {"prototype": ("TROLL_SHAMAN", "ELITE_TROLL"),
                   "key": "Master shaman"}

    # Shaman with a club
    TROLL_SHAMAN_SMASHER = {"prototype": ("TROLL_SMASHER", "SHAMAN_BOSS"),
                            "key": "Grunt the bone crusher"}

See ``game/gamesrc/world/examples/prototypes.py`` for an example
involving goblins.

(Note how in this example ``ELITE_TROLL`` has no ``prototype`` of its
own. This still makes ``ELITE_TROLL`` useful in order to decorate other
prototypes (like we do for the shaman boss). But if you wanted to create
an ``ELITE_TROLL`` on its own you would get a normal Object and not a
Troll since ``prototype`` is not set to point back to a prototype where
the ``Troll`` typeclass is defined.)

With the above prototypes loaded you could then use ``@spawn`` to easily
add troll shaman from the prototype:

::

    @spawn TROLL_SHAMAN

You could also customize the prototype directly on the command line:

::

    @spawn {"prototype":"TROLL_SHAMAN", key:"Gorat the wise"}

This would spawn a new troll in the same location. It would get the
custom key but otherwise be initialized with all the properties
associated with a ``TROLL_SHAMAN`` (and, by inheritance, that of a
``TROLL`` as well).

If you wanted you could easily expand the ``@spawn`` command idea to
give your builders custom create-commands based on various prototypes.

Using src.utils.spawner()
-------------------------

In code you access the spawner mechanism directly via the call

.. code:: python

        new_objects = src.utils.spawner.spawn(*prototype)

All arguments are prototype dictionaries. The function will return a
matching list of created objects. Note that no ``location`` will be set
automatically when using ``src.utils.spawner.spawn()``, you have to
specify ``location`` explicitly.

By default the spawner looks to ``settings.PROTOTYPE_MODULES`` to
determine which parents are available to use. If you want you can
instead use the ``prototype_modules`` keyword to give a list of modules
to use instead. Finally, calling ``spawn(return_prototypes=True)`` will
only return a dictionary of all the available prototypes from all
modules (no objects will be created, this is useful for information
purposes).

Spawning versus Typeclasses - a discussion
------------------------------------------

The main way to create a custom object in Evennia is to make a
`Typeclass`_. If you haven’t read up on Typeclasses yet, think of them
as normal Python classes that save to the database behind the scenes.
Say you wanted to create a “Goblin” enemy. You could then first create a
``Mobile`` typeclass (this would hold the mob AI and various movement
methods all mobile enemies need). You can then make a ``Troll`` class
inheriting from ``Mobile``. The ``Goblin`` class expands on the Mobile
with special stuff like group AI, the ability to patrol, digging or
whatever functionality goblins need.

But what if all we wanted were small variations to be base Goblin? Say
we want grey-skinned and green-skinned goblins or goblins that can cast
spells? Or maybe we just want individual goblins to have different
weapons? We *could* make subclasses of ``Goblin``, like
``GreySkinnedGoblin`` and ``GoblinWieldingClub`` but that seems a bit
excessive (and a lot of code for every little thing). Using classes can
also be unpractical when it comes to inheritance - what if we want a
grey-skinned troll shaman wielding a spear?

This is what the spawner is meant for - customizing and easily make
individualized objects that are of the same rough type yet are still not
identical. You could easily set up prototype modules for creating a wide
range of different object instances. We have only used creatures and
monsters as examples here, you could of course also spawn a varied
selection of flowers, cutlery or armor pieces instead.

.. _Objects: Objects.html
.. _lock-string: Locks.html
.. _Attributes: Attributes.html
.. _Typeclass: Typeclasses.html
