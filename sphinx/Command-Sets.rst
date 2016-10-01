Command Sets
============

Command Sets are intimately linked with `Commands`_ and you should be
familiar with Commands before reading this page. The two pages were
split for ease of reading.

A *Command Set* (often referred to as a CmdSet or cmdset) is the basic
unit for storing one or more *Commands*. A given Command can go into any
number of different command sets. Storing Command classes in a command
set is the *only* way to make the commands available to use in your
game.

When storing a CmdSet on an object, will you make the commands in that
command set available to the object or (with a flag set) to objects in
the same room.

An example is the default command set stored on new Characters. This
command set contains all the useful commands, from ``look`` and
``inventory`` to ``@dig`` and ``@reload`` (`permissions`_ then limit
which players may use them, but that’s a separate topic).

    Important: Commands are identified uniquely by key *or* alias (see
    `Commands`_). If any overlap exists, two commands are considered
    identical. Adding a Command to a command set that already has an
    identical command will *overload* the previous command. This is very
    important in order to easily overload default Evennia commands with
    your own, but you need be aware of this or you may accidentally
    “hide” your own command in your command set because you add a new
    one that happen to have a matching alias.

Another example would be a ``Window`` object that has a cmdset with two
commands in it: ``look through window`` and ``open window``. The command
set would be visible to players in the room with the window, allowing
them to use those commands only there. You could imagine all sorts of
clever uses of this, like a ``Television`` object which had multiple
commands for looking at it, switching channels and so on.

CmdSets can be stored either on game `Sessions`_, `Objects`_ or on
`Players`_. There is also a special (Session-) command set used when
Players are not yet logged into the game.

If you want a quick start into defining your first commands and use them
with command sets, you can head over to the `Adding Command Tutorial`_
which steps through things without the explanations.

Command Sets searched
---------------------

When a user issues a command, it is matched against the `merged`_
command sets available to the player at the moment. Which those are may
change at any time (such as when the player walks into the room with the
``Window`` object described earlier).

The currently valid command sets are collected from the following
sources:

-  The active cmdset on the Character object
-  The cmdsets of objects carried by the Character
-  The cmdset of the current location
-  The cmdset(s) of objects in the current location (this includes
   exits). Note that an object does not need to share its commands with
   its surroundings. This is controlled by its ``call`` `lock`_. For
   example, `Character objects`_ defaults to ``call:false()`` so that
   their command sets can only be accessed by themselves, not by other
   objects around them. Another example might be ``call:inside()`` to
   only make their commands available to objects inside them, or
   ``cmd:holds()`` to make their commands available only if they are
   held.
-  The cmdset defined on the `Player`_ object controlling the character
   (we use the “Character” object as an example above, but since
   Characters are just normal Objects, this lookup is true for any
   object. An NPC or a Flower pot have commands made available to them
   in the same way).
-  The `channel`_ commandset if any channels are available

They are merged together according to their respective *priority order*
discussed further down.

Default command sets
--------------------

Evennia comes with four default cmdsets, used at different parts of the
game or together. You can freely add more cmdsets and/or expand on these
as you see fit. The “merge priority” below is important when joining
cmdsets together: For merging a cmdset onto one set and not another, you
need to let your new set have a priority between the two. See further
down for more explanations.

-  *DefaultSession*
    (``mygame.commands.default_cmdsets.SessionCmdSet`` - this is stored
   on the `Sessions`_ once authenticated. This command set holds no
   commands by default. It is meant to hold session-specific OOC things,
   such as character-creation systems. The default to use is set by
   ``settings.CMDSET_SESSION``. This command set has a merge priority of
   ``-20``.
-  *DefaultPlayer* (``mygame.commands.default_cmdsets.PlayerCmdSet``)
   this is stored on the `Player`_ and contains account-centric OOC
   commands, such as the commands for sending text to channels or admin
   commands for staff. It is set by ``settings.CMDSET_PLAYER``. Its
   merge priority is ``-10``.
-  *DefaultCharacter*
   (``mygame.commands.default_cmdsets.CharacterCmdSet``) - this is
   finally stored on Character objects and holds all IC commands
   available to that Character. This is the biggest cmdset. For it to be
   available to the player, the Character must be puppeted. The cmdset
   to use is set by ``settings.CMDSET_CHARACTER``. Its merge priority is
   ``0``.
-  *DefaultUnloggedin*
   (``mygame.commands.default_cmdsets.UnloggedinCmdSet``) - this cmdset
   holds the commands used before you have authenticated to the server,
   such as the login screen, connect, create character and so on. You
   can change the path to this set in ``settings.CMDSET_UNLOGGEDIN``.
   This set is never merged together with the other sets so the merge
   priority (``0``) is not that relevant unless you want to expand the
   unlogged-in experience.

Except for the unloggedin cmdset, cmdsets stored on these various levels
are merged “downward” in the connection hierarchy. So when merging (with
the same priority), Session cmdsets are merged first, followed by Player
and finally Character (so Character command overrule Player commands
which overrule Session commands as it were). See the next section for
details about merge rules.

Defining Command Sets
---------------------

A CmdSet is, as most things in Evennia, defined as a Python class
inheriting from the correct parent (``evennia.CmdSet``, which is a
shortcut to ``evennia.commands.cmdset.CmdSet``). The CmdSet class only
needs to define one method, called ``at_cmdset_creation()``. All other
class parameters are optional, but are used for more advanced set
manipulation and coding (see the `merge rules`_ section).

.. code:: python

    # file mygame/commands/mycmdset.py

    from evennia import CmdSet

    # this is a theoretical custom module with commands we 
    # created previously: mygame/commands/mycommands.py
    from commands import mycommands

    class MyCmdSet(CmdSet):    
        def at_cmdset_creation(self):
            """
            The only thing this method should need
            to do is to add commands to the set.
            """ 
            self.add(mycommands.MyCommand1())
            self.add(mycommands.MyCommand2())
            self.add(mycommands.MyCommand3())

The CmdSet’s ``add()`` method can also take another CmdSet as input. In
this case all the commands from that CmdSet will be appended to this one
as if you added them line by line:

.. code:: python

        def at_cmdset_creation(): 
            ...
            self.add(AdditionalCmdSet) # adds all command from this set
            ...

If you added your command to an existing cmdset (like to the default
cmdset), that set is already loaded into memory. You need to make the
server aware of the code changes:

::

    @reload 

You should now be able to use the command.

If you created a new, fresh cmdset, this must be added to an object in
order to make the commands within available. A simple way to temporarily
test a cmdset on yourself is use the ``@py`` command to execute a python
snippet:

.. code:: python

    @py self.cmdset.add('commands.mycmdset.MyCmdSet')

This will stay with you until you ``@reset`` or ``@shutdown`` the
server, or you run

.. code:: python

    @py self.cmdset.delete('commands.mycmdset.MyCmdSet')

Above a specific Cmdset class is removed. Calling ``delete`` without
arguments will remove the latest added cmdset.

    Note: Command sets added using ``cmdset.add`` are by default *not*
    persistent in the database.

If you want the cmdset to survive a reload, you can do

::

    @py self.cmdset.add(commands.mycmdset.MyCmdSet, permanent=True)

or you could add the cmdset as the *default* cmdset:

::

    @py self.cmdset.add_default(commands.mycmdset.MyCmdSet)

An object can only have one “default” cmdset (but can also have none).
This is meant as a safe fall-back even if all other cmdsets fail or are
removed. It is always persistent and will not be affected by
``cmdset.delete()``. To remove a default cmdset you must explicitly call
``cmdset.remove_default()``.

Command sets are often added to an object in its ``at_object_creation``
method. For more examples of adding commands, read the `Step by step
tutorial`_. Generally you can customize which command sets are added to
your objects by using ``self.cmdset.add()`` or
``self.cmdset.add_default()``.

Properties on command sets
~~~~~~~~~~~~~~~~~~~~~~~~~~

There are a few extra flags one can set on CmdSets in order to modify
how they work. All are optional and will be set to defaults otherwise.
Since many of these relate to *merging* cmdsets you might want to read
up on `next section`_ for some of these to make sense.

-  ``key`` (string) - an identifier for the cmdset. This is optional but
   should be unique; it is used for display in lists but also to
   identify special merging behaviours using the ``key_mergetype``
   dictionary below. - ``mergetype`` (string) - one of “*Union*”,
   “*Intersect*”, “*Replace*” or “*Remove*”.
-  ``priority`` (int) - This defines the merge order and higher priority
   sets will take priority during merging. This value must be greater or
   equal to ``-100``. Most in-game sets should have priorities between
   ``0`` and ``100``. Evennia default sets have priorities as follows
   (these can be changed if you want a different distribution):

   -  EmptySet: ``-101`` (should be lower than all other sets)
   -  SessionCmdSet: ``-20``
   -  PlayerCmdSet: ``-10``
   -  CharacterCmdSet: ``0``
   -  ExitCmdSet: ``101`` (generally should always be available)
   -  ChannelCmdSet: ``101`` (should usually always be available) -
      since exits never accept arguments, there is no collision between
      exits named the same as a channel even though the commands
      “collide”.

-  ``key_mergetype`` (dict) - a dict of ``key:mergetype`` pairs. This
   allows this cmdset to merge differently with certain named cmdsets.
   If the cmdset to merge with has a ``key`` matching an entry in
   ``key_mergetype``, it will not be merged according to the setting in
   ``mergetype`` but according to the mode in this dict. Please note
   that this is more complex than it may seem due to the `merge order`_
   of command sets. Please review that section before using
   ``key_mergetype``.
-  ``duplicates`` (bool/None default ``None``) - this determines what
   happens when merging same-priority cmdsets containing same-key
   commands together.

   -  ``None`` (default): No duplicates are allowed and the cmdset being
      merged “onto” the old one will take precedence. The result will be
      unique commands. *However*, the system will assume this value to
      be ``True`` for cmdsets on Objects, to avoid dangerous clashes.
      This is usually the safe bet.
   -  ``False``: Like ``None`` except the system will not auto-assume
      any value for cmdsets defined on Objects.
   -  ``True``: Same-named, same-prio commands will merge into the same
      cmdset. This will lead to a multimatch error (the user will get a
      list of possibilities in order to specify which command they
      meant). If this flag is set to ``True``, the merged set can have
      multiple commands with the same key. This will usually lead to
      multi-match errors for the player. This is is useful e.g. for
      on-object cmdsets (example: There is a ``red button`` and a
      ``green button`` in the room. Both have a ``press button``
      command, in cmdsets with the same priority. This flag makes sure
      that just writing ``press button`` will force the Player to define
      just which object’s command was intended).

-  ``no_objs`` this is a flag for the cmdhandler that builds the set of
   commands available at every moment. It tells the handler not to
   include cmdsets from objects around the player (nor from rooms) when
   building the merged set. Exit commands will still be included. This
   flag can have three values:

   -  ``None`` (default): Use the explicit ``True/False`` setting of
      some other cmdset (also lower-prio ones) merged with this one. If
      not set explicitly anywhere, this is the same as ``False``.
   -  ``True``/``False``: Explicitly turn on/off. If Multiple explicit
      settings are merged together, these take precendence in priority
      order.

-  ``no_exits`` - this is a flag for the cmdhandler that builds the set
   of commands available at every moment. It tells the handler not to
   include cmdsets from exits. This flag can have three values:

   -  ``None`` (default): Use the explicit ``True/False`` setting of
      some other cmdset (also lower-prio ones) merged with this one. If
      not set explicitly anywhere, this is the same as ``False``.
   -  ``True``/``False``: Explicitly turn on/off. If Multiple explicit
      settings are merged together, these take precendence in priority
      order.

-  ``no_channels`` (bool) - this is a flag for the cmdhandler that
   builds the set of commands available at every moment. It tells the
   handler not to include cmdsets from available in-game channels. This
   flag can have three values:

   -  ``None`` (default): Use the explicit ``True/False`` setting of
      some other cmdset (also lower-prio ones) merged with this one. If
      not set explicitly anywhere, this is the same as ``False``.
   -  ``True``/``False``: Explicitly turn on/off. If Multiple explicit
      settings are merged together, these take precendence in priority
      order.

Adding and merging command sets
-------------------------------

*Note: This is an advanced topic. It’s very useful to know about, but
you might want to skip it if this is your first time learning about
commands.*

CmdSets have the special ability that they can be *merged* together into
new sets. This would happen if you, for example, did
``object.cmdset.add(MyCmdSet)`` on an object that already had a command
set defined on it. The two sets will be evaluated and a temporary,
*merged set* will be created out of the commands in both sets. Only the
commands in this merged set is from that point available to use.

Which of the ingoing commands end up in the merged set is defined by the
*merge rule* and the relative *priorities* of the two sets. Removing the
latest added set will restore things back to the way it was before the
addition.

| CmdSets are non-destructively stored in a stack inside the cmdset
handler on the object. This stack is parsed to create the “combined”
cmdset active at the moment. CmdSets from other sources are also
included in the merger such as those on objects in the same room (like
buttons to press) or those introduced by state changes (such as when
entering a menu). The cmdsets are all ordered after priority and then
merged together in *reverse order*. That is, the higher priority will be
merged “onto” lower-prio ones. By defining a cmdset with a
merge-priority between that of two other sets, you will make sure it
will be merged in between them.
| The very first cmdset in this stack is called the *Default cmdset* and
is protected from accidental deletion. Running ``obj.cmdset.delete()``
will never delete the default set. Instead one should add new cmdsets on
top of the default to “hide” it, as described below. Use the special
``obj.cmdset.delete_default()`` only if you really know what you are
doing.

CmdSet merging is an advanced feature useful for implementing powerful
game effects. Imagine for example a player entering a dark room. You
don’t want the player to be able to find everything in the room at a
glance - maybe you even want them to have a hard time to find stuff in
their backpack! You can then define a different CmdSet with commands
that override the normal ones. While they are in the dark room, maybe
the ``look`` and ``inv`` commands now just tell the player they cannot
see anything! Another example would be to offer special combat commands
only when the player is in combat. Or when being on a boat. Or when
having taken the super power-up. All this can be done on the fly by
merging command sets.

Merge rules
~~~~~~~~~~~

Basic rule is that command sets are merged in *reverse priority order*.
That is, lower-prio sets are merged first and higher prio sets are
merged “on top” of them. Think of it like a layered cake with the
highest priority on top.

To further understand how sets merge, we need to define some examples.
Let’s call the first command set **A** and the second **B**. We assume
**B** is the command set already active on our object and we will merge
**A** onto **B**. In code terms this would be done by
``object.cdmset.add(A)``. Remember, B is already active on ``object``
from before.

We let the **A** set have higher priority than **B**. A priority is
simply an integer number. As seen in the list above, Evennia’s default
cmdsets have priorities in the range ``-101`` to ``120``. You are
usually safe to use a priority of ``0`` or ``1`` for most game effects.

In our examples, both sets contain a number of commands which we’ll
identify by numbers, like ``A1, A2`` for set **A** and
``B1, B2, B3, B4`` for **B**. So for that example both sets contain
commands with the same keys (or aliases) “1” and “2” (this could for
example be “look” and “get” in the real game), whereas commands 3 and 4
are unique to **B**. To describe a merge between these sets, we would
write ``A1,A2 + B1,B2,B3,B4 = ?`` where ``?`` is a list of commands that
depend on which merge type **A** has, and which relative priorities the
two sets have. By convention, we read this statement as “New command set
**A** is merged onto the old command set **B** to form **?**”.

Below are the available merge types and how they work. Names are partly
borrowed from `Set theory`_.

-  **Union** (default) - The two cmdsets are merged so that as many
   commands as possible from each cmdset ends up in the merged cmdset.
   Same-key commands are merged by priority.

   ::

        # Union
        A1,A2 + B1,B2,B3,B4 = A1,A2,B3,B4 

-  **Intersect** - Only commands found in *both* cmdsets (i.e. which
   have the same keys) end up in the merged cmdset, with the
   higher-priority cmdset replacing the lower one’s commands.

   ::

        # Intersect 
        A1,A3,A5 + B1,B2,B4,B5 = A1,A5

-  **Replace** - The commands of the higher-prio cmdset completely
   replaces the lower-priority cmdset’s commands, regardless of if
   same-key commands exist or not.

   ::

        # Replace
        A1,A3 + B1,B2,B4,B5 = A1,A3

-  **Remove** - The high-priority command sets removes same-key commands
   from the lower-priority cmdset. They are not replaced with anything,
   so this is a sort of filter that prunes the low-prio set using the
   high-prio one as a template.

   ::

        # Remove
        A1,A3 + B1,B2,B3,B4,B5 = B2,B4,B5

Besides ``priority`` and ``mergetype``, a command-set also takes a few
other variables to control how they merge:

-  ``duplicates`` (bool) - determines what happens when two sets of
   equal priority merge. Default is that the new set in the merger (i.e.
   **A** above) automatically takes precedence. But if *duplicates* is
   true, the result will be a merger with more than one of each name
   match. This will usually lead to the player receiving a
   multiple-match error higher up the road, but can be good for things
   like cmdsets on non-player objects in a room, to allow the system to
   warn that more than one ‘ball’ in the room has the same ‘kick’
   command defined on it and offer a chance to select which ball to kick
   … Allowing duplicates only makes sense for *Union* and *Intersect*,
   the setting is ignored for the other mergetypes.
-  ``key_mergetypes`` (dict) - allows the cmdset to define a unique
   mergetype for particular cmdsets, identified by their cmdset ``key``.
   Format is ``{CmdSetkey:mergetype}``. Example:
   ``{'Myevilcmdset','Replace'}`` which would make sure for this set to
   always use ‘Replace’ on the cmdset with the key ``Myevilcmdset``
   only, no matter what the main ``mergetype`` is set to.

    Warning: The ``key_mergetypes`` dictionary *can only work on the
    cmdset we merge onto*. When using ``key_mergetypes`` it is thus
    important to consider the merge priorities - you must make sure that
    you pick a priority *between* the cmdset you want to detect and the
    next higher one, if any. That is, if we define a cmdset with a high
    priority and set it to affect a cmdset that is far down in the merge
    stack, we would not “see” that set when it’s time for us to merge.
    Example: Merge stack is
    ``A(prio=-10), B(prio=-5), C(prio=0), D(prio=5)``. We now merge a
    cmdset ``E(prio=10)`` onto this stack, with a
    ``key_mergetype={"B":"Replace"}``. But priorities dictate that we
    won’t be merged onto B, we will be merged onto E (which is a merger
    of the lower-prio sets at this point). Since we are merging onto E
    and not B, our ``key_mergetype`` directive won’t trigger. To make
    sure it works we must make sure we merge onto B. Setting E’s
    priority to, say, -4 will make sure to merge it onto B and affect it
    appropriately.

More advanced cmdset example:

.. code:: python

    from commands import mycommands

    class MyCmdSet(CmdSet):
        
        key = "MyCmdSet"
        priority = 4
        mergetype = "Replace"
        key_mergetypes = {'MyOtherCmdSet':'Union'}  
        
        def at_cmdset_creation(self):
            """
            The only thing this method should need
            to do is to add commands to the set.
            """     
            self.add(mycommands.MyCommand1())
            self.add(mycommands.MyCommand2())
            self.add(mycommands.MyCommand3())

Assorted notes
~~~~~~~~~~~~~~

It is very important to remember that two commands are compared *both*
by their ``key`` properties *and* by their ``aliases`` properties. If
either keys or one of their aliases match, the two commands are
considered the *same*. So consider these two Commands:

-  A Command with key “kick” and alias “fight”
-  A Command with key “punch” and alias “fight”

During the cmdset merging (which happens all the time since also things
like channel commands and exits are merged in), these two commands will
be considered *identical* since they share alias. It means only one of
them will remain after the merger. Each will also be compared with all
other commands having any combination of the keys and/or aliases “kick”,
“punch” or “fight”.

… So avoid duplicate aliases, it will only cause confusion.

.. _Commands: Commands.html
.. _permissions: Locks#Permissions
.. _Sessions: Sessions.html
.. _Objects: Objects.html
.. _Players: Players.html
.. _Adding Command Tutorial: Adding-Command-Tutorial.html
.. _merged: #adding-and-merging-command-sets
.. _lock: Locks.html
.. _Character objects: Objects.html
.. _Player: Players.html
.. _channel: Communications.html
.. _merge rules: #merge-rules
.. _Step by step tutorial: Adding-Command-Tutorial.html
.. _next section: Command-Sets#Adding_and_merging_command_sets
.. _merge order: #adding-and-merging-command-sets
.. _Set theory: http://en.wikipedia.org/wiki/Set_theory
