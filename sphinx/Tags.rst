Tags
====

| A common task of a game designer is to organize and find groups of
| objects and do operations on them. A classic example is to have a
| weather script affect all “outside” rooms. Another would be for a
| player casting a magic spell that affects every location “in the
dungeon”, but not those “outside”. Another would be to quickly find
| everyone joined with a particular guild or everyone currently dead.

| *Tags* are database entities intended just for the task of marking
| (“tagging”) objects in order to organize them.

| In Evennia, Tags are also used to implement ``Aliases`` (alternative
names
| for objects) and ``Permissions`` (simple strings for `Locks`_ to
| check for.

Properties of Tags (and Aliases and Permissions)
------------------------------------------------

| Tags are *unique*. This means that there is only ever one Tag object
| with a given key and category. When Tags are assigned to game
| entities, these entities are actually sharing the same Tag. You are
| generally not supposed to use Tags for storing information about a
| single object. If you find yourself using a different Tag for every
| object then you should consider using an `Attribute`_
| instead. Tags a a lot more limited than Attributes but this also makes
| them very quick to lookup in the database - this is the whole point.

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
   to hold info about the group of entities the Tag is tagging -
   possibly used for contextual help. It is not used by default.

There are also two special properties. These should usually not need to
be changed or set, it is used internally by Evennia to implement various
other uses it makes of the ``Tag`` object:

-  **model** - this holds a *natural-key* description of the model
   object that this tag deals with, on the form
   *application.modelclass*, for example ``objects.objectdb``. It used
   by the TagHandler of each entity type for organizing the data behind
   the scenes.
-  **tagtype** - this is a “top-level category” of sorts for the inbuilt
   children of Tags, namely *Aliases* and *Permissions*. The Taghandlers
   using this special field are especially intended to free up the
   *category* property for any use you desire.

Using Tags
----------

| You can tag `Objects`_, `Players`_, `Scripts`_
| and `Channels`_. General tags are added by the *Taghandler*.
| This is simply a property ``tags`` on the relevant entity:

.. code:: python

         mychair.tags.add("furniture")
         myroom.tags.add("dungeon#01")
         myscript.tags.add("weather", category="climate")
         myplayer.tags.add("guestaccount")

| The taghandler allows you to ``add``, ``remove`` the tags on the
| respective object using the name. The ``Tag`` objects are not deleted
| doing this, but are just disconnected from the object, making these
| very quick operations. The ``clear`` method removes (disconnects) all
| Tags from the object. You can also use the default ``@tag`` command:

::

     @tag mychair = furniture

This will creates a Tag behind the scenes, or re-use an existing one.

| A main use of Tag is to use it to search objects. You can retrieve all
| objects with a given Tag like this in code:

.. code:: python

         import evennia
         objs = evennia.search_tag("furniture")

or

::

     @tag/search furniture

| This searches for `Objects`_. There are also search methods
| for searching for the other entities, like ``search_tag_channel`` or
| ``search_tag_player``.

Using Aliases and Permissions
-----------------------------

| Aliases are implemented using Tag handlers that simply save Tags with
a
| different ``tagtype``. These, handlers are named logically ``aliases``
| and ``permissions`` on all Objects. They are used in the same way as
Tags above:

.. code:: python

        boy.aliases.add("rascal")
        boy.permissions.add("Builders")
        boy.permissions.remove("Builders)

        all_aliases = boy.aliases.all()

| and so on. The only difference between them and what the handler
| ``tags`` does is that they use the ``tagattr`` database field to
separate
| themselves from each other and from the base Tags.

Using Tag categories
--------------------

| Generally, tags are enough on their own for grouping objects. Having
| no tag category is perfectly fine and the normal operation. Simply
| adding a new Tag for grouping objects is often better than making a
| new category. So think hard on if you really need to categorize your
| Tags.

| That said, tag categories can be useful if you build some game system
| that uses tags and you want to make sure to *only* find those tags
| when searching. An example of this is found in the `Zones tutorial`_.

.. _Locks: Locks.html
.. _Attribute: Attributes.html
.. _Objects: Objects.html
.. _Players: Players.html
.. _Scripts: Scripts.html
.. _Channels: Comms
.. _Zones tutorial: Zones.html
