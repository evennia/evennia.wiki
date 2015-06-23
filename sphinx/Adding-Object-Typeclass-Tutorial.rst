Adding Object Typeclass Tutorial
================================

Evennia comes with a few very basic classes of in-game entities:

::

    Object
       |
       Character
       Room
       Exit

The more specific object-types are just children of the basic
``DefaultObject`` class (technically these are all `Typeclassed`_
entities, ignore that for now).

For your own game you will most likely want to expand on these very
simple beginnings. It’s normal to want your Characters to have various
attributes. Maybe Rooms should hold extra information or even *all*
Objects in your game should have properties not included in basic
Evennia.

The default classes are defined under ``evennia/objects/objects.py`` but
you can also get to them directly as ``evennia.DefaultObject``,
``evennia.DefaultRoom`` etc.

You will create your own object classes in your own game directory
``mygame/typeclasses/``. This folder contains modules with templates.
You can expand on the ``Object``, ``Room``.

Change Default Rooms, Exits, Character Typeclass
------------------------------------------------

This is the simplest case.

Evennia uses the ``Room``, ``Exit`` and ``Character`` classes found in
the same-named modules under ``mygame/typeclasses/``. By default these
are empty and just implements the default parents from the Evennia
library. Just add the changes you want to these classes and run
``@reload`` to add your new functionality.

Create a new Typeclass
----------------------

Say you want to create a new “Heavy” object-type that characters should
not have the ability to pick up.

#. Edit ``mygame/typeclasses/objects.py`` (you could also create a new
   module there, named something like ``heavy.py`` if you preferred).
#. Create a new class inheriting from ``DefaultObject``. It could look
   something like this:

   .. code:: python

           # end of file mygame/typeclasses/objects.py
           from evennia import DefaultObject

       class Heavy(DefaultObject):
          "Heavy object"
          def at_object_creation(self):
              "Called whenever a new object is created"
              # lock the object down by default
              self.locks.add("get:false()")
              # the default "get" command looks for this Attribute in order
              # to return a customized error message (we just happen to know
              # this, you'd have to look at the code of the 'get' command to
              # find out).
              self.db.get_err_msg = "This is too heavy to pick up."

#. Once you are done, log into the game with a build-capable account and
   do ``@create/drop rock:objects.Heavy`` to drop a new heavy “rock”
   object in your location. Next try to pick it up (``@quell`` yourself
   first if you are a superuser).

Note that the `Locks`_ and `Attribute`_ which are set in the typeclass
could just as well have been set using commands in-game, so this is a
*very* simple example.

Storing data on initialization
------------------------------

The ``at_object_creation`` is only called once, when the object is first
created. This makes it ideal for database-bound things like Attributes.
But sometimes you want to create temporary properties (things that are
not to be stored in the database but still always exist every time the
object is created). Such properties can be initialized in the
``at_init`` method on the object. ``at_init`` is called every time the
object is loaded into memory.

    Note: It’s usually pointless and wasteful to assign database data in
    ``at_init``, since this will hit the database with the same value
    over and over. Put those in ``at_object_creation`` instead.

You are wise to use ``ndb`` (non-database Attributes) to store these
properties, since ndb-properties are protected against being cached out
in various ways and also allows you to list them using various in-game
tools:

.. code:: python

    def at_init(self):
        self.ndb.counter = 0
        self.ndb.mylist = []

    Note: As mentioned in the `Typeclasses`_ documentation, ``at_init``
    replaces the use of the standard ``__init__`` method of typeclasses
    due to how the latter may be called in situations other than you’d
    expect. So use ``at_init`` where you would normally use
    ``__init__``.

Updating existing objects
-------------------------

If you already have some ``Heavy`` objects created and you add a new
``Attribute`` in ``at_object_creation``, you will find that those
existing objects will not have this Attribute. This is not so strange,
since ``at_object_creation`` is only called once, it will not be called
again just because you update it. You need to update existing objects
manually.

If the number of objects is limited, you can use
``@typeclass/force objectname`` to force a re-initialization of the
object. If there are multiple objects you can use ``@py`` to loop over
the objects you need:

::

    @py from typeclasses.objects import Heavy; [obj.at_object_creation() for obj in Heavy.objects.all()]

.. _Typeclassed: Typeclasses.html
.. _Locks: locks
.. _Attribute: Attribute
.. _Typeclasses: Typeclasses.html
