A common task of a game designer is to organize and find groups of
objects and do operations on them. A classic example is to have a
weather script affect all outside rooms. Another would be for a player
casting a magic spell that affects every location in the dungeon, but
not those outside. Another would be to quickly find everyone joined with
a particular guild or everyone currently dead.

*Tags* are database entities intended just for the task of marking
(“tagging”) objects in order to organize them.

Properties of Tags
------------------

Tags are *unique*. This means that there is only ever one Tag object
with a given key and category. When Tags are assigned to game entities,
these entities are actually sharing the same Tag. This makes Tags more
limited from e.g. `Attributes`_ which are created anew for each object.
It does however make them very quick to lookup in the database, which is
their entire purpose.

Tags have the following properties, stored in the database:

-  **key** - the name of the Tag. This is the main property to search
   when looking up a Tag.
-  **category** - this category allows for retrieving only specific
   subsets of tags used for different purposes. An example is how
   Evennia handles object aliases - these are simply Tags, with the
   category “alias”.
-  **data** - this is an optional text field with information about the
   tag. Remember that Tags are shared between entities, so this field
   cannot hold any object-specific information. Usually it would be used
   to hold info about the group of entities the Tag is tagging. It is
   not used by default.

Using Tags
----------

You can tag `Objects`_, `Players`_ and `Scripts`_. General tags are
added by the *Taghandler*. This is simply a property ``tags`` on the
relevant entity:

.. code:: python

         mychair.tags.add("furniture")
         myroom.tags.add("dungeon#01")
         myscript.tags.add("weather")
         myplayer.tags.add("guestaccount")

The taghandler allows you to ``add``, ``remove`` and ``clear`` the tags
on the respective object. You can also use the default ``@tag`` command:

::

     @tag mychair = furniture

This will creates a Tag behind the scenes, or re-use an existing one.

You can retrieve all objects with a given Tag like this in code:

.. code:: python

         import ev
         objs = ev.search_tag("furniture")

or

::

     @tag/search furniture

Other Tag handlers
------------------

The Tag is a very useful thing and as such they are used under the hood
to implement *Aliases* and *Permissions*. These are accessed via their
own versons of taghandlers, named logically ``aliases`` and
``permissions``. The only difference between them and what the handler
``tags`` does is that they use e.g. “object\_alias” and
“object\_permission”, “script\_aliases” etc. as the default category of
the Tags they create. As long as you use the handlers this is not
something you need to worry about.

Using Tag categories
--------------------

As mentioned above, the Tag *category* is used to separate the various
types of Tag. The default categories consist of two components, the name
of the entity (script, object or player) and the type (alias,
permission). Here are the default categories:

-  On `Objects`_: ``object_alias, object_permission``
-  On `Players`_: ``player_alias, script_permission``
-  On `Scripts`_: ``script_alias``
-  On `Channels`_: ``channel_alias``

.. _Attributes: Attributes.html
.. _Objects: Objects.html
.. _Players: Players.html
.. _Scripts: Scripts.html
.. _Channels: Communications.html
