Typeclasses
===========

How do you represent different objects in a game? What makes a bear
different from a stone, a character different from a house or a AI
script different from a script handling light and darkness? How do you
store such differences in the database? One way would be to create new
database tables for each type. So a bear would have a database field
“claws” and the stone would have fields specifying its weight and colour
… and you’d soon go crazy with making custom database manipulations for
all infinite combinations.

Evennia instead uses very generic and simple database models and
“decorates” these with normal Python classes that specify their
functionality. Using Python classes means you get all the flexibility of
Python object management for free.

There are four main game ‘entities’ in Evennia that are what we call
*typeclassed*. They are `Players`_, `Objects`_, `Scripts`_ and
`Channels`_. This means that they are *almost* normal Python classes -
they behave and can be inherited from etc just like normal Python
classes. But whenever they store data they are infact transparently
storing this data into the database.

|Typeclasses illustrated|

In the above diagram, three of the Typeclassed entities shown are
connected to a *database model*. This handles all database interaction
for you without you needing to worry. The database model class is not
changing. But the Typeclass connected to it *can*. The typeclass roots
(Object, Script and Player) can have any number of subclasses to
describe various objects - above are some examples from the default
distribution.

The good news is that you should only need to worry about the typeclass
level, not about what happens behind the scenes with the database.

It’s easy to work with Typeclasses - just create a new class inheriting
from one of the base Typeclasses:

.. code:: python

        from ev import Object
        
        class Furniture(Object):
            # this defines what 'furniture' is

Properties available to all typeclassed entities (Players, Objects, Scripts, Channels)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

All typeclassed entities share a few very useful properties and methods.

-  ``key`` - the main identifier for the entity, say ‘Rose’, ‘myscript’
   or ‘Paul’. ``name`` is an alias that can also be used.
-  ``date_created`` - time stamp when this object was created.
-  ``locks`` - the `LockHandler`_ that manages access restrictions. Use
   ``locks.add()``, ``locks.get()`` etc.
-  ``tags`` - the `TagHandler`_ that handles tagging. Use
   ``tags.add()? ,``\ tags.get()\` etc.
-  ``attributes`` - the `AttributeHandler`_ that manages Attributes on
   the object. Use ``attributes.add()`` etc.
-  ``nattributes`` - the `Non-peristent AttributeHandler`_\ \` for
   attributes not saved in the database.
-  ``dbref`` - the database id (database ref) of the object. This is a
   unique integer. You can usually also use ``id``.
-  ``is_typeclass(typeclass, exact=False)`` - Checks if this object has
   a typeclass matching the one given. If exact is False, it will accept
   parents matching as well.
-  ``delete()`` - Deletes the object
-  ``swap_typeclass(new_typeclass, clean_attributes=False, no_default=True)``
   - this will swap the object to another typeclass. You may choose to
   clean out all attributes (this may be necessary if the new typeclass
   is very different from the old one). The ``no_default`` dictates what
   happens if the swap fails - if set it will revert back to the
   pre-swap typeclass, otherwise it will fall back to the default class
   as defined in your settings file.

There are three further properties that warrant special mention:

-  ``db`` (DataBase) - this is a shortcut to the `AttributeHandler`_,
   allowing you to save new attributes using the convenient form
   ``obj.db.attrname = attrvalue``.
-  ``ndb`` (NotDataBase) - this is equivalent to the functionality of
   ``db`` but is used to store *non-persistent* data using the
   Non-persistent AttributeHandler. (i.e. data that will be lost on
   server restart).
-  ``typeclass`` - this is a self-reference to the typeclass. You can
   always use it to make sure that the object you have is the typeclass
   and not the database object.
-  ``dbobj`` - this is a reference to the *Database object* connected to
   this typeclass (reversely, ``dbobj.typeclass`` is a reference back to
   this very typeclass).

Each of the typeclassed entities then extend this list with their own
properties. Go to the respective pages for `Objects`_, `Scripts`_,
`Players`_ and `Channels <Comms>`__ for more info.

Overloading hooks
~~~~~~~~~~~~~~~~~

There are two types of hook methods that users may overload on
typeclassed entities. Most of Evennia’s hooks are defined only on the
typeclass level, such as ``at_traverse()``. There are also a few
important underlying hooks (especially hooks that call other hooks) that
are defined directly on the database models, such as ``objectdb.msg()``.
To avoid confusion, this is how this overloading works (for these
examples, ``object`` is an instantiated typeclass and ``dbobject`` is
the database model):

-  For hooks *only* existing on the typeclass (such as ``at_traverse``),
   doing ``dbobject.at_traverse()`` is the same thing as doing
   ``object.at_traverse()``. This is the most common case.
-  For method like ``msg()`` which are originally defined on the
   database object, you need to be a little more careful. If you
   overload ``msg()`` on the typeclass, doing ``object.msg()`` will
   access your overloaded version. However, doing ``dbobject.msg()``
   will access the original database-model version of ``msg()`` and not
   the overloaded one. This is usually not an problem unless you are
   unsure about what object type you have (typeclass or database model).
   In that case you may want to make a habit of explicitly using
   ``obj.typeclass.msg()`` or ``obj.dbobj.msg()`` to guarantee which
   version of ``msg()`` you get.

Things to remember when using TypeClasses
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Typeclasses *mostly* behave like normal Python classes - you can
add/overload custom methods and inherit your own classes from them -
most things you’d expect to be able to do with a Python class. There are
a few things that you need to remember however:

-  Create new instances of typeclasses using ``ev.create_*`` instead of
   just initializing the typeclass. So use
   ``ev.create_object(MyTypeclass, ...)`` to create a new object of the
   type ``MyTypeclass``. Doing ``obj = MyTypeclass()`` will not work.
-  Evennia will look for and call especially named *hook methods* on the
   typeclass in different situations. Just define a new method on the
   class named correctly and Evennia will call it appropriately. Hooks
   are your main way to interact with the server. Available hook methods
   are listed in the respective base modules in ``game/gamesrc/``.
-  Don’t use the normal ``__init__()`` to set up your typeclass. It is
   used by Evennia to set up the mechanics of the Typeclass system. Use
   the designated hook method instead, such as ``at_object_creation()``,
   ``at_player_creation()`` or ``at_script_creation()``.
-  Don’t re-implement the python special class methods
   ``__setattr__()``, ``__getattribute__()`` and ``__delattr__()``.
   These are used extensively by the Typeclass system.
-  Some property names cannot be assigned to a Typeclassed entity due to
   being used for internal Typeclass operations. If you try, you will
   get an error. These property names are *id*, *dbobj*, *db*, *ndb*,
   *objects*, *typeclass*, *attr*, *save* and *delete*.
-  Even if they are not explicitly protected, you should not redefine
   the “type” of the default typeclass properties listed above and on
   each typeclassed entity (such as trying to store an integer in the
   ``key`` property). These properties are often called by the engine
   expecting a certain type of return, and some are even tied directly
   to the database and will thus return errors if given a value of the
   wrong type.
-  *Advanced note*: If you are doing advanced coding you might (very
   rarely) find that overloading ``__init__``, ``_setattr__`` etc allows
   for some functionality not possible with hooks alone. You *can* do it
   if you know what you are doing, but you *must* then remember to use
   Python’s built-in function ``super()`` to call the parent method too,
   or you *will* crash the server! You have been warned.

How typeclasses actually work
-----------------------------

*This is considered an advanced section. Skip it on your first
read-through unless you are really interested in what’s going on under
the hood.*

All typeclassed entities actually consist of two (three) parts:

-  The *Typeclass* (a normal Python class with customized get/set
   behaviour)
-  The *Database model* (Django model)
-  (`Attributes`_)

| The *Typeclass* is an almost normal Python class, and holds all the
flexibility of such a class.
| This is what makes the class special, some of which was already
mentioned above:

-  It inherits from ``src.typeclasses.typeclass.TypeClass``.
-  ``__init__()`` is reserved for various custom startup procedures.
-  It always initiates a property ``dbobj`` that points to a *Database
   model*.
-  It redefines python’s normal ``__getattribute__()``,
   ``__setattr__()`` and ``__delattr__`` on itself to relay all data on
   itself to/from ``dbobj`` (i.e. to/from the database model).

| The related *Database model* in turn communicates data in and out of
the the database.
| The Database model holds the following (typeclass-related) features:

-  It inherits from ``src.typeclasses.models.TypedObject`` (this
   actually implements a `idmapper`_-type model. If that doesn’t mean
   anything to you, never mind).
-  It has a field ``typelclass_path`` that gives the python path to the
   *Typeclass* associated with this particular model instance.
-  It has a property *typeclass* that dynamically imports and loads the
   *Typeclass* from ``typeclass_path``, and assigns itself to the
   Typeclass’ ``dbobj`` property.
-  It redefines ``__getattribute__()`` to search its typeclass too,
   while avoiding loops. This means you can search either object and
   find also data stored on the other.

The *Attributes* are not really part of the typeclass scheme per se, but
are very important for saving data without having to change the database
object itself. They are covered in a separate entry `here`_.

Why split it like this?
~~~~~~~~~~~~~~~~~~~~~~~

| The *Database model* (Django model) allows for saving data to the
database and is a great place for
| storing persistent data an object might need during and between
sessions. But it is not suitable
| for representing all the various objects a game needs. You *don’t*
want to have to redefine a new
| database representation just because a ``CarObject`` needs to look and
behave differently than
| a ``ChairObject``. So instead we keep the database model pretty
“generic”, and
| only put database Fields on it that we know that *all* objects would
need (or that require fast and regular database searches). Examples of
such fields are “key” and “location”.

| Enter the *Typeclass*. For lack of a better word, a typeclass
| “decorates” a Django database model. Through the re-definition of the
| class’ get/set methods, the typeclass constantly communicates behind
| the scenes with the Django model. The beauty of it is that this is all
hidden from you, the
| coder. As long as you don’t overwrite the few magic methods listed
above you can deal with the
| typeclass almost as you would any normal Python
| class. You can extend it, inherit from it, and so on, mostly without
caring that it is
| infact hiding a full persistent database representation. So you can
now create a typeclass-class *Flowers* and then inherit a bunch of other
typeclass-classes from that one, like *Rose*, *Tulip*, *Sunflower*. As
your classes are instantiated they will each secretly carry a reference
to a database model to which all data *actually* goes. We, however, can
treat the two as if they where one.

Below is a schematic of the database/typeclass structure.

|Detail of typeclass structure|

Let’s see how object creation looks like in an example.

#. We have defined a Typeclass called *Rose* in
   ``game.gamesrc.objects.flower.Rose``. It inherits from
   ``game.gamesrc.objects.baseobjects.Object``, which is a grandchild of
   ``src.typeclasses.typeclass.TypeClass``. So the rose a typeclassed
   object, just as it should be.
#. Using a command we create a new *Rose* instance *!RedRose* (e.g. with
   ``@create redrose:flowers.Rose``).
#. A new database model is created and given the key *!RedRose*. Since
   this is an `Objects <Object>`__ typeclass (rather than a Script or
   Player), the database model used is ``src.objects.models.ObjectDB``,
   which inherits directly from ``src.typeclasses.models.TypedObject``).
#. This new Django-model instance receives the python-path to the *Rose*
   typeclass and stores it as a string on itself (in a database field
   ``typeclass_path``). When the server restarts in the future, the
   database model will restart from this point.
#. The database model next *imports* the Typeclass from its stored path
   and creates a new instance of it in memory. It stores a reference to
   this instance of *Rose* (*!RedRose*)in a property called
   ``typeclass``.
#. As *Rose* is instantiated, its ``__init__()`` method is called. What
   this does it to make sure to store the back-reference to the Django
   model on our new *Rose* instance. This back-reference is called
   ``dbobj``.
#. The creation method next runs the relevant startup hooks on the
   typeclass, such as ``at_object_creation()``.

Using the ``.db`` operator of Typeclasses will store Attributes of the
right type in the database. So ``RedRose.db.thorns = True`` will create
a new Attribute named “thorns” where the boolean value ``True`` will be
stored.

On the other hand, storing RedRose.thorns will just store the data as a
normal property (the Typeclass will actually transparently relay this so
it’s always stored on the database model). Due to caching reasons but
also for the sake of clarity and readability, it’s strongly recommended
that you store temporary variables using the ``ndb`` operator, such as
``RedRose.ndb.newly_planted=True``.

In the opposite direction, reading properties can also mean accessing
methods that you want to overload. For example, the ``ObjectDB``
database model holds a method ``msg`` that you might want to overload
with your own version.

So accessing ``RedRose.msg`` will *first* search the RedRose typeclass
to see if it holds a custom ``msg`` and only if it fails it will
continue on to search the properties on the database object. An example
of a Typeclass overloading ``msg`` is found
`here <CommandPrompt#Prompt_on_the_same_line>`__. This is another good
reason for using ``db/ndb`` handlers - they make it clear if you are
creating/reading an Attribute and is not trying to access a method on
the class.

Here is a diagram exemplifying Attribute access:

|Attribute access|

Caveats of the typeclass system
-------------------------------

While there are many advantages to the typeclass system over working
with Django models directly, there are also some caveats to remember.

Be careful when not using Evennia’s search and create methods. Almost
all code in evennia (including default commands) assume that what is
returned from searches or creates are Typeclasses, not Django models
(i.e. the first of the two in the pair). This is what you get if you use
any of the model manager methods, and also the create/search functions
in ``src.utils.create`` and ``src.utils.search``. Old Django-gurus will
find it tempting to use Django’s in-build database query methods, such
as ``ObjectDB.objects.filter()`` to get data. This works, but the result
will then of course *not* be a typeclass but a Django model object (a
query). You can easily convert between them with ``dbobj.typeclass`` and
``typeclass.dbobj``, but you should be aware of this distinction.

.. code:: python

        # custom evennia manager method. This returns the typeclass.
        obj = ObjectDB.objects.get_id(1)
        # standard Django. Returns a Django model object. 
        obj = ObjectDB.objects.get(1)

Even more important to know for Django affectionados: Evennia’s custom
methods return *lists* where you with normal Django methods would expect
``Query`` objects (e.g. from the ``filter()`` method). As long as you
don’t confuse what result type you are dealing with (for example you
cannot ‘link’ ``list``\ s together the way you can ``Querysets``), you
should be fine.

Read the ``manager.py`` files in each relevant folder under ``src/`` to
see which database access methods are available.

.. _Players: Players.html
.. _Objects: Objects.html
.. _Scripts: Scripts.html
.. _Channels: Communications#Channels
.. _LockHandler: Locks.html
.. _TagHandler: Tags.html
.. _AttributeHandler: Attributes.html
.. _Non-peristent AttributeHandler: Attributes.html
.. _Attributes: Attributes.html
.. _idmapper: http://github.com/dcramer/django-idmapper
.. _here: Attributes.html

.. |Typeclasses illustrated| image:: https://lh4.googleusercontent.com/-jMrRjLRQiHA/UZIKiDgGECI/AAAAAAAAB3Y/YUzHZlgVFTY/w480-h282-no/typeclasses_overview.png
.. |Detail of typeclass structure| image:: https://lh4.googleusercontent.com/-HNUhh6xCYpY/UZISHoSucxI/AAAAAAAAB4I/2ThUbuAbosg/w865-h634-no/typeclasses2a.png
.. |Attribute access| image:: https://lh5.googleusercontent.com/-oCqy1f1ZFRA/UZIWeg0ll8I/AAAAAAAAB4g/-ewUvQ439y4/w681-h634-no/typeclasses2.png
