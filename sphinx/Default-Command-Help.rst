Default Command Help
====================

*This wiki page is auto-generated. Do not modify, your changes will be
lost.*

| The full set of default Evennia commands currently contains 89
commands in 10 source files.
| Our policy for adding default commands is outlined `here`_. More
information about how
| commands work can be found in the documentation for `Commands`_.

A-Z
---

-  `@about`_ - show Evennia info
-  `@alias`_ - adding permanent aliases for object
-  `@ban`_ - ban a player from the server
-  `@batchcode`_ - build from batch-code file
-  `@batchcommands`_ - build from batch-command file
-  `@boot`_ - kick a player from the server.
-  `@cboot`_ - kick a player from a channel you control
-  `@ccreate`_ - create a new channel
-  `@cdesc`_ - describe a channel you control
-  `@cdestroy`_ - destroy a channel you created
-  `@cemit`_ - send an admin message to a channel you control
-  `@channels`_ - list all channels available to you
-  `@charcreate`_ - create a new character
-  `@clock`_ - change channel locks of a channel you control
-  `@cmdsets`_ - list command sets defined on an object
-  `@color`_ - testing which colors your client support
-  `@copy`_ - copy an object and its properties
-  `@cpattr`_ - copy attributes between objects
-  `@create`_ - create new objects
-  `@cwho`_ - show who is listening to a channel
-  `@delplayer`_ - delete a player from the server
-  `@desc`_ - describe an object
-  `@destroy`_ - permanently delete objects
-  `@dig`_ - build new rooms and connect them to the current location
-  `@editor`_ - Start editor
-  `@emit`_ - admin command for emitting message to multiple objects
-  `@examine`_ - get detailed information about an object
-  `@find`_ - search the database for objects
-  `@help`_ - edit the help database
-  `@home`_ - set an object’s home location
-  `@ic`_ - control an object you have permission to puppet
-  `@irc2chan`_ - link an evennia channel to an external IRC channel
-  `@link`_ - link existing rooms together with exits
-  `@lock`_ - assign a lock definition to an object
-  `@mvattr`_ - move attributes between objects
-  `@name`_ - change the name and/or aliases of an object
-  `@objects`_ - statistics on objects in the database
-  `@ooc`_ - stop puppeting and go ooc
-  `@open`_ - open a new exit from the current room
-  `@option`_ - Set an account option
-  `@password`_ - change your password
-  `@perm`_ - set the permissions of a player/object
-  `@py`_ - execute a snippet of python code
-  `@quell`_ - use character’s permissions instead of player’s
-  `@quit`_ - quit the game
-  `@reload`_ - reload the server
-  `@reset`_ - reset and reboot the server
-  `@rss2chan`_ - link an evennia channel to an external RSS feed
-  `@script`_ - attach a script to an object
-  `@scripts`_ - list and manage all running scripts
-  `@server`_ - show server load and memory statistics
-  `@service`_ - manage system services
-  `@sessions`_ - check your connected session(s)
-  `@set`_ - set attribute on an object or player
-  `@shutdown`_ - stop the server completely
-  `@spawn`_ - spawn objects from prototype
-  `@tag`_ - handles the tags of an object
-  `@tel`_ - teleport object to another location
-  `@time`_ - show server time statistics
-  `@tunnel`_ - create new rooms in cardinal directions only
-  `@typeclass`_ - set or change an object’s typeclass
-  `@unban`_ - remove a ban from a player
-  `@unlink`_ - remove exit-connections between rooms
-  `@userpassword`_ - change the password of a player
-  `@wall`_ - make an announcement to all
-  `@wipe`_ - clear all attributes from an object
-  `\_\_unloggedin\_look\_command`_ - look when in unlogged-in state
-  `access`_ - show your current game access
-  `addcom`_ - add a channel alias and/or subscribe to a channel
-  `allcom`_ - perform admin operations on all channels
-  `command`_ - This is a parent class for some of the defining objmanip
   commands
-  `connect`_ - connect to the game
-  `create`_ - create a new player account
-  `delcom`_ - remove a channel alias and/or unsubscribe from channel
-  `drop`_ - drop something
-  `get`_ - pick up something
-  `give`_ - give away something to someone
-  `help`_ - get help when in unconnected-in state
-  `help <https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-help-cmdhelp>`__
   - view help or a list of topics
-  `home`_ - move to your character’s home location
-  `inventory`_ - view inventory
-  `look`_ - look while out-of-character
-  `look <https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-look-cmdlook>`__
   - look at location or object
-  `nick`_ - define a personal alias/nick
-  `page`_ - send a private message to another player
-  `pose`_ - strike a pose
-  `quit`_ - quit when in unlogged-in state
-  `say`_ - speak as your character
-  `who`_ - list who is currently online

Command details
---------------

| These are generated from the auto-documentation and are ordered by
their source file location in
| ``src/commands/default/``.

``admin.py``
~~~~~~~~~~~~

`View Source`_

@ban (CmdBan)
^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@ban`_"
-  aliases = ['@bans'\ ]
-  `locks`_ = “cmd:perm(ban) or perm(Immortals)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        ban a player from the server

        Usage:
          @ban [<name or ip> [: reason]]

        Without any arguments, shows numbered list of active bans.

        This command bans a user from accessing the game. Supply an
        optional reason to be able to later remember why the ban was put in
        place

        It is often to
        prefer over deleting a player with @delplayer. If banned by name,
        that player account can no longer be logged into.

        IP (Internet Protocol) address banning allows to block all access
        from a specific address or subnet. Use the asterisk (*) as a
        wildcard.

        Examples:
          @ban thomas             - ban account 'thomas'
          @ban/ip 134.233.2.111   - ban specific ip address
          @ban/ip 134.233.2.*     - ban all in a subnet
          @ban/ip 134.233.*.*     - even wider ban

        A single IP filter is easy to circumvent by changing the computer
        (also, some ISPs assign only temporary IPs to their users in the
        first placer. Widening the IP block filter with wildcards might be
        tempting, but remember that blocking too much may accidentally
        also block innocent users connecting from the same country and
        region.

`open source (admin.py)`_

@boot (CmdBoot)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@boot`_"
-  aliases = []
-  `locks`_ = “cmd:perm(boot) or perm(Wizards)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        kick a player from the server.

        Usage
          @boot[/switches] <player obj> [: reason]

        Switches:
          quiet - Silently boot without informing player
          port - boot by port number instead of name or dbref

        Boot a player object from the server. If a reason is
        supplied it will be echoed to the user unless /quiet is set.

`open source (admin.py)`_

@delplayer (CmdDelPlayer)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@delplayer`_"
-  aliases = []
-  `locks`_ = “cmd:perm(delplayer) or perm(Immortals)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        delete a player from the server

        Usage:
          @delplayer[/switch] <name> [: reason]

        Switch:
          delobj - also delete the player's currently
                   assigned in-game object.

        Completely deletes a user from the server database,
        making their nick and e-mail again available.

`open source (admin.py)`_

@emit (CmdEmit)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@emit`_"
-  aliases = ['@remit', '@pemit']
-  `locks`_ = “cmd:perm(emit) or perm(Builders)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        admin command for emitting message to multiple objects

        Usage:
          @emit[/switches] [<obj>, <obj>, ... =] <message>
          @remit           [<obj>, <obj>, ... =] <message>
          @pemit           [<obj>, <obj>, ... =] <message>

        Switches:
          room : limit emits to rooms only (default)
          players : limit emits to players only
          contents : send to the contents of matched objects too

        Emits a message to the selected objects or to
        your immediate surroundings. If the object is a room,
        send to its contents. @remit and @pemit are just
        limited forms of @emit, for sending to rooms and
        to players respectively.

`open source (admin.py)`_

@perm (CmdPerm)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@perm`_"
-  aliases = ['@setperm'\ ]
-  `locks`_ = “cmd:perm(perm) or perm(Immortals)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        set the permissions of a player/object

        Usage:
          @perm[/switch] <object> [= <permission>[,<permission>,...]]
          @perm[/switch] *<player> [= <permission>[,<permission>,...]]

        Switches:
          del : delete the given permission from <object> or <player>.
          player : set permission on a player (same as adding * to name)

        This command sets/clears individual permission strings on an object
        or player. If no permission is given, list all permissions on <object>.

`open source (admin.py)`_

@unban (CmdUnban)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@unban`_"
-  aliases = []
-  `locks`_ = “cmd:perm(unban) or perm(Immortals)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        remove a ban from a player

        Usage:
          @unban <banid>

        This will clear a player name/ip ban previously set with the @ban
        command.  Use this command without an argument to view a numbered
        list of bans. Use the numbers in this list to select which one to
        unban.

`open source (admin.py)`_

@userpassword (CmdNewPassword)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@userpassword`_"
-  aliases = []
-  `locks`_ = “cmd:perm(newpassword) or perm(Wizards)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        change the password of a player

        Usage:
          @userpassword <user obj> = <new password>

        Set a player's password.

`open source (admin.py)`_

@wall (CmdWall)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@wall`_"
-  aliases = []
-  `locks`_ = “cmd:perm(wall) or perm(Wizards)”
-  `help\_category`_ = “Admin”
-  ``__doc__`` string (`auto-help`_):

::

        make an announcement to all

        Usage:
          @wall <message>

        Announces a message to all connected players.

`open source (admin.py)`_

``batchprocess.py``
~~~~~~~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/batchprocess.py>`__

@batchcode (CmdBatchCode)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@batchcode`_"
-  aliases = ['@batchcodes'\ ]
-  `locks`_ = “cmd:superuser()”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        build from batch-code file

        Usage:
         @batchcode[/interactive] <python path to file>

        Switch:
           interactive - this mode will offer more control when
                         executing the batch file, like stepping,
                         skipping, reloading etc.
           debug - auto-delete all objects that has been marked as
                   deletable in the script file (see example files for
                   syntax). This is useful so as to to not leave multiple
                   object copies behind when testing out the script.

        Runs batches of commands from a batch-code text file (*.py).

`open source (batchprocess.py)`_

@batchcommands (CmdBatchCommands)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@batchcommands`_"
-  aliases = ['@batchcmd', '@batchcommand']
-  `locks`_ = “cmd:perm(batchcommands) or superuser()”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        build from batch-command file

        Usage:
         @batchcommands[/interactive] <python.path.to.file>

        Switch:
           interactive - this mode will offer more control when
                         executing the batch file, like stepping,
                         skipping, reloading etc.

        Runs batches of commands from a batch-cmd text file (*.ev).

`open source (batchprocess.py)`_

``building.py``
~~~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/building.py>`__

@alias (CmdSetObjAlias)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@alias`_"
-  aliases = ['@setobjalias'\ ]
-  `locks`_ = “cmd:perm(setobjalias) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        adding permanent aliases for object

        Usage:
          @alias <obj> [= [alias[,alias,alias,...]]]
          @alias <obj> =

        Assigns aliases to an object so it can be referenced by more
        than one name. Assign empty to remove all aliases from object.

        Observe that this is not the same thing as personal aliases
        created with the 'nick' command! Aliases set with @alias are
        changing the object in question, making those aliases usable
        by everyone.

`open source (building.py)`_

@cmdsets (CmdListCmdSets)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@cmdsets`_"
-  aliases = ['@listcmsets'\ ]
-  `locks`_ = “cmd:perm(listcmdsets) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        list command sets defined on an object

        Usage:
          @cmdsets [obj]

        This displays all cmdsets assigned
        to a user. Defaults to yourself.

`open source (building.py)`_

@copy (CmdCopy)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@copy`_"
-  aliases = []
-  `locks`_ = “cmd:perm(copy) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        copy an object and its properties

        Usage:
          @copy[/reset] <original obj> [= new_name][;alias;alias..][:new_location] [,new_name2 ...]

        switch:
          reset - make a 'clean' copy off the object, thus
                  removing any changes that might have been made to the original
                  since it was first created.

        Create one or more copies of an object. If you don't supply any targets,
        one exact copy of the original object will be created with the name *_copy.

`open source (building.py)`_

@cpattr (CmdCpAttr)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@cpattr`_"
-  aliases = []
-  `locks`_ = “cmd:perm(cpattr) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        copy attributes between objects

        Usage:
          @cpattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          @cpattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
          @cpattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          @cpattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

        Switches:
          move - delete the attribute from the source object after copying.

        Example:
          @cpattr coolness = Anna/chillout, Anna/nicety, Tom/nicety
          ->
          copies the coolness attribute (defined on yourself), to attributes
          on Anna and Tom.

        Copy the attribute one object to one or more attributes on another object.
        If you don't supply a source object, yourself is used.

`open source (building.py)`_

@create (CmdCreate)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@create`_"
-  aliases = []
-  `locks`_ = “cmd:perm(create) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        create new objects

        Usage:
          @create[/drop] objname[;alias;alias...][:typeclass], objname...

        switch:
           drop - automatically drop the new object into your current
                  location (this is not echoed). This also sets the new
                  object's home to the current location rather than to you.

        Creates one or more new objects. If typeclass is given, the object
        is created as a child of this typeclass. The typeclass script is
        assumed to be located under types/ and any further
        directory structure is given in Python notation. So if you have a
        correct typeclass 'RedButton' defined in
        types/examples/red_button.py, you could create a new
        object of this type like this:

           @create/drop button;red : examples.red_button.RedButton

`open source (building.py)`_

@desc (CmdDesc)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@desc`_"
-  aliases = ['@describe'\ ]
-  `locks`_ = “cmd:perm(desc) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        describe an object

        Usage:
          @desc [<obj> =] <description>
    <<<<<<< HEAD

        Switches:
          edit - Open up a line editor for more advanced editing.

    =======

        Switches:
          edit - Open up a line editor for more advanced editing.

    >>>>>>> master
        Sets the "desc" attribute on an object. If an object is not given,
        describe the current room.

`open source (building.py)`_

@destroy (CmdDestroy)
^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@destroy`_"
-  aliases = ['@del', '@delete']
-  `locks`_ = “cmd:perm(destroy) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        permanently delete objects

        Usage:
           @destroy[/switches] [obj, obj2, obj3, [dbref-dbref], ...]

        switches:
           override - The @destroy command will usually avoid accidentally
                      destroying player objects. This switch overrides this safety.
        examples:
           @destroy house, roof, door, 44-78
           @destroy 5-10, flower, 45

        Destroys one or many objects. If dbrefs are used, a range to delete can be
        given, e.g. 4-10. Also the end points will be deleted.

`open source (building.py)`_

@dig (CmdDig)
^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@dig`_"
-  aliases = []
-  `locks`_ = “cmd:perm(dig) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        build new rooms and connect them to the current location

        Usage:
          @dig[/switches] roomname[;alias;alias...][:typeclass]
                [= exit_to_there[;alias][:typeclass]]
                   [, exit_to_here[;alias][:typeclass]]

        Switches:
           tel or teleport - move yourself to the new room

        Examples:
           @dig kitchen = north;n, south;s
           @dig house:myrooms.MyHouseTypeclass
           @dig sheer cliff;cliff;sheer = climb up, climb down

        This command is a convenient way to build rooms quickly; it creates the
        new room and you can optionally set up exits back and forth between your
        current room and the new one. You can add as many aliases as you
        like to the name of the room and the exits in question; an example
        would be 'north;no;n'.

`open source (building.py)`_

@examine (CmdExamine)
^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@examine`_"
-  aliases = [‘examine’, '@ex', ‘ex’, ‘exam’]
-  `locks`_ = “cmd:perm(examine) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        get detailed information about an object

        Usage:
          examine [<object>[/attrname]]
          examine [*<player>[/attrname]]

        Switch:
          player - examine a Player (same as adding *)

        The examine command shows detailed game info about an
        object and optionally a specific attribute on it.
        If object is not specified, the current location is examined.

        Append a * before the search string to examine a player.

`open source (building.py)`_

@find (CmdFind)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@find`_"
-  aliases = [‘locate’, '@locate', ‘search’, '@search', ‘find’]
-  `locks`_ = “cmd:perm(find) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        search the database for objects

        Usage:
          @find[/switches] <name or dbref or *player> [= dbrefmin[-dbrefmax]]

        Switches:
          room - only look for rooms (location=None)
          exit - only look for exits (destination!=None)
          char - only look for characters (BASE_CHARACTER_TYPECLASS)
          exact- only exact matches are returned.

        Searches the database for an object of a particular name or exact #dbref.
        Use *playername to search for a player. The switches allows for
        limiting object matches to certain game entities. Dbrefmin and dbrefmax
        limits matches to within the given dbrefs range, or above/below if only
        one is given.

`open source (building.py)`_

@home (CmdSetHome)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@home`_"
-  aliases = ['@sethome'\ ]
-  `locks`_ = “cmd:perm(@home) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        set an object's home location

        Usage:
          @home <obj> [= home_location]

        The "home" location is a "safety" location for objects; they
        will be moved there if their current location ceases to exist. All
        objects should always have a home location for this reason.
        It is also a convenient target of the "home" command.

        If no location is given, just view the object's home location.

`open source (building.py)`_

@link (CmdLink)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@link`_"
-  aliases = []
-  `locks`_ = “cmd:perm(link) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        link existing rooms together with exits

        Usage:
          @link[/switches] <object> = <target>
          @link[/switches] <object> =
          @link[/switches] <object>

        Switch:
          twoway - connect two exits. For this to work, BOTH <object>
                   and <target> must be exit objects.

        If <object> is an exit, set its destination to <target>. Two-way operation
        instead sets the destination to the *locations* of the respective given
        arguments.
        The second form (a lone =) sets the destination to None (same as
        the @unlink command) and the third form (without =) just shows the
        currently set destination.

`open source (building.py)`_

@lock (CmdLock)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@lock`_"
-  aliases = [‘lock’, '@locks', ‘locks’]
-  `locks`_ = “cmd: perm(@locks) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        assign a lock definition to an object

        Usage:
          @lock <object>[ = <lockstring>]
          or
          @lock[/switch] object/<access_type>

        Switch:
          del - delete given access type
          view - view lock associated with given access type (default)

        If no lockstring is given, shows all locks on
        object.

        Lockstring is on the form
           access_type:[NOT] func1(args)[ AND|OR][ NOT] func2(args) ...]
        Where func1, func2 ... valid lockfuncs with or without arguments.
        Separator expressions need not be capitalized.

        For example:
           'get: id(25) or perm(Wizards)'
        The 'get' access_type is checked by the get command and will
        an object locked with this string will only be possible to
        pick up by Wizards or by object with id 25.

        You can add several access_types after oneanother by separating
        them by ';', i.e:
           'get:id(25);delete:perm(Builders)'

`open source (building.py)`_

@mvattr (CmdMvAttr)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@mvattr`_"
-  aliases = []
-  `locks`_ = “cmd:perm(mvattr) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        move attributes between objects

        Usage:
          @mvattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          @mvattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
          @mvattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          @mvattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

        Switches:
          copy - Don't delete the original after moving.

        Move an attribute from one object to one or more attributes on another
        object. If you don't supply a source object, yourself is used.

`open source (building.py)`_

@name (CmdName)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@name`_"
-  aliases = ['@rename'\ ]
-  `locks`_ = “cmd:perm(rename) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        change the name and/or aliases of an object

        Usage:
          @name obj = name;alias1;alias2

        Rename an object to something new.

`open source (building.py)`_

@open (CmdOpen)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@open`_"
-  aliases = []
-  `locks`_ = “cmd:perm(open) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        open a new exit from the current room

        Usage:
          @open <new exit>[;alias;alias..][:typeclass] [,<return exit>[;alias;..][:typeclass]]] = <destination>

        Handles the creation of exits. If a destination is given, the exit
        will point there. The <return exit> argument sets up an exit at the
        destination leading back to the current room. Destination name
        can be given both as a #dbref and a name, if that name is globally
        unique.

`open source (building.py)`_

@script (CmdScript)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@script`_"
-  aliases = ['@addscript'\ ]
-  `locks`_ = “cmd:perm(script) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        attach a script to an object

        Usage:
          @script[/switch] <obj> [= <script.path or scriptkey>]

        Switches:
          start - start all non-running scripts on object, or a given script only
          stop - stop all scripts on objects, or a given script only

        If no script path/key is given, lists all scripts active on the given
        object.
        Script path can be given from the base location for scripts as given in
        settings. If adding a new script, it will be started automatically
        (no /start switch is needed). Using the /start or /stop switches on an
        object without specifying a script key/path will start/stop ALL scripts on
        the object.

`open source (building.py)`_

@set (CmdSetAttribute)
^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@set`_"
-  aliases = []
-  `locks`_ = “cmd:perm(set) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        set attribute on an object or player

        Usage:
          @set <obj>/<attr> = <value>
          @set <obj>/<attr> =
          @set <obj>/<attr>
          @set *<player>/attr = <value>

        Sets attributes on objects. The second form clears
        a previously set attribute while the last form
        inspects the current value of the attribute
        (if any).

        The most common data to save with this command are strings and
        numbers. You can however also set Python primities such as lists,
        dictionaries and tuples on objects (this might be important for
        the functionality of certain custom objects).  This is indicated
        by you starting your value with one of {c'{n, {c"{n, {c({n, {c[{n
        or {c{ {n.
        Note that you should leave a space after starting a dictionary ('{ ')
        so as to not confuse the dictionary start with a colour code like \{g.
        Remember that if you use Python primitives like this, you must
        write proper Python syntax too - notably you must include quotes
        around your strings or you will get an error.

`open source (building.py)`_

@spawn (CmdSpawn)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@spawn`_"
-  aliases = [‘spawn’]
-  `locks`_ = “cmd:perm(spawn) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        spawn objects from prototype

        Usage:
          @spawn
          @spawn[/switch] prototype_name
          @spawn[/switch] {prototype dictionary}

        Switch:
          noloc - allow location to be None if not specified explicitly. Otherwise,
                  location will default to caller's current location.

        Example:
          @spawn GOBLIN
          @spawn {"key":"goblin", "typeclass":"monster.Monster", "location":"#2"}

        Dictionary keys:
          {wprototype  {n - name of parent prototype to use. Can be a list for
                            multiple inheritance (inherits left to right)
          {wkey        {n - string, the main object identifier
          {wtypeclass  {n - string, if not set, will use settings.BASE_OBJECT_TYPECLASS
          {wlocation   {n - this should be a valid object or #dbref
          {whome       {n - valid object or #dbref
          {wdestination{n - only valid for exits (object or dbref)
          {wpermissions{n - string or list of permission strings
          {wlocks      {n - a lock-string
          {waliases    {n - string or list of strings
          {wndb_{n<name>  - value of a nattribute (ndb_ is stripped)
          any other keywords are interpreted as Attributes and their values.

        The available prototypes are defined globally in modules set in
        settings.PROTOTYPE_MODULES. If @spawn is used without arguments it
        displays a list of available prototypes.

`open source (building.py)`_

@tag (CmdTag)
^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@tag`_"
-  aliases = []
-  `locks`_ = “cmd:perm(tag) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        handles the tags of an object

        Usage:
          @tag[/del] <obj> [= <tag>[:<category>]]
          @tag/search <tag>

        Switches:
          search - return all objects
          del - remove the given tag. If no tag is specified,
                clear all tags on object.

        Manipulates and lists tags on objects. Tags allow for quick
        grouping of and searching for objects.  If only <obj> is given,
        list all tags on the object.  If /search is used, list objects
        with the given tag.
        The category can be used for grouping tags themselves, but it
        should be used with restrain - tags on their own are usually
        enough to for most grouping schemes.

`open source (building.py)`_

@tel (CmdTeleport)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@tel`_"
-  aliases = ['@teleport'\ ]
-  `locks`_ = “cmd:perm(teleport) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        teleport object to another location

        Usage:
          @tel/switch [<object> =] <target location>

        Examples:
          @tel Limbo
          @tel/quiet box Limbo
          @tel/tonone box

        Switches:
          quiet  - don't echo leave/arrive messages to the source/target
                   locations for the move.
          intoexit - if target is an exit, teleport INTO
                     the exit object instead of to its destination
          tonone - if set, teleport the object to a None-location. If this
                   switch is set, <target location> is ignored.
                   Note that the only way to retrieve
                   an object from a None location is by direct #dbref
                   reference.

        Teleports an object somewhere. If no object is given, you yourself
        is teleported to the target location.

`open source (building.py)`_

@tunnel (CmdTunnel)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@tunnel`_"
-  aliases = ['@tun'\ ]
-  `locks`_ = “cmd: perm(tunnel) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        create new rooms in cardinal directions only

        Usage:
          @tunnel[/switch] <direction> [= roomname[;alias;alias;...][:typeclass]]

        Switches:
          oneway - do not create an exit back to the current location
          tel - teleport to the newly created room

        Example:
          @tunnel n
          @tunnel n = house;mike's place;green building

        This is a simple way to build using pre-defined directions:
         {wn,ne,e,se,s,sw,w,nw{n (north, northeast etc)
         {wu,d{n (up and down)
         {wi,o{n (in and out)
        The full names (north, in, southwest, etc) will always be put as
        main name for the exit, using the abbreviation as an alias (so an
        exit will always be able to be used with both "north" as well as
        "n" for example). Opposite directions will automatically be
        created back from the new room unless the /oneway switch is given.
        For more flexibility and power in creating rooms, use @dig.

`open source (building.py)`_

@typeclass (CmdTypeclass)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@typeclass`_"
-  aliases = ['@swap', '@type', '@parent']
-  `locks`_ = “cmd:perm(typeclass) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        set or change an object's typeclass

        Usage:
          @typclass[/switch] <object> [= <typeclass.path>]
          @type                     ''
          @parent                   ''
          @swap - this is a shorthand for using /force/reset flags.

        Switch:
          show - display the current typeclass of object
          reset - clean out *all* the attributes on the object -
                  basically making this a new clean object.
          force - change to the typeclass also if the object
                  already has a typeclass of the same name.
        Example:
          @type button = examples.red_button.RedButton

        If the typeclass.path is not given, the current object's
        typeclass is assumed.

        View or set an object's typeclass. If setting, the creation hooks
        of the new typeclass will be run on the object. If you have
        clashing properties on the old class, use /reset. By default you
        are protected from changing to a typeclass of the same name as the
        one you already have, use /force to override this protection.

        The given typeclass must be identified by its location using
        python dot-notation pointing to the correct module and class. If
        no typeclass is given (or a wrong typeclass is given). Errors in
        the path or new typeclass will lead to the old typeclass being
        kept. The location of the typeclass module is searched from the
        default typeclass directory, as defined in the server settings.

`open source (building.py)`_

@unlink (CmdUnLink)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@unlink`_"
-  aliases = []
-  `locks`_ = “cmd:perm(unlink) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        remove exit-connections between rooms

        Usage:
          @unlink <Object>

        Unlinks an object, for example an exit, disconnecting
        it from whatever it was connected to.

`open source (building.py)`_

@wipe (CmdWipe)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@wipe`_"
-  aliases = []
-  `locks`_ = “cmd:perm(wipe) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        clear all attributes from an object

        Usage:
          @wipe <object>[/attribute[/attribute...]]

        Example:
          @wipe box
          @wipe box/colour

        Wipes all of an object's attributes, or optionally only those
        matching the given attribute-wildcard search string.

`open source (building.py)`_

command (ObjManipCommand)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ (``_).

-  key = “command”
-  aliases = []
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        This is a parent class for some of the defining objmanip commands
        since they tend to have some more variables to define new objects.

        Each object definition can have several components. First is
        always a name, followed by an optional alias list and finally an
        some optional data, such as a typeclass or a location. A comma ','
        separates different objects. Like this:

            name1;alias;alias;alias:option, name2;alias;alias ...

        Spaces between all components are stripped.

        A second situation is attribute manipulation. Such commands
        are simpler and offer combinations

            objname/attr/attr/attr, objname/attr, ...

`open source (building.py)`_

``comms.py``
~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/comms.py>`__

@cboot (CmdCBoot)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@cboot`_"
-  aliases = []
-  `locks`_ = “cmd: not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        kick a player from a channel you control

        Usage:
           @cboot[/quiet] <channel> = <player> [:reason]

        Switches:
           quiet - don't notify the channel

        Kicks a player or object from a channel you control.

`open source (comms.py)`_

@ccreate (CmdChannelCreate)
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@ccreate`_"
-  aliases = [‘channelcreate’]
-  `locks`_ = “cmd:not pperm(channel\_banned) and pperm(Players)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        create a new channel

        Usage:
         @ccreate <new channel>[;alias;alias...] = description

        Creates a new channel owned by you.

`open source (comms.py)`_

@cdesc (CmdCdesc)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@cdesc`_"
-  aliases = []
-  `locks`_ = “cmd:not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        describe a channel you control

        Usage:
          @cdesc <channel> = <description>

        Changes the description of the channel as shown in
        channel lists.

`open source (comms.py)`_

@cdestroy (CmdCdestroy)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@cdestroy`_"
-  aliases = []
-  `locks`_ = “cmd: not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        destroy a channel you created

        Usage:
          @cdestroy <channel>

        Destroys a channel that you control.

`open source (comms.py)`_

@cemit (CmdCemit)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@cemit`_"
-  aliases = ['@cmsg'\ ]
-  `locks`_ = “cmd: not pperm(channel\_banned) and pperm(Players)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        send an admin message to a channel you control

        Usage:
          @cemit[/switches] <channel> = <message>

        Switches:
          sendername - attach the sender's name before the message
          quiet - don't echo the message back to sender

        Allows the user to broadcast a message over a channel as long as
        they control it. It does not show the user's name unless they
        provide the /sendername switch.

`open source (comms.py)`_

@channels (CmdChannels)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@channels`_"
-  aliases = [‘comlist’, ‘channellist’, ‘all channels’, ‘channels’,
   '@clist', ‘chanlist’]
-  `locks`_ = “cmd: not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        list all channels available to you

        Usage:
          @channels
          @clist
          comlist

        Lists all channels available to you, whether you listen to them or not.
        Use 'comlist' to only view your current channel subscriptions.
        Use addcom/delcom to join and leave channels

`open source (comms.py)`_

@clock (CmdClock)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@clock`_"
-  aliases = []
-  `locks`_ = “cmd:not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        change channel locks of a channel you control

        Usage:
          @clock <channel> [= <lockstring>]

        Changes the lock access restrictions of a channel. If no
        lockstring was given, view the current lock definitions.

`open source (comms.py)`_

@cwho (CmdCWho)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@cwho`_"
-  aliases = []
-  `locks`_ = “cmd: not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        show who is listening to a channel

        Usage:
          @cwho <channel>

        List who is connected to a given channel you have access to.

`open source (comms.py)`_

@irc2chan (CmdIRC2Chan)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@irc2chan`_"
-  aliases = []
-  `locks`_ = “cmd:serversetting(IRC\_ENABLED) and pperm(Immortals)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        link an evennia channel to an external IRC channel

        Usage:
          @irc2chan[/switches] <evennia_channel> = <ircnetwork> <port> <#irchannel> <botname>
          @irc2chan/list
          @irc2chan/delete botname|#dbid

        Switches:
          /delete     - this will delete the bot and remove the irc connection
                        to the channel.
          /remove     -        "
          /disconnect -        "
          /list       - show all irc<->evennia mappings

        Example:
          @irc2chan myircchan = irc.dalnet.net 6667 myevennia-channel evennia-bot

        This creates an IRC bot that connects to a given IRC network and channel.
        It will relay everything said in the evennia channel to the IRC channel and
        vice versa. The bot will automatically connect at server start, so this
        comman need only be given once. The /disconnect switch will permanently
        delete the bot. To only temporarily deactivate it, use the  {w@services{n
        command instead.

`open source (comms.py)`_

@rss2chan (CmdRSS2Chan)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@rss2chan`_"
-  aliases = []
-  `locks`_ = “cmd:serversetting(RSS\_ENABLED) and pperm(Immortals)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        link an evennia channel to an external RSS feed

        Usage:
          @rss2chan[/switches] <evennia_channel> = <rss_url>

        Switches:
          /disconnect - this will stop the feed and remove the connection to the
                        channel.
          /remove     -                                 "
          /list       - show all rss->evennia mappings

        Example:
          @rss2chan rsschan = http://code.google.com/feeds/p/evennia/updates/basic

        This creates an RSS reader  that connects to a given RSS feed url. Updates
        will be echoed as a title and news link to the given channel. The rate of
        updating is set with the RSS_UPDATE_INTERVAL variable in settings (default
        is every 10 minutes).

        When disconnecting you need to supply both the channel and url again so as
        to identify the connection uniquely.

`open source (comms.py)`_

addcom (CmdAddCom)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “addcom”
-  aliases = [‘aliaschan’, ‘chanalias’]
-  `locks`_ = “cmd:not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        add a channel alias and/or subscribe to a channel

        Usage:
           addcom [alias=] <channel>

        Joins a given channel. If alias is given, this will allow you to
        refer to the channel by this alias rather than the full channel
        name. Subsequent calls of this command can be used to add multiple
        aliases to an already joined channel.

`open source (comms.py)`_

allcom (CmdAllCom)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “allcom”
-  aliases = []
-  `locks`_ = “cmd: not pperm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        perform admin operations on all channels

        Usage:
          allcom [on | off | who | destroy]

        Allows the user to universally turn off or on all channels they are on,
        as well as perform a 'who' for all channels they are on. Destroy deletes
        all channels that you control.

        Without argument, works like comlist.

`open source (comms.py)`_

delcom (CmdDelCom)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “delcom”
-  aliases = [‘delaliaschan’, ‘delchanalias’]
-  `locks`_ = “cmd:not perm(channel\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        remove a channel alias and/or unsubscribe from channel

        Usage:
           delcom <alias or channel>

        If the full channel name is given, unsubscribe from the
        channel. If an alias is given, remove the alias but don't
        unsubscribe.

`open source (comms.py)`_

page (CmdPage)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “page”
-  aliases = [‘tell’]
-  `locks`_ = “cmd:not pperm(page\_banned)”
-  `help\_category`_ = “Comms”
-  ``__doc__`` string (`auto-help`_):

::

        send a private message to another player

        Usage:
          page[/switches] [<player>,<player>,... = <message>]
          tell        ''
          page <number>

        Switch:
          last - shows who you last messaged
          list - show your last <number> of tells/pages (default)

        Send a message to target user (if online). If no
        argument is given, you will get a list of your latest messages.

`open source (comms.py)`_

``general.py``
~~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/general.py>`__

access (CmdAccess)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “access”
-  aliases = [‘hierarchy’, ‘groups’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        show your current game access

        Usage:
          access

        This command shows you the permission hierarchy and
        which permission groups you are a member of.

`open source (general.py)`_

drop (CmdDrop)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “drop”
-  aliases = []
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        drop something

        Usage:
          drop <obj>

        Lets you drop an object from your inventory into the
        location you are currently in.

`open source (general.py)`_

get (CmdGet)
^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “get”
-  aliases = [‘grab’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        pick up something

        Usage:
          get <obj>

        Picks up an object from your location and puts it in
        your inventory.

`open source (general.py)`_

give (CmdGive)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “give”
-  aliases = []
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        give away something to someone

        Usage:
          give <inventory obj> = <target>

        Gives an items from your inventory to another character,
        placing it in their inventory.

`open source (general.py)`_

home (CmdHome)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “home”
-  aliases = []
-  `locks`_ = “cmd:perm(home) or perm(Builders)”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        move to your character's home location

        Usage:
          home

        Teleports you to your home location.

`open source (general.py)`_

inventory (CmdInventory)
^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “inventory”
-  aliases = [‘i’, ‘inv’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        view inventory

        Usage:
          inventory
          inv

        Shows your inventory.

`open source (general.py)`_

look (CmdLook)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “look”
-  aliases = [‘l’, ‘ls’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        look at location or object

        Usage:
          look
          look <obj>
          look *<player>

        Observes your location or objects in your vicinity.

`open source (general.py)`_

nick (CmdNick)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “nick”
-  aliases = ['@nick', ‘nicks’, ‘nickname’, ‘alias’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        define a personal alias/nick

        Usage:
          nick[/switches] <nickname> [= [<string>]]
          alias             ''

        Switches:
          object   - alias an object
          player   - alias a player
          clearall - clear all your aliases
          list     - show all defined aliases (also "nicks" works)

        Examples:
          nick hi = say Hello, I'm Sarah!
          nick/object tom = the tall man
          nick hi              (shows the nick substitution)
          nick hi =            (removes nick 'hi')

        A 'nick' is a personal shortcut you create for your own use. When
        you enter the nick, the alternative string will be sent instead.
        The switches control in which situations the substitution will
        happen. The default is that it will happen when you enter a
        command. The 'object' and 'player' nick-types kick in only when
        you use commands that requires an object or player as a target -
        you can then use the nick to refer to them.

        Note that no objects are actually renamed or changed by this
        command - the nick is only available to you. If you want to
        permanently add keywords to an object for everyone to use, you
        need build privileges and to use the @alias command.

`open source (general.py)`_

pose (CmdPose)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “pose”
-  aliases = [‘:’, ‘emote’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        strike a pose

        Usage:
          pose <pose text>
          pose's <pose text>

        Example:
          pose is standing by the wall, smiling.
           -> others will see:
          Tom is standing by the wall, smiling.

        Describe an action being taken. The pose text will
        automatically begin with your name.

`open source (general.py)`_

say (CmdSay)
^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = “say”
-  aliases = [‘“’,”’“]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        speak as your character

        Usage:
          say <message>

        Talk to those in your current location.

`open source (general.py)`_

``help.py``
~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/help.py>`__

@help (CmdSetHelp)
^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@help`_"
-  aliases = ['@sethelp'\ ]
-  `locks`_ = “cmd:perm(PlayerHelpers)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        edit the help database

        Usage:
          @help[/switches] <topic>[,category[,locks]] = <text>

        Switches:
          add    - add or replace a new topic with text.
          append - add text to the end of topic with a newline between.
          merge  - As append, but don't add a newline between the old
                   text and the appended text.
          delete - remove help topic.
          force  - (used with add) create help topic also if the topic
                   already exists.

        Examples:
          @sethelp/add throw = This throws something at ...
          @sethelp/append pickpocketing,Thievery = This steals ...
          @sethelp/append pickpocketing, ,attr(is_thief) = This steals ...

        This command manipulates the help database. A help entry can be created,
        appended/merged to and deleted. If you don't assign a category, the
        "General" category will be used. If no lockstring is specified, default
        is to let everyone read the help file.

`open source (help.py)`_

help (CmdHelp)
^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “help”
-  aliases = []
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        view help or a list of topics

        Usage:
          help <topic or command>
          help list
          help all

        This will search for help on commands and other
        topics related to the game.

`open source (help.py)`_

``lineeditor.py``
~~~~~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/lineeditor.py>`__

@editor (CmdEditor)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ (``_).

-  key = `"@editor`_"
-  aliases = ['@edit'\ ]
-  `locks`_ = “cmd:perm(editor) or perm(Builders)”
-  `help\_category`_ = “Building”
-  ``__doc__`` string (`auto-help`_):

::

        Start editor

        Usage:
            @editor <obj>/<attr>

        This will start Evennia's powerful line editor to edit an
        Attribute. The editor has a host of commands on its own. Use :h
        for a list of commands.

`open source (lineeditor.py)`_

``player.py``
~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/player.py>`__

@charcreate (CmdCharCreate)
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@charcreate`_"
-  aliases = []
-  `locks`_ = “cmd:pperm(Players)”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        create a new character

        Usage:
          @charcreate <charname> [= desc]

        Create a new character, optionally giving it a description. You
        may use upper-case letters in the name - you will nevertheless
        always be able to access your character using lower-case letters
        if you want.

`open source (player.py)`_

@color (CmdColorTest)
^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@color`_"
-  aliases = [‘color’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        testing which colors your client support

        Usage:
          @color ansi|xterm256

        Prints a color map along with in-mud color codes to use to produce
        them.  It also tests what is supported in your client. Choices are
        16-color ansi (supported in most muds) or the 256-color xterm256
        standard. No checking is done to determine your client supports
        color - if not you will see rubbish appear.

`open source (player.py)`_

@ic (CmdIC)
^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@ic`_"
-  aliases = ['@puppet'\ ]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        control an object you have permission to puppet

        Usage:
          @ic <character>

        Go in-character (IC) as a given Character.

        This will attempt to "become" a different object assuming you have
        the right to do so. Note that it's the PLAYER character that puppets
        characters/objects and which needs to have the correct permission!

        You cannot become an object that is already controlled by another
        player. In principle <character> can be any in-game object as long
        as you the player have access right to puppet it.

`open source (player.py)`_

@ooc (CmdOOC)
^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@ooc`_"
-  aliases = ['@unpuppet'\ ]
-  `locks`_ = “cmd:pperm(Players)”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        stop puppeting and go ooc

        Usage:
          @ooc

        Go out-of-character (OOC).

        This will leave your current character and put you in a incorporeal OOC state.

`open source (player.py)`_

@option (CmdOption)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@option`_"
-  aliases = ['@options'\ ]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        Set an account option

        @option
        @option encoding = [encoding]
        @option screenreader = on|off

        The text encoding is mostly an issue only if you want to use
        non-ASCII characters (i.e. letters/symbols not found in English).
        If you see that your characters look strange (or you get encoding
        errors), you should use this command to set the server encoding to
        be the same used in your client program. If given the empty string
        (default), the custom encoding will be removed and only Evennia's
        defaults will be used.

        The screenreader setting strips the text output for users using
        screen readers. It strips based on settings.SCREENREADER_REGEX_STRIP.

`open source (player.py)`_

@password (CmdPassword)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@password`_"
-  aliases = []
-  `locks`_ = “cmd:pperm(Players)”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        change your password

        Usage:
          @password <old password> = <new password>

        Changes your password. Make sure to pick a safe one.

`open source (player.py)`_

@quell (CmdQuell)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@quell`_"
-  aliases = ['@unquell'\ ]
-  `locks`_ = “cmd:pperm(Players)”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        use character's permissions instead of player's

        Usage:
          quell
          unquell

        Normally the permission level of the Player is used when puppeting a
        Character/Object to determine access. This command will switch the lock
        system to make use of the puppeted Object's permissions instead. This is
        useful mainly for testing.
        Hierarchical permission quelling only work downwards, thus a Player cannot
        use a higher-permission Character to escalate their permission level.
        Use the unquell command to revert back to normal operation.

`open source (player.py)`_

@quit (CmdQuit)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@quit`_"
-  aliases = [‘quit’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        quit the game

        Usage:
          @quit

        Switch:
          all - disconnect all connected sessions

        Gracefully disconnect your current session from the
        game. Use the /all switch to disconnect from all sessions.

`open source (player.py)`_

@sessions (CmdSessions)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultSession (`SessionCmdSet`_).

-  key = `"@sessions`_"
-  aliases = []
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        check your connected session(s)

        Usage:
          @sessions

        Lists the sessions currently connected to your account.

`open source (player.py)`_

look (CmdOOCLook)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “look”
-  aliases = [‘l’, ‘ls’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        look while out-of-character

        Usage:
          look

        Look in the ooc state.

`open source (player.py)`_

who (CmdWho)
^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = “who”
-  aliases = [‘doing’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        list who is currently online

        Usage:
          who
          doing

        Shows who is currently online. Doing is an alias that limits info
        also for those with all permissions.

`open source (player.py)`_

``system.py``
~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/system.py>`__

@about (CmdAbout)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@about`_"
-  aliases = ['@version'\ ]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        show Evennia info

        Usage:
          @about

        Display info about the game engine.

`open source (system.py)`_

@objects (CmdObjects)
^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@objects`_"
-  aliases = ['@listobjects', '@stats', '@db', '@listobjs']
-  `locks`_ = “cmd:perm(listobjects) or perm(Builders)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        statistics on objects in the database

        Usage:
          @objects [<nr>]

        Gives statictics on objects in database as well as
        a list of <nr> latest objects in database. If not
        given, <nr> defaults to 10.

`open source (system.py)`_

@py (CmdPy)
^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@py`_"
-  aliases = [‘!’]
-  `locks`_ = “cmd:perm(py) or perm(Immortals)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        execute a snippet of python code

        Usage:
          @py <cmd>

        Switch:
          time - output an approximate execution time for <cmd>

        Separate multiple commands by ';'.  A few variables are made
        available for convenience in order to offer access to the system
        (you can import more at execution time).

        Available variables in @py environment:
          self, me                   : caller
          here                       : caller.location
          ev                         : the evennia API
          inherits_from(obj, parent) : check object inheritance

        You can explore The evennia API from inside the game by calling
        evennia.help(), evennia.managers.help() etc.

        {rNote: In the wrong hands this command is a severe security risk.
        It should only be accessible by trusted server admins/superusers.{n

`open source (system.py)`_

@reload (CmdReload)
^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@reload`_"
-  aliases = []
-  `locks`_ = “cmd:perm(reload) or perm(Immortals)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        reload the server

        Usage:
          @reload [reason]

        This restarts the server. The Portal is not
        affected. Non-persistent scripts will survive a @reload (use
        @reset to purge) and at_reload() hooks will be called.

`open source (system.py)`_

@reset (CmdReset)
^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@reset`_"
-  aliases = ['@reboot'\ ]
-  `locks`_ = “cmd:perm(reload) or perm(Immortals)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        reset and reboot the server

        Usage:
          @reset

        Notes:
          For normal updating you are recommended to use @reload rather
          than this command. Use @shutdown for a complete stop of
          everything.

        This emulates a cold reboot of the Server component of Evennia.
        The difference to @shutdown is that the Server will auto-reboot
        and that it does not affect the Portal, so no users will be
        disconnected. Contrary to @reload however, all shutdown hooks will
        be called and any non-database saved scripts, ndb-attributes,
        cmdsets etc will be wiped.

`open source (system.py)`_

@scripts (CmdScripts)
^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@scripts`_"
-  aliases = ['@listscripts', '@globalscript']
-  `locks`_ = “cmd:perm(listscripts) or perm(Wizards)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        list and manage all running scripts

        Usage:
          @scripts[/switches] [#dbref, key, script.path or <obj>]

        Switches:
          start - start a script (must supply a script path)
          stop - stops an existing script
          kill - kills a script - without running its cleanup hooks
          validate - run a validation on the script(s)

        If no switches are given, this command just views all active
        scripts. The argument can be either an object, at which point it
        will be searched for all scripts defined on it, or a script name
        or #dbref. For using the /stop switch, a unique script #dbref is
        required since whole classes of scripts often have the same name.

        Use @script for managing commands on objects.

`open source (system.py)`_

@server (CmdServerLoad)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@server`_"
-  aliases = ['@serverload', '@serverprocess']
-  `locks`_ = “cmd:perm(list) or perm(Immortals)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        show server load and memory statistics

        Usage:
           @server[/mem]

        Switch:
            mem - return only a string of the current memory usage
            flushmem - flush the idmapper cache

        This command shows server load statistics and dynamic memory
        usage. It also allows to flush the cache of accessed database
        objects.

        Some Important statistics in the table:

        {wServer load{n is an average of processor usage. It's usually
        between 0 (no usage) and 1 (100% usage), but may also be
        temporarily higher if your computer has multiple CPU cores.

        The {wResident/Virtual memory{n displays the total memory used by
        the server process.

        Evennia {wcaches{n all retrieved database entities when they are
        loaded by use of the idmapper functionality. This allows Evennia
        to maintain the same instances of an entity and allowing
        non-persistent storage schemes. The total amount of cached objects
        are displayed plus a breakdown of database object types.

        The {wflushmem{n switch allows to flush the object cache. Please
        note that due to how Python's memory management works, releasing
        caches may not show you a lower Residual/Virtual memory footprint,
        the released memory will instead be re-used by the program.

`open source (system.py)`_

@service (CmdService)
^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@service`_"
-  aliases = ['@services'\ ]
-  `locks`_ = “cmd:perm(service) or perm(Immortals)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        manage system services

        Usage:
          @service[/switch] <service>

        Switches:
          list   - shows all available services (default)
          start  - activates or reactivate a service
          stop   - stops/inactivate a service (can often be restarted)
          delete - tries to permanently remove a service

        Service management system. Allows for the listing,
        starting, and stopping of services. If no switches
        are given, services will be listed. Note that to operate on the
        service you have to supply the full (green or red) name as given
        in the list.

`open source (system.py)`_

@shutdown (CmdShutdown)
^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultPlayer (`PlayerCmdSet`_).

-  key = `"@shutdown`_"
-  aliases = []
-  `locks`_ = “cmd:perm(shutdown) or perm(Immortals)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        stop the server completely

        Usage:
          @shutdown [announcement]

        Gracefully shut down both Server and Portal.

`open source (system.py)`_

@time (CmdTime)
^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultCharacter (`CharacterCmdSet`_).

-  key = `"@time`_"
-  aliases = ['@uptime'\ ]
-  `locks`_ = “cmd:perm(time) or perm(Players)”
-  `help\_category`_ = “System”
-  ``__doc__`` string (`auto-help`_):

::

        show server time statistics

        Usage:
          @time

        List Server time statistics such as uptime
        and the current time stamp.

`open source (system.py)`_

``unloggedin.py``
~~~~~~~~~~~~~~~~~

`View
Source <https://github.com/evennia/evennia/tree/master/src/commands/default/unloggedin.py>`__

\_\_unloggedin\_look\_command (CmdUnconnectedLook)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultUnloggedin (`UnloggedinCmdSet`_).

*OBS: This is a [[System Command\|Commands]] name - it belongs to a
number of command names the server calls in certain situations or as
fallbacks.*

-  key = “\_\_unloggedin\_look\_command"
-  aliases = [‘look’, ‘l’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        look when in unlogged-in state

        Usage:
          look

        This is an unconnected version of the look command for simplicity.

        This is called by the server and kicks everything in gear.
        All it does is display the connect screen.

`open source (unloggedin.py)`_

connect (CmdUnconnectedConnect)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultUnloggedin (`UnloggedinCmdSet`_).

-  key = “connect”
-  aliases = [‘co’, ‘conn’, ‘con’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        connect to the game

        Usage (at login screen):
          connect playername password
          connect "player name" "pass word"

        Use the create command to first create an account before logging in.

        If you have spaces in your name, enclose it in quotes.

`open source (unloggedin.py)`_

create (CmdUnconnectedCreate)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultUnloggedin (`UnloggedinCmdSet`_).

-  key = “create”
-  aliases = [‘cr’, ‘cre’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        create a new player account

        Usage (at login screen):
          create <playername> <password>
          create "player name" "pass word"

        This creates a new player account.

        If you have spaces in your name, enclose it in quotes.

`open source (unloggedin.py)`_

help (CmdUnconnectedHelp)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultUnloggedin (`UnloggedinCmdSet`_).

-  key = “help”
-  aliases = [‘h’, ‘?’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        get help when in unconnected-in state

        Usage:
          help

        This is an unconnected version of the help command,
        for simplicity. It shows a pane of info.

`open source (unloggedin.py)`_

quit (CmdUnconnectedQuit)
^^^^^^^^^^^^^^^^^^^^^^^^^

Belongs to the `cmdset`_ DefaultUnloggedin (`UnloggedinCmdSet`_).

-  key = “quit”
-  aliases = [‘q’, ‘qu’]
-  `locks`_ = “cmd:all()”
-  `help\_category`_ = “General”
-  ``__doc__`` string (`auto-help`_):

::

        quit when in unlogged-in state

        Usage:
          quit

        We maintain a different version of the quit command
        here for unconnected players for the sake of simplicity. The logged in
        version is a bit more complicated.

`open source (unloggedin.py)`_

.. _here: Using%20Mux%20as%20a%20Standard
.. _Commands: Commands.html
.. _@about: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-about-cmdabout
.. _@alias: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-alias-cmdsetobjalias
.. _@ban: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ban-cmdban
.. _@batchcode: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-batchcode-cmdbatchcode
.. _@batchcommands: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-batchcommands-cmdbatchcommands
.. _@boot: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-boot-cmdboot
.. _@cboot: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cboot-cmdcboot
.. _@ccreate: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ccreate-cmdchannelcreate
.. _@cdesc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cdesc-cmdcdesc
.. _@cdestroy: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cdestroy-cmdcdestroy
.. _@cemit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cemit-cmdcemit
.. _@channels: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-channels-cmdchannels
.. _@charcreate: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-charcreate-cmdcharcreate
.. _@clock: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-clock-cmdclock
.. _@cmdsets: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cmdsets-cmdlistcmdsets
.. _@color: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-color-cmdcolortest
.. _@copy: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-copy-cmdcopy
.. _@cpattr: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cpattr-cmdcpattr
.. _@create: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-create-cmdcreate
.. _@cwho: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cwho-cmdcwho
.. _@delplayer: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-delplayer-cmddelplayer
.. _@desc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-desc-cmddesc
.. _@destroy: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-destroy-cmddestroy
.. _@dig: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-dig-cmddig
.. _@editor: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-editor-cmdeditor
.. _@emit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-emit-cmdemit
.. _@examine: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-examine-cmdexamine
.. _@find: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-find-cmdfind
.. _@help: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-help-cmdsethelp
.. _@home: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-home-cmdsethome
.. _@ic: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ic-cmdic
.. _@irc2chan: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-irc2chan-cmdirc2chan
.. _@link: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-link-cmdlink
.. _@lock: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-lock-cmdlock
.. _@mvattr: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-mvattr-cmdmvattr
.. _@name: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-name-cmdname
.. _@objects: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-objects-cmdobjects
.. _@ooc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ooc-cmdooc
.. _@open: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-open-cmdopen
.. _@option: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-option-cmdoption
.. _@password: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-password-cmdpassword
.. _@perm: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-perm-cmdperm
.. _@py: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-py-cmdpy
.. _@quell: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-quell-cmdquell
.. _@quit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-quit-cmdquit
.. _@reload: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-reload-cmdreload
.. _@reset: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-reset-cmdreset
.. _@rss2chan: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-rss2chan-cmdrss2chan
.. _@script: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-script-cmdscript
.. _@scripts: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-scripts-cmdscripts
.. _@server: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-server-cmdserverload
.. _@service: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-service-cmdservice
.. _@sessions: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-sessions-cmdsessions
.. _@set: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-set-cmdsetattribute
.. _@shutdown: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-shutdown-cmdshutdown
.. _@spawn: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-spawn-cmdspawn
.. _@tag: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-tag-cmdtag
.. _@tel: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-tel-cmdteleport
.. _@time: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-time-cmdtime
.. _@tunnel: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-tunnel-cmdtunnel
.. _@typeclass: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-typeclass-cmdtypeclass
.. _@unban: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-unban-cmdunban
.. _@unlink: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-unlink-cmdunlink
.. _@userpassword: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-userpassword-cmdnewpassword
.. _@wall: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-wall-cmdwall
.. _@wipe: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-wipe-cmdwipe
.. _\_\_unloggedin\_look\_command: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki---unloggedin-look-command-cmdunconnectedlook
.. _access: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-access-cmdaccess
.. _addcom: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-addcom-cmdaddcom
.. _allcom: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-allcom-cmdallcom
.. _command: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-command-objmanipcommand
.. _connect: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-connect-cmdunconnectedconnect
.. _create: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-create-cmdunconnectedcreate
.. _delcom: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-delcom-cmddelcom
.. _drop: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-drop-cmddrop
.. _get: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-get-cmdget
.. _give: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-give-cmdgive
.. _help: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-help-cmdunconnectedhelp
.. _home: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-home-cmdhome
.. _inventory: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-inventory-cmdinventory
.. _look: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-look-cmdooclook
.. _nick: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-nick-cmdnick
.. _page: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-page-cmdpage
.. _pose: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-pose-cmdpose
.. _quit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-quit-cmdunconnectedquit
.. _say: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-say-cmdsay
.. _who: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-who-cmdwho
.. _View Source: https://github.com/evennia/evennia/tree/master/src/commands/default/admin.py
.. _cmdset: Command-Sets.html
.. _CharacterCmdSet: https://github.com/evennia/evennia/tree/master/src/commands/default/cmdset_character.py
.. _"@ban: mailto:"@ban
.. _locks: Locks.html
.. _help\_category: Help-System.html
.. _auto-help: Help-System.html
.. _open source (admin.py): https://github.com/evennia/evennia/tree/master/src/commands/default/admin.py
.. _"@boot: mailto:"@boot
.. _PlayerCmdSet: https://github.com/evennia/evennia/tree/master/src/commands/default/cmdset_player.py
.. _"@delplayer: mailto:"@delplayer
.. _"@emit: mailto:"@emit
.. _"@perm: mailto:"@perm
.. _"@unban: mailto:"@unban
.. _"@userpassword: mailto:"@userpassword
.. _"@wall: mailto:"@wall
.. _"@batchcode: mailto:"@batchcode
.. _open source (batchprocess.py): https://github.com/evennia/evennia/tree/master/src/commands/default/batchprocess.py
.. _"@batchcommands: mailto:"@batchcommands
.. _"@alias: mailto:"@alias
.. _open source (building.py): https://github.com/evennia/evennia/tree/master/src/commands/default/building.py
.. _"@cmdsets: mailto:"@cmdsets
.. _"@copy: mailto:"@copy
.. _"@cpattr: mailto:"@cpattr
.. _"@create: mailto:"@create
.. _"@desc: mailto:"@desc
.. _"@destroy: mailto:"@destroy
.. _"@dig: mailto:"@dig
.. _"@examine: mailto:"@examine
.. _"@find: mailto:"@find
.. _"@home: mailto:"@home
.. _"@link: mailto:"@link
.. _"@lock: mailto:"@lock
.. _"@mvattr: mailto:"@mvattr
.. _"@name: mailto:"@name
.. _"@open: mailto:"@open
.. _"@script: mailto:"@script
.. _"@set: mailto:"@set
.. _"@spawn: mailto:"@spawn
.. _"@tag: mailto:"@tag
.. _"@tel: mailto:"@tel
.. _"@tunnel: mailto:"@tunnel
.. _"@typeclass: mailto:"@typeclass
.. _"@unlink: mailto:"@unlink
.. _"@wipe: mailto:"@wipe
.. _: https://github.com/evennia/evennia/tree/master/src/commands/default/
.. _"@cboot: mailto:"@cboot
.. _open source (comms.py): https://github.com/evennia/evennia/tree/master/src/commands/default/comms.py
.. _"@ccreate: mailto:"@ccreate
.. _"@cdesc: mailto:"@cdesc
.. _"@cdestroy: mailto:"@cdestroy
.. _"@cemit: mailto:"@cemit
.. _"@channels: mailto:"@channels
.. _"@clock: mailto:"@clock
.. _"@cwho: mailto:"@cwho
.. _"@irc2chan: mailto:"@irc2chan
.. _"@rss2chan: mailto:"@rss2chan
.. _open source (general.py): https://github.com/evennia/evennia/tree/master/src/commands/default/general.py
.. _"@help: mailto:"@help
.. _open source (help.py): https://github.com/evennia/evennia/tree/master/src/commands/default/help.py
.. _"@editor: mailto:"@editor
.. _open source (lineeditor.py): https://github.com/evennia/evennia/tree/master/src/commands/default/lineeditor.py
.. _"@charcreate: mailto:"@charcreate
.. _open source (player.py): https://github.com/evennia/evennia/tree/master/src/commands/default/player.py
.. _"@color: mailto:"@color
.. _"@ic: mailto:"@ic
.. _"@ooc: mailto:"@ooc
.. _"@option: mailto:"@option
.. _"@password: mailto:"@password
.. _"@quell: mailto:"@quell
.. _"@quit: mailto:"@quit
.. _SessionCmdSet: https://github.com/evennia/evennia/tree/master/src/commands/default/cmdset_session.py
.. _"@sessions: mailto:"@sessions
.. _"@about: mailto:"@about
.. _open source (system.py): https://github.com/evennia/evennia/tree/master/src/commands/default/system.py
.. _"@objects: mailto:"@objects
.. _"@py: mailto:"@py
.. _"@reload: mailto:"@reload
.. _"@reset: mailto:"@reset
.. _"@scripts: mailto:"@scripts
.. _"@server: mailto:"@server
.. _"@service: mailto:"@service
.. _"@shutdown: mailto:"@shutdown
.. _"@time: mailto:"@time
.. _UnloggedinCmdSet: https://github.com/evennia/evennia/tree/master/src/commands/default/cmdset_unloggedin.py
.. _open source (unloggedin.py): https://github.com/evennia/evennia/tree/master/src/commands/default/unloggedin.py
