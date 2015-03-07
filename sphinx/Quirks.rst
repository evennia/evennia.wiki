Quirks
======

| This is a list of various quirks or common stumbling blocks that
| people often ask about or report when using (or trying to use)
| Evennia. They are not bugs.

Forgetting to use @reload to see changes to your typeclasses
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Firstly: Reloading the server is a safe and usually quick operation
| which will *not* disconnect any players.

| New users tend to forget this step. When editing source code (such as
| when tweaking typeclasses and commands or adding new commands to
| command sets) you need to either use the in-game ``@reload`` command
or,
| from the command line do ``python evennia.py reload`` before you see
| your changes.

Web admin to create new Player
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| If you use the default login system and are trying to use the Web
admin
| to create a new Player account, you need to consider which
| ``MULTIPLAYER_MODE`` you are in. If you are in ``MULTIPLAYER_MODE``
``0`` or
| ``1``, the login system expects each Player to also have a Character
| object named the same as the Player - there is no character creation
| screen by default. If using the normal mud login screen, a Character
| with the same name is automatically created and connected to your
| Player. From the web interface you must do this manually.

| So, when creating the Player, make sure to also create the Character
| *from the same form* as you create the Player from. This should set
| everything up for you. Otherwise you need to manually set the “player”
| property on the Character and the “character” property on the Player
| to point to each other. You must also set the lockstring of the
| Character to allow the Player to “puppet” this particular character.

Mutable attributes and their connection to the database
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When storing a mutable object (usually a list or a dictionary) in an
Attribute

.. code:: python

         object.db.mylist = [1,2,3] 

| you should know that the connection to the database is retained also
| if you later extract that Attribute into another variable (what is
| stored and retrieved is actually a ``PackedList`` or a ``PackedDict``
that
| works just like their namesakes except they save themselves to the
| database when changed). So if you do

.. code:: python

         alist = object.db.mylist
         alist.append(4)

| this updates the database behind the scenes, so both ``alist`` and
| ``object.db.mylist`` are now ``[1,2,3,4]``

If you don’t want this, convert the mutable object to its normal Python
form.

.. code:: python

         blist = list(object.db.mylist)
         blist.append(4)

| The property ``blist`` is now ``[1,2,3,4]`` whereas
``object.db.mylist``
| remains unchanged. You’d need to explicitly re-assign it to the
``mylist``
| Attribute in order to update the database. If you store nested
| mutables you only need to convert the “outermost” one in order to
| “break” the connection to the database like this. See
| `Attributes`_ for more details.

Commands are matched by name or alias
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| When merging `command sets`_ it’s important to remember that
| command objects are identified *both* by key *or* alias. So if you
| have a command with a key ``look`` and an alias ``ls``, introducing
| another command with a key ``ls`` will be assumed by the system to be
| *identical* to the first one. This usually means merging cmdsets will
| overload one of them depending on priority. Whereas this is logical
| once you know how command objects are handled, it may be confusing if
| you are just looking at the command strings thinking they are parsed
| as-is.

General shakiness of the web admin
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Since focus has been on getting the underlying python core to work
| efficiently, the web admin is not quite as stable nor easy to use as
| we’d like at this point. Also, the web-based html code is, while
| working, not very pretty or clean. These are areas where we’d much
| appreciate getting more input and help.

Known upstream bugs
~~~~~~~~~~~~~~~~~~~

There are no known upstream bugs at this time.

.. _Attributes: Attributes.html
.. _command sets: Commands.html
