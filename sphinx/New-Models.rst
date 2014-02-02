*Note: This is considered an advanced topic.*

Evennia offers many convenient ways to store object data, such as via
Attributes or Scripts. This is sufficient for most use cases. But if you
aim to build a large stand-alone system, trying to squeeze your storage
requirements into those may be more complex than you bargain for.
Examples may be different forms of logging, such as wanting to store and
maintain player statistics for every command called, or tracking the
flow of money across a game-wide economic system. Storage for those may
be easier to handle by adding your own database model.

Adding a new database model
---------------------------

SQL-type databases (which is what Evennia supports) are basically highly
optimized systems for retrieving text stored in tables. A table may look
like this

.. code:: python

         id | db_key    | db_typeclass_path             | db_permissions  ...
        ---------------------------------------------------------------------
         1  |  Griatch  | src.objects.objects.Character | Immortals       ...
         2  |  Rock     | src.objects.objects.Object    | None            ...

Each line is considerably longer in your database. Each column is
referred to as a “field” and every row is a separate object. You can
check this out for yourself. If you use the default sqlite3 database, go
to ``game/`` and run

::

     python manage.py dbshell

You will drop into the database shell. While there, try:

::

     sqlite> .help       # view help
     sqlite> .tables     # view all tables
       # show the table field names for objects_objectdb
     sqlite> .schema objects_objectdb    
       # show the first row from the objects_objectdb table
     sqlite> select * from objects_objectdb limit 1;  
     sqlite> .exit         

Evennia uses `Django`_, which abstracts away the database SQL
manipulation and allows you to search and manipulate your database in
Python. Evennia hides much of this for you but you can also use it
directly.

Here is how you add a new database table:

#. Change directory to where you want to write your new code (this is
   *not* where the database data will be stored, just where you define
   the new table). Someplace under ``game/gamesrc/`` is recommended.
#. In Django lingo, we will create a new “application” - a subsystem
   under the main Evennia program. For this example we’ll call it
   “myapp”. Run the following (you need to have run the steps in
   `Getting Started`_ first):

   ::

       ../manage.py startapp myapp

#. A new folder ``myapp`` is created where you currently stand. It
   contains a few empty default files. What we are interested in for now
   is ``models.py``.
#. In ``models.py`` you define your model(s). Each model will be a table
   in the database. See the next section.
#. To your ``game/settings.py``\ file, add this line:
    INSTALLED\_APPS = INSTALLED\_APPS + (“gamesrc.myapp”, )
#. Run

   ::

       manage.py syncdb

Your new database table has been added.

Defining your models
--------------------

A Django *model* is the Python representation of a database table. It
can be handled like any other Python class. It defines *fields* on
itself, objects of a special type. These become the “columns” of the
database table. Finally, you create new instances of the model to add
new rows to the database.

We won’t describe all aspects of Django models here, for that we refer
to the vast `Django documentation`_ on the subject. Here is a (very)
brief example:

.. code:: python

         from django.db import models
        
         class MyDataStore(models.Model):
             "A simple model for storing some data"
        
             db_key = models.CharField(max_length=80, db_index=True)
             db_category = models.CharField(max_length=80, null=True, blank=True)
             db_text = models.TextField(null=True, blank=True)

We create three fields, two character fields of limited length and one
text field which has no maximum length (you don’t *have* to start their
names with ``db_``, this is an Evennia convention). The ``db_index``
argument creates a *database index* for this field, which allows quicker
lookups. The ``null=True`` and ``blank=True`` keywords means that these
fields may be left empty without the database complaining (see django
docs for more info).

Creating a new model instance
-----------------------------

To create a new row in your table, you instantiate the model and then
call its \`save()’ method:

.. code:: python

         from game.gamesrc.myapp import MyDataStore
        
         new_datastore = MyDataStore(db_key="LargeSword",
                                     db_category="weapons",
                                     db_text="This is a huge weapon!")
         # this is required to actually create the row in the database!
         new_datastore.save()

*Note that Typeclassed Evennia database models (Players, Scripts and
Objects) cannot be instantiated like this but must be created via
``ev.create_object()`` etc in order to properly set up the Typeclass
system behind the scenes. Note also that Evennia wraps all its fields in
a way so that you don’t have to call ``save()``\ explicitly on them -
for example the ``db_key`` field has a wrapper ``key`` that saves (and
does a few other things) automatically for you. In raw Django you have
to save explicitly.*

Searching for your models
-------------------------

To search your new custom database table you need to use its database
*manager* to build a *query*. This is how you would do it in code:

.. code:: python

         from game.gamesrc.myapp import MyDataStore
        
         # get all datastore objects exactly matching a given key
         matches = MyDataStore.objects.filter(db_key="LargeSword") 
         # get all datastore objects with a key containing "sword"
         # and having the category "weapons" (both ignoring upper/lower case)
         matches2 = MyDataStore.objects.filter(db_key__icontains="sword", 
                                               db_category__iequals="weapons")
         # show the matching data (e.g. inside a command)
         for match in matches2:
            self.caller.msg(match.db_text)

See the `Django query documentation`_ for a lot more information about
querying the database.

Caveats with database models
----------------------------

If you were to store any extra, non-field data on your model, be warned
that this will most likely not remain next time you retrieve the model -
even if you are loading the same database instance. Django can at any
time throw away the old instance and load a new one. So if you do

.. code:: python

        matches = MyDataStore.objects.filter(db_key="SmallShield")
        shield = matches[# assuming anything was found
        shield.cracked = True

And then later do

.. code:: python

        matches = MyDataStore.objects.filter(db_key="SmallShield")
        shield = matches[0](0]) # assuming anything was found
        print shield.cracked

you will find that you will get an ``AttributeError`` for not finding
the “cracked” property.

Evennia depends heavily on on-model handlers and other memory-persistent
features (especially for its typeclasses). So we work around this by
caching our models in memory using something called *idmapper*. Using
idmapper, the above example would work fine and you could retrieve your
“cracked” property at any time (well, at least until you restarted the
server). This is both more intuitive and more memory efficient per
object. The drawback is that it uses more memory overall since we have
to keep the reference in memory once we have loaded it from the
database. For something like a very commonly updating log this is not
suitable.

It is easy for your models to switch to supporting idmapper if you so
desire. You just have to have your model classes inherit from
``src.utils.idmapper.models.SharedMemoryModel`` instead of from the
default ``django.db import models.Model``.

.. _Django: https://docs.djangoproject.com
.. _Getting Started: Getting-Started.html
.. _Django documentation: https://docs.djangoproject.com/en/1.5/topics/db/models/
.. _Django query documentation: https://docs.djangoproject.com/en/1.5/topics/db/queries/
