Default Command Help
====================

``_

    *This page is auto-generated. Do not modify - your changes will be
    lost. Report problems to the
    `issue tracker`_.*

| The full set of default Evennia commands currently contains 92
  commands in 9 source
| files. Our policy for adding default commands is outlined `here`_.
  More
| information about how commands work can be found in the documentation
  for `Commands`_.

A-Z
---

-  ```__unloggedin_look_command```_ - look when in unlogged-in state
-  `about`_ - show Evennia info
-  `access`_ - show your current game access
-  `addcom`_ - add a channel alias and/or subscribe to a channel
-  `alias`_ - adding permanent aliases for object
-  `allcom`_ - perform admin operations on all channels
-  `ban`_ - ban an account from the server
-  `batchcode`_ - build from batch-code file
-  `batchcommands`_ - build from batch-command file
-  `boot`_ - kick an account from the server.
-  `cboot`_ - kick an account from a channel you control
-  `ccreate`_ - create a new channel
-  `cdesc`_ - describe a channel you control
-  `cdestroy`_ - destroy a channel you created
-  `cemit`_ - send an admin message to a channel you control
-  `channels`_ - list all channels available to you
-  `charcreate`_ - create a new character
-  `chardelete`_ - delete a character - this cannot be undone!
-  `clock`_ - change channel locks of a channel you control
-  `cmdsets`_ - list command sets defined on an object
-  `color`_ - testing which colors your client support
-  `command`_ - This is a parent class for some of the defining objmanip
   commands
-  `connect`_ - connect to the game
-  `copy`_ - copy an object and its properties
-  `cpattr`_ - copy attributes between objects
-  `create`_ - create a new account account
-  `create <https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-create-cmdcreate>`__
   - create new objects
-  `cwho`_ - show who is listening to a channel
-  `delcom`_ - remove a channel alias and/or unsubscribe from channel
-  `desc`_ - describe an object or the current room.
-  `destroy`_ - permanently delete objects
-  `dig`_ - build new rooms and connect them to the current location
-  `drop`_ - drop something
-  `emit`_ - admin command for emitting message to multiple objects
-  `examine`_ - get detailed information about an object
-  `find`_ - search the database for objects
-  `force`_ - forces an object to execute a command
-  `get`_ - pick up something
-  `give`_ - give away something to someone
-  `help`_ - View help or a list of topics
-  `help <https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-help-cmdunconnectedhelp>`__
   - get help when in unconnected-in state
-  `home`_ - move to your character’s home location
-  `ic`_ - control an object you have permission to puppet
-  `inventory`_ - view inventory
-  `irc2chan`_ - Link an evennia channel to an external IRC channel
-  `link`_ - link existing rooms together with exits
-  `lock`_ - assign a lock definition to an object
-  `look`_ - look while out-of-character
-  `look <https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-look-cmdlook>`__
   - look at location or object
-  `mvattr`_ - move attributes between objects
-  `name`_ - change the name and/or aliases of an object
-  `nick`_ - define a personal alias/nick by defining a string to
-  `objects`_ - statistics on objects in the database
-  `ooc`_ - stop puppeting and go ooc
-  `open`_ - open a new exit from the current room
-  `option`_ - Set an account option
-  `page`_ - send a private message to another account
-  `password`_ - change your password
-  `perm`_ - set the permissions of an account/object
-  `pose`_ - strike a pose
-  `py`_ - execute a snippet of python code
-  `quell`_ - use character’s permissions instead of account’s
-  `quit`_ - quit the game
-  `quit <https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-quit-cmdunconnectedquit>`__
   - quit when in unlogged-in state
-  `reload`_ - reload the server
-  `reset`_ - reset and reboot the server
-  `rss2chan`_ - link an evennia channel to an external RSS feed
-  `say`_ - speak as your character
-  `script`_ - attach a script to an object
-  `scripts`_ - list and manage all running scripts
-  `server`_ - show server load and memory statistics
-  `service`_ - manage system services
-  `sessions`_ - check your connected session(s)
-  `set`_ - set attribute on an object or account
-  `setdesc`_ - describe yourself
-  `sethelp`_ - Edit the help database.
-  `sethome`_ - set an object’s home location
-  `shutdown`_ - stop the server completely
-  `spawn`_ - spawn objects from prototype
-  `style`_ - In-game style options
-  `tag`_ - handles the tags of an object
-  `tel`_ - teleport object to another location
-  `time`_ - show server time statistics
-  `tunnel`_ - create new rooms in cardinal directions only
-  `typeclass`_ - set or change an object’s typeclass
-  `unban`_ - remove a ban from an account
-  `unlink`_ - remove exit-connections between rooms
-  `userpassword`_ - change the password of an account
-  `wall`_ - make an announcement to all
-  `whisper`_ - Speak privately as your character to another
-  `who`_ - list who is currently online
-  `wipe`_ - clear all attributes from an object

A-Z by source file
------------------

-  `account.py`_
-  `admin.py`_
-  `batchprocess.py`_
-  `building.py`_
-  `comms.py`_
-  `general.py`_
-  `help.py`_
-  `system.py`_
-  `unloggedin.py`_

Command details
---------------

| These are generated from the auto-documentation and are ordered by
  their source file location in
| `evennia/commands/default/`_

``account.py``
~~~~~~~~~~~~~~

`View account.py source`_

charcreate (CmdCharCreate)
^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        create a new character

        Usage:
          charcreate <charname> [= desc]

        Create a new character, optionally giving it a description. You
        may use upper-case letters in the name - you will nevertheless
        always be able to access your character using lower-case letters
        if you want.

-  **key:** *charcreate*
-  **aliases:**
-  **`locks`_:** *“cmd:pperm(Player)”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdCharCreate`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

chardelete (CmdCharDelete)
^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        delete a character - this cannot be undone!

        Usage:
            chardelete <charname>

        Permanently deletes one of your characters.

-  **key:** *chardelete*
-  **aliases:**
-  **`locks`_:** *“cmd:pperm(Player)”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdCharDelete`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

color (CmdColorTest)
^^^^^^^^^^^^^^^^^^^^

::

        testing which colors your client support

        Usage:
          color ansi||xterm256

        Prints a color map along with in-mud color codes to use to produce
        them.  It also tests what is supported in your client. Choices are
        16-color ansi (supported in most muds) or the 256-color xterm256
        standard. No checking is done to determine your client supports
        color - if not you will see rubbish appear.

-  **key:** *color*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdColorTest`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

ic (CmdIC)
^^^^^^^^^^

::

        control an object you have permission to puppet

        Usage:
          ic <character>

        Go in-character (IC) as a given Character.

        This will attempt to "become" a different object assuming you have
        the right to do so. Note that it's the ACCOUNT character that puppets
        characters/objects and which needs to have the correct permission!

        You cannot become an object that is already controlled by another
        account. In principle <character> can be any in-game object as long
        as you the account have access right to puppet it.

-  **key:** *ic*
-  **aliases:** *puppet*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdIC`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

look (CmdOOCLook)
^^^^^^^^^^^^^^^^^

::

        look while out-of-character

        Usage:
          look

        Look in the ooc state.

-  **key:** *look*
-  **aliases:** *l*, *ls*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdOOCLook`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

ooc (CmdOOC)
^^^^^^^^^^^^

::

        stop puppeting and go ooc

        Usage:
          ooc

        Go out-of-character (OOC).

        This will leave your current character and put you in a incorporeal OOC state.

-  **key:** *ooc*
-  **aliases:** *unpuppet*
-  **`locks`_:** *“cmd:pperm(Player)”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdOOC`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

option (CmdOption)
^^^^^^^^^^^^^^^^^^

::

        Set an account option

        Usage:
          option[/save] [name = value]

        Switches:
          save - Save the current option settings for future logins.
          clear - Clear the saved options.

        This command allows for viewing and setting client interface
        settings. Note that saved options may not be able to be used if
        later connecting with a client with different capabilities.

-  **key:** *option*
-  **aliases:** *options*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdOption`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

password (CmdPassword)
^^^^^^^^^^^^^^^^^^^^^^

::

        change your password

        Usage:
          password <old password> = <new password>

        Changes your password. Make sure to pick a safe one.

-  **key:** *password*
-  **aliases:**
-  **`locks`_:** *“cmd:pperm(Player)”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdPassword`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

quell (CmdQuell)
^^^^^^^^^^^^^^^^

::

        use character's permissions instead of account's

        Usage:
          quell
          unquell

        Normally the permission level of the Account is used when puppeting a
        Character/Object to determine access. This command will switch the lock
        system to make use of the puppeted Object's permissions instead. This is
        useful mainly for testing.
        Hierarchical permission quelling only work downwards, thus an Account cannot
        use a higher-permission Character to escalate their permission level.
        Use the unquell command to revert back to normal operation.

-  **key:** *quell*
-  **aliases:** *unquell*
-  **`locks`_:** *“cmd:pperm(Player)”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdQuell`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

quit (CmdQuit)
^^^^^^^^^^^^^^

::

        quit the game

        Usage:
          quit

        Switch:
          all - disconnect all connected sessions

        Gracefully disconnect your current session from the
        game. Use the /all switch to disconnect from all sessions.

-  **key:** *quit*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdQuit`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

sessions (CmdSessions)
^^^^^^^^^^^^^^^^^^^^^^

::

        check your connected session(s)

        Usage:
          sessions

        Lists the sessions currently connected to your account.

-  **key:** *sessions*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdSessions`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultSession’* of class ``SessionCmdSet``
   in `cmdset\_session.py`_.

style (CmdStyle)
^^^^^^^^^^^^^^^^

::

        In-game style options

        Usage:
          style
          style <option> = <value>

        Configure stylings for in-game display elements like table borders, help
        entriest etc. Use without arguments to see all available options.

-  **key:** *style*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdStyle`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

who (CmdWho)
^^^^^^^^^^^^

::

        list who is currently online

        Usage:
          who
          doing

        Shows who is currently online. Doing is an alias that limits info
        also for those with all permissions.

-  **key:** *who*
-  **aliases:** *doing*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdWho`` in
   `account.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

``admin.py``
~~~~~~~~~~~~

`View admin.py source`_

ban (CmdBan)
^^^^^^^^^^^^

::

        ban an account from the server

        Usage:
          ban [<name or ip> [: reason]]

        Without any arguments, shows numbered list of active bans.

        This command bans a user from accessing the game. Supply an optional
        reason to be able to later remember why the ban was put in place.

        It is often preferable to ban an account from the server than to
        delete an account with accounts/delete. If banned by name, that account
        account can no longer be logged into.

        IP (Internet Protocol) address banning allows blocking all access
        from a specific address or subnet. Use an asterisk (*) as a
        wildcard.

        Examples:
          ban thomas             - ban account 'thomas'
          ban/ip 134.233.2.111   - ban specific ip address
          ban/ip 134.233.2.*     - ban all in a subnet
          ban/ip 134.233.*.*     - even wider ban

        A single IP filter can be easy to circumvent by changing computers
        or requesting a new IP address. Setting a wide IP block filter with
        wildcards might be tempting, but remember that it may also
        accidentally block innocent users connecting from the same country
        or region.

-  **key:** *ban*
-  **aliases:** *bans*
-  **`locks`_:** *“cmd:perm(ban) or perm(Developer)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdBan`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

boot (CmdBoot)
^^^^^^^^^^^^^^

::

        kick an account from the server.

        Usage
          boot[/switches] <account obj> [: reason]

        Switches:
          quiet - Silently boot without informing account
          sid - boot by session id instead of name or dbref

        Boot an account object from the server. If a reason is
        supplied it will be echoed to the user unless /quiet is set.

-  **key:** *boot*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(boot) or perm(Admin)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdBoot`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

emit (CmdEmit)
^^^^^^^^^^^^^^

::

        admin command for emitting message to multiple objects

        Usage:
          emit[/switches] [<obj>, <obj>, ... =] <message>
          remit           [<obj>, <obj>, ... =] <message>
          pemit           [<obj>, <obj>, ... =] <message>

        Switches:
          room     -  limit emits to rooms only (default)
          accounts -  limit emits to accounts only
          contents -  send to the contents of matched objects too

        Emits a message to the selected objects or to
        your immediate surroundings. If the object is a room,
        send to its contents. remit and pemit are just
        limited forms of emit, for sending to rooms and
        to accounts respectively.

-  **key:** *emit*
-  **aliases:** *pemit*, *remit*
-  **`locks`_:** *“cmd:perm(emit) or perm(Builder)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdEmit`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

force (CmdForce)
^^^^^^^^^^^^^^^^

::

        forces an object to execute a command

        Usage:
            force <object>=<command string>

        Example:
            force bob=get stick

-  **key:** *force*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(spawn) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdForce`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

perm (CmdPerm)
^^^^^^^^^^^^^^

::

        set the permissions of an account/object

        Usage:
          perm[/switch] <object> [= <permission>[,<permission>,...]]
          perm[/switch] *<account> [= <permission>[,<permission>,...]]

        Switches:
          del     -  delete the given permission from <object> or <account>.
          account -  set permission on an account (same as adding * to name)

        This command sets/clears individual permission strings on an object
        or account. If no permission is given, list all permissions on <object>.

-  **key:** *perm*
-  **aliases:** *setperm*
-  **`locks`_:** *“cmd:perm(perm) or perm(Developer)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdPerm`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

unban (CmdUnban)
^^^^^^^^^^^^^^^^

::

        remove a ban from an account

        Usage:
          unban <banid>

        This will clear an account name/ip ban previously set with the ban
        command.  Use this command without an argument to view a numbered
        list of bans. Use the numbers in this list to select which one to
        unban.

-  **key:** *unban*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(unban) or perm(Developer)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdUnban`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

userpassword (CmdNewPassword)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        change the password of an account

        Usage:
          userpassword <user obj> = <new password>

        Set an account's password.

-  **key:** *userpassword*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(newpassword) or perm(Admin)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdNewPassword`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

wall (CmdWall)
^^^^^^^^^^^^^^

::

        make an announcement to all

        Usage:
          wall <message>

        Announces a message to all connected sessions
        including all currently unlogged in.

-  **key:** *wall*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(wall) or perm(Admin)”*
-  **```help_category```_:** *“Admin”*
-  **Source:** class ``CmdWall`` in
   `admin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

``batchprocess.py``
~~~~~~~~~~~~~~~~~~~

`View batchprocess.py source`_

batchcode (CmdBatchCode)
^^^^^^^^^^^^^^^^^^^^^^^^

::

        build from batch-code file

        Usage:
         batchcode[/interactive] <python path to file>

        Switch:
           interactive - this mode will offer more control when
                         executing the batch file, like stepping,
                         skipping, reloading etc.
           debug - auto-delete all objects that has been marked as
                   deletable in the script file (see example files for
                   syntax). This is useful so as to to not leave multiple
                   object copies behind when testing out the script.

        Runs batches of commands from a batch-code text file (*.py).

-  **key:** *batchcode*
-  **aliases:** *batchcodes*
-  **`locks`_:** *“cmd:superuser()”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdBatchCode`` in
   `batchprocess.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/batchprocess.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

batchcommands (CmdBatchCommands)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        build from batch-command file

        Usage:
         batchcommands[/interactive] <python.path.to.file>

        Switch:
           interactive - this mode will offer more control when
                         executing the batch file, like stepping,
                         skipping, reloading etc.

        Runs batches of commands from a batch-cmd text file (*.ev).

-  **key:** *batchcommands*
-  **aliases:** *batchcmd*, *batchcommand*
-  **`locks`_:** *“cmd:perm(batchcommands) or perm(Developer)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdBatchCommands`` in
   `batchprocess.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/batchprocess.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

``building.py``
~~~~~~~~~~~~~~~

`View building.py source`_

alias (CmdSetObjAlias)
^^^^^^^^^^^^^^^^^^^^^^

::

        adding permanent aliases for object

        Usage:
          alias <obj> [= [alias[,alias,alias,...]]]
          alias <obj> =
          alias/category <obj> = [alias[,alias,...]:<category>

        Switches:
          category - requires ending input with :category, to store the
            given aliases with the given category.

        Assigns aliases to an object so it can be referenced by more
        than one name. Assign empty to remove all aliases from object. If
        assigning a category, all aliases given will be using this category.

        Observe that this is not the same thing as personal aliases
        created with the 'nick' command! Aliases set with alias are
        changing the object in question, making those aliases usable
        by everyone.

-  **key:** *alias*
-  **aliases:** *setobjalias*
-  **`locks`_:** *“cmd:perm(setobjalias) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdSetObjAlias`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

cmdsets (CmdListCmdSets)
^^^^^^^^^^^^^^^^^^^^^^^^

::

        list command sets defined on an object

        Usage:
          cmdsets <obj>

        This displays all cmdsets assigned
        to a user. Defaults to yourself.

-  **key:** *cmdsets*
-  **aliases:** *listcmsets*
-  **`locks`_:** *“cmd:perm(listcmdsets) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdListCmdSets`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

command (ObjManipCommand)
^^^^^^^^^^^^^^^^^^^^^^^^^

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

-  **key:** *command*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``ObjManipCommand`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘’* of class ``<Unknown>`` in
   ` <https://github.com/evennia/evennia/tree/master/evennia/commands/default/>`__.

copy (CmdCopy)
^^^^^^^^^^^^^^

::

        copy an object and its properties

        Usage:
          copy[/reset] <original obj> [= <new_name>][;alias;alias..]
          [:<new_location>] [,<new_name2> ...]

        switch:
          reset - make a 'clean' copy off the object, thus
                  removing any changes that might have been made to the original
                  since it was first created.

        Create one or more copies of an object. If you don't supply any targets,
        one exact copy of the original object will be created with the name *_copy.

-  **key:** *copy*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(copy) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdCopy`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

cpattr (CmdCpAttr)
^^^^^^^^^^^^^^^^^^

::

        copy attributes between objects

        Usage:
          cpattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          cpattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
          cpattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          cpattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

        Switches:
          move - delete the attribute from the source object after copying.

        Example:
          cpattr coolness = Anna/chillout, Anna/nicety, Tom/nicety
          ->
          copies the coolness attribute (defined on yourself), to attributes
          on Anna and Tom.

        Copy the attribute one object to one or more attributes on another object.
        If you don't supply a source object, yourself is used.

-  **key:** *cpattr*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(cpattr) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdCpAttr`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

create (CmdCreate)
^^^^^^^^^^^^^^^^^^

::

        create new objects

        Usage:
          create[/drop] <objname>[;alias;alias...][:typeclass], <objname>...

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

           create/drop button;red : examples.red_button.RedButton

-  **key:** *create*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(create) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdCreate`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

desc (CmdDesc)
^^^^^^^^^^^^^^

::

        describe an object or the current room.

        Usage:
          desc [<obj> =] <description>

        Switches:
          edit - Open up a line editor for more advanced editing.

        Sets the "desc" attribute on an object. If an object is not given,
        describe the current room.

-  **key:** *desc*
-  **aliases:** *describe*
-  **`locks`_:** *“cmd:perm(desc) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdDesc`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

destroy (CmdDestroy)
^^^^^^^^^^^^^^^^^^^^

::

        permanently delete objects

        Usage:
           destroy[/switches] [obj, obj2, obj3, [dbref-dbref], ...]

        Switches:
           override - The destroy command will usually avoid accidentally
                      destroying account objects. This switch overrides this safety.
           force - destroy without confirmation.
        Examples:
           destroy house, roof, door, 44-78
           destroy 5-10, flower, 45
           destroy/force north

        Destroys one or many objects. If dbrefs are used, a range to delete can be
        given, e.g. 4-10. Also the end points will be deleted. This command
        displays a confirmation before destroying, to make sure of your choice.
        You can specify the /force switch to bypass this confirmation.

-  **key:** *destroy*
-  **aliases:** *delete*, *del*
-  **`locks`_:** *“cmd:perm(destroy) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdDestroy`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

dig (CmdDig)
^^^^^^^^^^^^

::

        build new rooms and connect them to the current location

        Usage:
          dig[/switches] <roomname>[;alias;alias...][:typeclass]
                [= <exit_to_there>[;alias][:typeclass]]
                   [, <exit_to_here>[;alias][:typeclass]]

        Switches:
           tel or teleport - move yourself to the new room

        Examples:
           dig kitchen = north;n, south;s
           dig house:myrooms.MyHouseTypeclass
           dig sheer cliff;cliff;sheer = climb up, climb down

        This command is a convenient way to build rooms quickly; it creates the
        new room and you can optionally set up exits back and forth between your
        current room and the new one. You can add as many aliases as you
        like to the name of the room and the exits in question; an example
        would be 'north;no;n'.

-  **key:** *dig*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(dig) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdDig`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

examine (CmdExamine)
^^^^^^^^^^^^^^^^^^^^

::

        get detailed information about an object

        Usage:
          examine [<object>[/attrname]]
          examine [*<account>[/attrname]]

        Switch:
          account - examine an Account (same as adding *)
          object - examine an Object (useful when OOC)

        The examine command shows detailed game info about an
        object and optionally a specific attribute on it.
        If object is not specified, the current location is examined.

        Append a * before the search string to examine an account.

-  **key:** *examine*
-  **aliases:** *ex*, *exam*
-  **`locks`_:** *“cmd:perm(examine) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdExamine`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

find (CmdFind)
^^^^^^^^^^^^^^

::

        search the database for objects

        Usage:
          find[/switches] <name or dbref or *account> [= dbrefmin[-dbrefmax]]
          locate - this is a shorthand for using the /loc switch.

        Switches:
          room       - only look for rooms (location=None)
          exit       - only look for exits (destination!=None)
          char       - only look for characters (BASE_CHARACTER_TYPECLASS)
          exact      - only exact matches are returned.
          loc        - display object location if exists and match has one result
          startswith - search for names starting with the string, rather than containing

        Searches the database for an object of a particular name or exact #dbref.
        Use *accountname to search for an account. The switches allows for
        limiting object matches to certain game entities. Dbrefmin and dbrefmax
        limits matches to within the given dbrefs range, or above/below if only
        one is given.

-  **key:** *find*
-  **aliases:** *search*, *locate*
-  **`locks`_:** *“cmd:perm(find) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdFind`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

link (CmdLink)
^^^^^^^^^^^^^^

::

        link existing rooms together with exits

        Usage:
          link[/switches] <object> = <target>
          link[/switches] <object> =
          link[/switches] <object>

        Switch:
          twoway - connect two exits. For this to work, BOTH <object>
                   and <target> must be exit objects.

        If <object> is an exit, set its destination to <target>. Two-way operation
        instead sets the destination to the *locations* of the respective given
        arguments.
        The second form (a lone =) sets the destination to None (same as
        the unlink command) and the third form (without =) just shows the
        currently set destination.

-  **key:** *link*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(link) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdLink`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

lock (CmdLock)
^^^^^^^^^^^^^^

::

        assign a lock definition to an object

        Usage:
          lock <object or *account>[ = <lockstring>]
          or
          lock[/switch] <object or *account>/<access_type>

        Switch:
          del - delete given access type
          view - view lock associated with given access type (default)

        If no lockstring is given, shows all locks on
        object.

        Lockstring is of the form
           access_type:[NOT] func1(args)[ AND|OR][ NOT] func2(args) ...]
        Where func1, func2 ... valid lockfuncs with or without arguments.
        Separator expressions need not be capitalized.

        For example:
           'get: id(25) or perm(Admin)'
        The 'get' lock access_type is checked e.g. by the 'get' command.
        An object locked with this example lock will only be possible to pick up
        by Admins or by an object with id=25.

        You can add several access_types after one another by separating
        them by ';', i.e:
           'get:id(25); delete:perm(Builder)'

-  **key:** *lock*
-  **aliases:** *locks*
-  **`locks`_:** *“cmd: perm(locks) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdLock`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

mvattr (CmdMvAttr)
^^^^^^^^^^^^^^^^^^

::

        move attributes between objects

        Usage:
          mvattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          mvattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
          mvattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
          mvattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

        Switches:
          copy - Don't delete the original after moving.

        Move an attribute from one object to one or more attributes on another
        object. If you don't supply a source object, yourself is used.

-  **key:** *mvattr*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(mvattr) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdMvAttr`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

name (CmdName)
^^^^^^^^^^^^^^

::

        change the name and/or aliases of an object

        Usage:
          name <obj> = <newname>;alias1;alias2

        Rename an object to something new. Use *obj to
        rename an account.

-  **key:** *name*
-  **aliases:** *rename*
-  **`locks`_:** *“cmd:perm(rename) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdName`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

open (CmdOpen)
^^^^^^^^^^^^^^

::

        open a new exit from the current room

        Usage:
          open <new exit>[;alias;alias..][:typeclass] [,<return exit>[;alias;..][:typeclass]]] = <destination>

        Handles the creation of exits. If a destination is given, the exit
        will point there. The <return exit> argument sets up an exit at the
        destination leading back to the current room. Destination name
        can be given both as a #dbref and a name, if that name is globally
        unique.

-  **key:** *open*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(open) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdOpen`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

script (CmdScript)
^^^^^^^^^^^^^^^^^^

::

        attach a script to an object

        Usage:
          script[/switch] <obj> [= script_path or <scriptkey>]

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

-  **key:** *script*
-  **aliases:** *addscript*
-  **`locks`_:** *“cmd:perm(script) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdScript`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

set (CmdSetAttribute)
^^^^^^^^^^^^^^^^^^^^^

::

        set attribute on an object or account

        Usage:
          set <obj>/<attr> = <value>
          set <obj>/<attr> =
          set <obj>/<attr>
          set *<account>/attr = <value>

        Switch:
            edit: Open the line editor (string values only)
            script: If we're trying to set an attribute on a script
            channel: If we're trying to set an attribute on a channel
            account: If we're trying to set an attribute on an account
            room: Setting an attribute on a room (global search)
            exit: Setting an attribute on an exit (global search)
            char: Setting an attribute on a character (global search)
            character: Alias for char, as above.

        Sets attributes on objects. The second form clears
        a previously set attribute while the last form
        inspects the current value of the attribute
        (if any).

        The most common data to save with this command are strings and
        numbers. You can however also set Python primitives such as lists,
        dictionaries and tuples on objects (this might be important for
        the functionality of certain custom objects).  This is indicated
        by you starting your value with one of |c'|n, |c"|n, |c(|n, |c[|n
        or |c{ |n.
        Note that you should leave a space after starting a dictionary ('{ ')
        so as to not confuse the dictionary start with a colour code like \{g.
        Remember that if you use Python primitives like this, you must
        write proper Python syntax too - notably you must include quotes
        around your strings or you will get an error.

-  **key:** *set*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(set) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdSetAttribute`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

sethome (CmdSetHome)
^^^^^^^^^^^^^^^^^^^^

::

        set an object's home location

        Usage:
          sethome <obj> [= <home_location>]
          sethom <obj>

        The "home" location is a "safety" location for objects; they
        will be moved there if their current location ceases to exist. All
        objects should always have a home location for this reason.
        It is also a convenient target of the "home" command.

        If no location is given, just view the object's home location.

-  **key:** *sethome*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(sethome) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdSetHome`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

spawn (CmdSpawn)
^^^^^^^^^^^^^^^^

::

        spawn objects from prototype

        Usage:
          spawn[/noloc] <prototype_key>
          spawn[/noloc] <prototype_dict>

          spawn/search [prototype_keykey][;tag[,tag]]
          spawn/list [tag, tag, ...]
          spawn/show [<prototype_key>]
          spawn/update <prototype_key>

          spawn/save <prototype_dict>
          spawn/edit [<prototype_key>]
          olc     - equivalent to spawn/edit

        Switches:
          noloc - allow location to be None if not specified explicitly. Otherwise,
                  location will default to caller's current location.
          search - search prototype by name or tags.
          list - list available prototypes, optionally limit by tags.
          show, examine - inspect prototype by key. If not given, acts like list.
          save - save a prototype to the database. It will be listable by /list.
          delete - remove a prototype from database, if allowed to.
          update - find existing objects with the same prototype_key and update
                   them with latest version of given prototype. If given with /save,
                   will auto-update all objects with the old version of the prototype
                   without asking first.
          edit, olc - create/manipulate prototype in a menu interface.

        Example:
          spawn GOBLIN
          spawn {"key":"goblin", "typeclass":"monster.Monster", "location":"#2"}
          spawn/save {"key": "grunt", prototype: "goblin"};;mobs;edit:all()
        
        Dictionary keys:
          |wprototype_parent  |n - name of parent prototype to use. Required if typeclass is
                            not set. Can be a path or a list for multiple inheritance (inherits
                            left to right). If set one of the parents must have a typeclass.
          |wtypeclass  |n - string. Required if prototype_parent is not set.
          |wkey        |n - string, the main object identifier
          |wlocation   |n - this should be a valid object or #dbref
          |whome       |n - valid object or #dbref
          |wdestination|n - only valid for exits (object or dbref)
          |wpermissions|n - string or list of permission strings
          |wlocks      |n - a lock-string
          |waliases    |n - string or list of strings.
          |wndb_|n<name>  - value of a nattribute (ndb_ is stripped)

          |wprototype_key|n   - name of this prototype. Unique. Used to store/retrieve from db
                                and update existing prototyped objects if desired.
          |wprototype_desc|n  - desc of this prototype. Used in listings
          |wprototype_locks|n - locks of this prototype. Limits who may use prototype
          |wprototype_tags|n  - tags of this prototype. Used to find prototype

          any other keywords are interpreted as Attributes and their values.

        The available prototypes are defined globally in modules set in
        settings.PROTOTYPE_MODULES. If spawn is used without arguments it
        displays a list of available prototypes.

-  **key:** *spawn*
-  **aliases:** *olc*
-  **`locks`_:** *“cmd:perm(spawn) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdSpawn`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

tag (CmdTag)
^^^^^^^^^^^^

::

        handles the tags of an object

        Usage:
          tag[/del] <obj> [= <tag>[:<category>]]
          tag/search <tag>[:<category]

        Switches:
          search - return all objects with a given Tag
          del - remove the given tag. If no tag is specified,
                clear all tags on object.

        Manipulates and lists tags on objects. Tags allow for quick
        grouping of and searching for objects.  If only <obj> is given,
        list all tags on the object.  If /search is used, list objects
        with the given tag.
        The category can be used for grouping tags themselves, but it
        should be used with restrain - tags on their own are usually
        enough to for most grouping schemes.

-  **key:** *tag*
-  **aliases:** *tags*
-  **`locks`_:** *“cmd:perm(tag) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdTag`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

tel (CmdTeleport)
^^^^^^^^^^^^^^^^^

::

        teleport object to another location

        Usage:
          tel/switch [<object> to||=] <target location>

        Examples:
          tel Limbo
          tel/quiet box = Limbo
          tel/tonone box

        Switches:
          quiet  - don't echo leave/arrive messages to the source/target
                   locations for the move.
          intoexit - if target is an exit, teleport INTO
                     the exit object instead of to its destination
          tonone - if set, teleport the object to a None-location. If this
                   switch is set, <target location> is ignored.
                   Note that the only way to retrieve
                   an object from a None location is by direct #dbref
                   reference. A puppeted object cannot be moved to None.
          loc - teleport object to the target's location instead of its contents

        Teleports an object somewhere. If no object is given, you yourself
        is teleported to the target location.

-  **key:** *tel*
-  **aliases:** *teleport*
-  **`locks`_:** *“cmd:perm(teleport) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdTeleport`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

tunnel (CmdTunnel)
^^^^^^^^^^^^^^^^^^

::

        create new rooms in cardinal directions only

        Usage:
          tunnel[/switch] <direction>[:typeclass] [= <roomname>[;alias;alias;...][:typeclass]]

        Switches:
          oneway - do not create an exit back to the current location
          tel - teleport to the newly created room

        Example:
          tunnel n
          tunnel n = house;mike's place;green building

        This is a simple way to build using pre-defined directions:
         |wn,ne,e,se,s,sw,w,nw|n (north, northeast etc)
         |wu,d|n (up and down)
         |wi,o|n (in and out)
        The full names (north, in, southwest, etc) will always be put as
        main name for the exit, using the abbreviation as an alias (so an
        exit will always be able to be used with both "north" as well as
        "n" for example). Opposite directions will automatically be
        created back from the new room unless the /oneway switch is given.
        For more flexibility and power in creating rooms, use dig.

-  **key:** *tunnel*
-  **aliases:** *tun*
-  **`locks`_:** *“cmd: perm(tunnel) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdTunnel`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

typeclass (CmdTypeclass)
^^^^^^^^^^^^^^^^^^^^^^^^

::

        set or change an object's typeclass

        Usage:
          typeclass[/switch] <object> [= typeclass.path]
          type                     ''
          parent                   ''
          typeclass/list/show [typeclass.path]
          swap - this is a shorthand for using /force/reset flags.
          update - this is a shorthand for using the /force/reload flag.

        Switch:
          show, examine - display the current typeclass of object (default) or, if
                given a typeclass path, show the docstring of that typeclass.
          update - *only* re-run at_object_creation on this object
                  meaning locks or other properties set later may remain.
          reset - clean out *all* the attributes and properties on the
                  object - basically making this a new clean object.
          force - change to the typeclass also if the object
                  already has a typeclass of the same name.
          list - show available typeclasses. Only typeclasses in modules actually
                 imported or used from somewhere in the code will show up here
                 (those typeclasses are still available if you know the path)

        Example:
          type button = examples.red_button.RedButton

        If the typeclass_path is not given, the current object's typeclass is
        assumed.

        View or set an object's typeclass. If setting, the creation hooks of the
        new typeclass will be run on the object. If you have clashing properties on
        the old class, use /reset. By default you are protected from changing to a
        typeclass of the same name as the one you already have - use /force to
        override this protection.

        The given typeclass must be identified by its location using python
        dot-notation pointing to the correct module and class. If no typeclass is
        given (or a wrong typeclass is given). Errors in the path or new typeclass
        will lead to the old typeclass being kept. The location of the typeclass
        module is searched from the default typeclass directory, as defined in the
        server settings.

-  **key:** *typeclass*
   <<<<<<< HEAD
   <<<<<<< HEAD
-  .. rubric:: **aliases:** *parent*, *update*, *type*, *swap*
      :name: aliases-parent-update-type-swap

-  **aliases:** *type*, *update*, *swap*, *parent*

   .. rubric:: >>>>>>> master
      :name: master

-  **aliases:** *swap*, *update*, *parent*, *type*

                               master

-  **`locks`_:** *“cmd:perm(typeclass) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  | **Source:** class ``CmdTypeclass`` in
     `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   | Belongs to command set *‘DefaultCharacter’* of class
     ``CharacterCmdSet`` in `cmdset\_character.py`_.

unlink (CmdUnLink)
^^^^^^^^^^^^^^^^^^

::

        remove exit-connections between rooms

        Usage:
          unlink <Object>

        Unlinks an object, for example an exit, disconnecting
        it from whatever it was connected to.

-  **key:** *unlink*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(unlink) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdUnLink`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

wipe (CmdWipe)
^^^^^^^^^^^^^^

::

        clear all attributes from an object

        Usage:
          wipe <object>[/<attr>[/<attr>...]]

        Example:
          wipe box
          wipe box/colour

        Wipes all of an object's attributes, or optionally only those
        matching the given attribute-wildcard search string.

-  **key:** *wipe*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(wipe) or perm(Builder)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdWipe`` in
   `building.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

``comms.py``
~~~~~~~~~~~~

`View comms.py source`_

addcom (CmdAddCom)
^^^^^^^^^^^^^^^^^^

::

        add a channel alias and/or subscribe to a channel

        Usage:
           addcom [alias=] <channel>

        Joins a given channel. If alias is given, this will allow you to
        refer to the channel by this alias rather than the full channel
        name. Subsequent calls of this command can be used to add multiple
        aliases to an already joined channel.

-  **key:** *addcom*
-  **aliases:** *aliaschan*, *chanalias*
-  **`locks`_:** *“cmd:not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdAddCom`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

allcom (CmdAllCom)
^^^^^^^^^^^^^^^^^^

::

        perform admin operations on all channels

        Usage:
          allcom [on | off | who | destroy]

        Allows the user to universally turn off or on all channels they are on, as
        well as perform a 'who' for all channels they are on. Destroy deletes all
        channels that you control.

        Without argument, works like comlist.

-  **key:** *allcom*
-  **aliases:**
-  **`locks`_:** *“cmd: not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdAllCom`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

cboot (CmdCBoot)
^^^^^^^^^^^^^^^^

::

        kick an account from a channel you control

        Usage:
           cboot[/quiet] <channel> = <account> [:reason]

        Switch:
           quiet - don't notify the channel

        Kicks an account or object from a channel you control.

-  **key:** *cboot*
-  **aliases:**
-  **`locks`_:** *“cmd: not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdCBoot`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

ccreate (CmdChannelCreate)
^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        create a new channel

        Usage:
         ccreate <new channel>[;alias;alias...] = description

        Creates a new channel owned by you.

-  **key:** *ccreate*
-  **aliases:** *channelcreate*
-  **`locks`_:** *“cmd:not pperm(channel\_banned) and pperm(Player)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdChannelCreate`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

cdesc (CmdCdesc)
^^^^^^^^^^^^^^^^

::

        describe a channel you control

        Usage:
          cdesc <channel> = <description>

        Changes the description of the channel as shown in
        channel lists.

-  **key:** *cdesc*
-  **aliases:**
-  **`locks`_:** *“cmd:not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdCdesc`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

cdestroy (CmdCdestroy)
^^^^^^^^^^^^^^^^^^^^^^

::

        destroy a channel you created

        Usage:
          cdestroy <channel>

        Destroys a channel that you control.

-  **key:** *cdestroy*
-  **aliases:**
-  **`locks`_:** *“cmd: not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdCdestroy`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

cemit (CmdCemit)
^^^^^^^^^^^^^^^^

::

        send an admin message to a channel you control

        Usage:
          cemit[/switches] <channel> = <message>

        Switches:
          sendername - attach the sender's name before the message
          quiet - don't echo the message back to sender

        Allows the user to broadcast a message over a channel as long as
        they control it. It does not show the user's name unless they
        provide the /sendername switch.

-  **key:** *cemit*
-  **aliases:** *cmsg*
-  **`locks`_:** *“cmd: not pperm(channel\_banned) and pperm(Player)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdCemit`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

channels (CmdChannels)
^^^^^^^^^^^^^^^^^^^^^^

::

        list all channels available to you

        Usage:
          channels
          clist
          comlist

        Lists all channels available to you, whether you listen to them or not.
        Use 'comlist' to only view your current channel subscriptions.
        Use addcom/delcom to join and leave channels

-  **key:** *channels*
   <<<<<<< HEAD
   <<<<<<< HEAD
-  .. rubric:: **aliases:** *chanlist*, *clist*, *channellist*,
      *comlist*, *all channels*
      :name: aliases-chanlist-clist-channellist-comlist-all-channels

-  **aliases:** *channellist*, *all channels*, *clist*, *comlist*,
   *chanlist*

   .. rubric:: >>>>>>> master
      :name: master-1

-  **aliases:** *clist*, *chanlist*, *channellist*, *comlist*, *all
   channels*

                               master

-  **`locks`_:** *“cmd: not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  | **Source:** class ``CmdChannels`` in
     `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   | Belongs to command set *‘DefaultAccount’* of class
     ``AccountCmdSet`` in `cmdset\_account.py`_.

clock (CmdClock)
^^^^^^^^^^^^^^^^

::

        change channel locks of a channel you control

        Usage:
          clock <channel> [= <lockstring>]

        Changes the lock access restrictions of a channel. If no
        lockstring was given, view the current lock definitions.

-  **key:** *clock*
-  **aliases:**
-  **`locks`_:** *“cmd:not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdClock`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

cwho (CmdCWho)
^^^^^^^^^^^^^^

::

        show who is listening to a channel

        Usage:
          cwho <channel>

        List who is connected to a given channel you have access to.

-  **key:** *cwho*
-  **aliases:**
-  **`locks`_:** *“cmd: not pperm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdCWho`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

delcom (CmdDelCom)
^^^^^^^^^^^^^^^^^^

::

        remove a channel alias and/or unsubscribe from channel

        Usage:
           delcom <alias or channel>
           delcom/all <channel>

        If the full channel name is given, unsubscribe from the
        channel. If an alias is given, remove the alias but don't
        unsubscribe. If the 'all' switch is used, remove all aliases
        for that channel.

-  **key:** *delcom*
-  **aliases:** *delaliaschan*, *delchanalias*
-  **`locks`_:** *“cmd:not perm(channel\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdDelCom`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

irc2chan (CmdIRC2Chan)
^^^^^^^^^^^^^^^^^^^^^^

::

        Link an evennia channel to an external IRC channel

        Usage:
          irc2chan[/switches] <evennia_channel> = <ircnetwork> <port> <#irchannel> <botname>[:typeclass]
          irc2chan/delete botname|#dbid

        Switches:
          /delete     - this will delete the bot and remove the irc connection
                        to the channel. Requires the botname or #dbid as input.
          /remove     - alias to /delete
          /disconnect - alias to /delete
          /list       - show all irc<->evennia mappings
          /ssl        - use an SSL-encrypted connection

        Example:
          irc2chan myircchan = irc.dalnet.net 6667 #mychannel evennia-bot
          irc2chan public = irc.freenode.net 6667 #evgaming #evbot:accounts.mybot.MyBot

        This creates an IRC bot that connects to a given IRC network and
        channel. If a custom typeclass path is given, this will be used
        instead of the default bot class.
        The bot will relay everything said in the evennia channel to the
        IRC channel and vice versa. The bot will automatically connect at
        server start, so this command need only be given once. The
        /disconnect switch will permanently delete the bot. To only
        temporarily deactivate it, use the  |wservices|n command instead.
        Provide an optional bot class path to use a custom bot.

-  **key:** *irc2chan*
-  **aliases:**
-  **`locks`_:** *“cmd:serversetting(IRC\_ENABLED) and
   pperm(Developer)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdIRC2Chan`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

page (CmdPage)
^^^^^^^^^^^^^^

::

        send a private message to another account

        Usage:
          page[/switches] [<account>,<account>,... = <message>]
          tell        ''
          page <number>

        Switch:
          last - shows who you last messaged
          list - show your last <number> of tells/pages (default)

        Send a message to target user (if online). If no
        argument is given, you will get a list of your latest messages.

-  **key:** *page*
-  **aliases:** *tell*
-  **`locks`_:** *“cmd:not pperm(page\_banned)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdPage`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

rss2chan (CmdRSS2Chan)
^^^^^^^^^^^^^^^^^^^^^^

::

        link an evennia channel to an external RSS feed

        Usage:
          rss2chan[/switches] <evennia_channel> = <rss_url>

        Switches:
          /disconnect - this will stop the feed and remove the connection to the
                        channel.
          /remove     -                                 "
          /list       - show all rss->evennia mappings

        Example:
          rss2chan rsschan = http://code.google.com/feeds/p/evennia/updates/basic

        This creates an RSS reader  that connects to a given RSS feed url. Updates
        will be echoed as a title and news link to the given channel. The rate of
        updating is set with the RSS_UPDATE_INTERVAL variable in settings (default
        is every 10 minutes).

        When disconnecting you need to supply both the channel and url again so as
        to identify the connection uniquely.

-  **key:** *rss2chan*
-  **aliases:**
-  **`locks`_:** *“cmd:serversetting(RSS\_ENABLED) and
   pperm(Developer)”*
-  **```help_category```_:** *“Comms”*
-  **Source:** class ``CmdRSS2Chan`` in
   `comms.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

``general.py``
~~~~~~~~~~~~~~

`View general.py source`_

access (CmdAccess)
^^^^^^^^^^^^^^^^^^

::

        show your current game access

        Usage:
          access

        This command shows you the permission hierarchy and
        which permission groups you are a member of.

-  **key:** *access*
-  **aliases:** *hierarchy*, *groups*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdAccess`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

drop (CmdDrop)
^^^^^^^^^^^^^^

::

        drop something

        Usage:
          drop <obj>

        Lets you drop an object from your inventory into the
        location you are currently in.

-  **key:** *drop*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdDrop`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

get (CmdGet)
^^^^^^^^^^^^

::

        pick up something

        Usage:
          get <obj>

        Picks up an object from your location and puts it in
        your inventory.

-  **key:** *get*
-  **aliases:** *grab*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdGet`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

give (CmdGive)
^^^^^^^^^^^^^^

::

        give away something to someone

        Usage:
          give <inventory obj> <to||=> <target>

        Gives an items from your inventory to another character,
        placing it in their inventory.

-  **key:** *give*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdGive`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

home (CmdHome)
^^^^^^^^^^^^^^

::

        move to your character's home location

        Usage:
          home

        Teleports you to your home location.

-  **key:** *home*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(home) or perm(Builder)”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdHome`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

inventory (CmdInventory)
^^^^^^^^^^^^^^^^^^^^^^^^

::

        view inventory

        Usage:
          inventory
          inv

        Shows your inventory.

-  **key:** *inventory*
-  **aliases:** *inv*, *i*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdInventory`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

look (CmdLook)
^^^^^^^^^^^^^^

::

        look at location or object

        Usage:
          look
          look <obj>
          look *<account>

        Observes your location or objects in your vicinity.

-  **key:** *look*
-  **aliases:** *l*, *ls*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdLook`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

nick (CmdNick)
^^^^^^^^^^^^^^

::

        define a personal alias/nick by defining a string to
        match and replace it with another on the fly

        Usage:
          nick[/switches] <string> [= [replacement_string]]
          nick[/switches] <template> = <replacement_template>
          nick/delete <string> or number
          nicks

        Switches:
          inputline - replace on the inputline (default)
          object    - replace on object-lookup
          account   - replace on account-lookup
          list      - show all defined aliases (also "nicks" works)
          delete    - remove nick by index in /list
          clearall  - clear all nicks

        Examples:
          nick hi = say Hello, I'm Sarah!
          nick/object tom = the tall man
          nick build $1 $2 = create/drop $1;$2
          nick tell $1 $2=page $1=$2
          nick tm?$1=page tallman=$1
          nick tm\=$1=page tallman=$1

        A 'nick' is a personal string replacement. Use $1, $2, ... to catch arguments.
        Put the last $-marker without an ending space to catch all remaining text. You
        can also use unix-glob matching for the left-hand side <string>:

            * - matches everything
            ? - matches 0 or 1 single characters
            [abcd] - matches these chars in any order
            [!abcd] - matches everything not among these chars
            \= - escape literal '=' you want in your <string>

        Note that no objects are actually renamed or changed by this command - your nicks
        are only available to you. If you want to permanently add keywords to an object
        for everyone to use, you need build privileges and the alias command.

-  **key:** *nick*
-  **aliases:** *nicks*, *nickname*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdNick`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

pose (CmdPose)
^^^^^^^^^^^^^^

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

-  **key:** *pose*
-  **aliases:** *emote*, *:*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdPose`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

say (CmdSay)
^^^^^^^^^^^^

::

        speak as your character

        Usage:
          say <message>

        Talk to those in your current location.

-  **key:** *say*
-  **aliases:** \*“\ *, *\ ’\*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdSay`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

setdesc (CmdSetDesc)
^^^^^^^^^^^^^^^^^^^^

::

        describe yourself

        Usage:
          setdesc <description>

        Add a description to yourself. This
        will be visible to people when they
        look at you.

-  **key:** *setdesc*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdSetDesc`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

whisper (CmdWhisper)
^^^^^^^^^^^^^^^^^^^^

::

        Speak privately as your character to another

        Usage:
          whisper <character> = <message>
          whisper <char1>, <char2> = <message>

        Talk privately to one or more characters in your current location, without
        others in the room being informed.

-  **key:** *whisper*
-  **aliases:**
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdWhisper`` in
   `general.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

``help.py``
~~~~~~~~~~~

`View help.py source`_

help (CmdHelp)
^^^^^^^^^^^^^^

::

        View help or a list of topics

        Usage:
          help <topic or command>
          help list
          help all

        This will search for help on commands and other
        topics related to the game.

-  **key:** *help*
-  **aliases:** *?*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdHelp`` in
   `help.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/help.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

sethelp (CmdSetHelp)
^^^^^^^^^^^^^^^^^^^^

::

        Edit the help database.

        Usage:
          help[/switches] <topic>[[;alias;alias][,category[,locks]] [= <text>]

        Switches:
          edit - open a line editor to edit the topic's help text.
          replace - overwrite existing help topic.
          append - add text to the end of existing topic with a newline between.
          extend - as append, but don't add a newline.
          delete - remove help topic.

        Examples:
          sethelp throw = This throws something at ...
          sethelp/append pickpocketing,Thievery = This steals ...
          sethelp/replace pickpocketing, ,attr(is_thief) = This steals ...
          sethelp/edit thievery

        This command manipulates the help database. A help entry can be created,
        appended/merged to and deleted. If you don't assign a category, the
        "General" category will be used. If no lockstring is specified, default
        is to let everyone read the help file.

-  **key:** *sethelp*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(Helper)”*
-  **```help_category```_:** *“Building”*
-  **Source:** class ``CmdSetHelp`` in
   `help.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/help.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

``system.py``
~~~~~~~~~~~~~

`View system.py source`_

about (CmdAbout)
^^^^^^^^^^^^^^^^

::

        show Evennia info

        Usage:
          about

        Display info about the game engine.

-  **key:** *about*
-  **aliases:** *version*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdAbout`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

objects (CmdObjects)
^^^^^^^^^^^^^^^^^^^^

::

        statistics on objects in the database

        Usage:
          objects [<nr>]

        Gives statictics on objects in database as well as
        a list of <nr> latest objects in database. If not
        given, <nr> defaults to 10.

-  **key:** *objects*
   <<<<<<< HEAD
-  .. rubric:: **aliases:** *stats*, *db*, *listobjs*, *listobjects*
      :name: aliases-stats-db-listobjs-listobjects

-  **aliases:** *listobjs*, *db*, *stats*, *listobjects*

                               master

-  **`locks`_:** *“cmd:perm(listobjects) or perm(Builder)”*
-  **```help_category```_:** *“System”*
-  | **Source:** class ``CmdObjects`` in
     `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   | Belongs to command set *‘DefaultCharacter’* of class
     ``CharacterCmdSet`` in `cmdset\_character.py`_.

py (CmdPy)
^^^^^^^^^^

::

        execute a snippet of python code

        Usage:
          py [cmd]
          py/edit
          py/time <cmd>
          py/clientraw <cmd>

        Switches:
          time - output an approximate execution time for <cmd>
          edit - open a code editor for multi-line code experimentation
          clientraw - turn off all client-specific escaping. Note that this may
            lead to different output depending on prototocol (such as angular brackets
            being parsed as HTML in the webclient but not in telnet clients)

        Without argument, open a Python console in-game. This is a full console,
        accepting multi-line Python code for testing and debugging. Type `exit` to
        return to the game. If Evennia is reloaded, thek console will be closed.

        Enter a line of instruction after the 'py' command to execute it
        immediately.  Separate multiple commands by ';' or open the code editor
        using the /edit switch (all lines added in editor will be executed
        immediately when closing or using the execute command in the editor).

        A few variables are made available for convenience in order to offer access
        to the system (you can import more at execution time).

        Available variables in py environment:
          self, me                   : caller
          here                       : caller.location
          evennia                    : the evennia API
          inherits_from(obj, parent) : check object inheritance

        You can explore The evennia API from inside the game by calling
        the `__doc__` property on entities:
            py evennia.__doc__
            py evennia.managers.__doc__

        |rNote: In the wrong hands this command is a severe security risk.  It
        should only be accessible by trusted server admins/superusers.|n

-  **key:** *py*
-  **aliases:** *!*
-  **`locks`_:** *“cmd:perm(py) or perm(Developer)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdPy`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

reload (CmdReload)
^^^^^^^^^^^^^^^^^^

::

        reload the server

        Usage:
          reload [reason]

        This restarts the server. The Portal is not
        affected. Non-persistent scripts will survive a reload (use
        reset to purge) and at_reload() hooks will be called.

-  **key:** *reload*
-  **aliases:** *restart*
-  **`locks`_:** *“cmd:perm(reload) or perm(Developer)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdReload`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

reset (CmdReset)
^^^^^^^^^^^^^^^^

::

        reset and reboot the server

        Usage:
          reset

        Notes:
          For normal updating you are recommended to use reload rather
          than this command. Use shutdown for a complete stop of
          everything.

        This emulates a cold reboot of the Server component of Evennia.
        The difference to shutdown is that the Server will auto-reboot
        and that it does not affect the Portal, so no users will be
        disconnected. Contrary to reload however, all shutdown hooks will
        be called and any non-database saved scripts, ndb-attributes,
        cmdsets etc will be wiped.

-  **key:** *reset*
-  **aliases:** *reboot*
-  **`locks`_:** *“cmd:perm(reload) or perm(Developer)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdReset`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

scripts (CmdScripts)
^^^^^^^^^^^^^^^^^^^^

::

        list and manage all running scripts

        Usage:
          scripts[/switches] [#dbref, key, script.path or <obj>]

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

        Use script for managing commands on objects.

-  **key:** *scripts*
-  **aliases:** *globalscript*, *listscripts*
-  **`locks`_:** *“cmd:perm(listscripts) or perm(Admin)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdScripts`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

server (CmdServerLoad)
^^^^^^^^^^^^^^^^^^^^^^

::

        show server load and memory statistics

        Usage:
           server[/mem]

        Switches:
            mem - return only a string of the current memory usage
            flushmem - flush the idmapper cache

        This command shows server load statistics and dynamic memory
        usage. It also allows to flush the cache of accessed database
        objects.

        Some Important statistics in the table:

        |wServer load|n is an average of processor usage. It's usually
        between 0 (no usage) and 1 (100% usage), but may also be
        temporarily higher if your computer has multiple CPU cores.

        The |wResident/Virtual memory|n displays the total memory used by
        the server process.

        Evennia |wcaches|n all retrieved database entities when they are
        loaded by use of the idmapper functionality. This allows Evennia
        to maintain the same instances of an entity and allowing
        non-persistent storage schemes. The total amount of cached objects
        are displayed plus a breakdown of database object types.

        The |wflushmem|n switch allows to flush the object cache. Please
        note that due to how Python's memory management works, releasing
        caches may not show you a lower Residual/Virtual memory footprint,
        the released memory will instead be re-used by the program.

-  **key:** *server*
-  **aliases:** *serverprocess*, *serverload*
-  **`locks`_:** *“cmd:perm(list) or perm(Developer)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdServerLoad`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

service (CmdService)
^^^^^^^^^^^^^^^^^^^^

::

        manage system services

        Usage:
          service[/switch] <service>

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

-  **key:** *service*
-  **aliases:** *services*
-  **`locks`_:** *“cmd:perm(service) or perm(Developer)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdService`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

shutdown (CmdShutdown)
^^^^^^^^^^^^^^^^^^^^^^

::

        stop the server completely

        Usage:
          shutdown [announcement]

        Gracefully shut down both Server and Portal.

-  **key:** *shutdown*
-  **aliases:**
-  **`locks`_:** *“cmd:perm(shutdown) or perm(Developer)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdShutdown`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultAccount’* of class ``AccountCmdSet``
   in `cmdset\_account.py`_.

time (CmdTime)
^^^^^^^^^^^^^^

::

        show server time statistics

        Usage:
          time

        List Server time statistics such as uptime
        and the current time stamp.

-  **key:** *time*
-  **aliases:** *uptime*
-  **`locks`_:** *“cmd:perm(time) or perm(Player)”*
-  **```help_category```_:** *“System”*
-  **Source:** class ``CmdTime`` in
   `system.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py>`__.
   Belongs to command set *‘DefaultCharacter’* of class
   ``CharacterCmdSet`` in `cmdset\_character.py`_.

``unloggedin.py``
~~~~~~~~~~~~~~~~~

`View unloggedin.py source`_

\_\_unloggedin\_look\_command (CmdUnconnectedLook)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        look when in unlogged-in state

        Usage:
          look

        This is an unconnected version of the look command for simplicity.

        This is called by the server and kicks everything in gear.
        All it does is display the connect screen.

-  **key:** \*\_\_unloggedin\_look\_command\*
-  **aliases:** *l*, *look*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdUnconnectedLook`` in
   `unloggedin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/unloggedin.py>`__.
   Belongs to command set *‘DefaultUnloggedin’* of class
   ``UnloggedinCmdSet`` in `cmdset\_unloggedin.py`_.

*OBS: This is a [[System Command\|Commands]]. System commands have fixed
keys and are called by the server in specific situations.*

connect (CmdUnconnectedConnect)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        connect to the game

        Usage (at login screen):
          connect accountname password
          connect "account name" "pass word"

        Use the create command to first create an account before logging in.

        If you have spaces in your name, enclose it in double quotes.

-  **key:** *connect*
   <<<<<<< HEAD
   <<<<<<< HEAD
-  .. rubric:: **aliases:** *con*, *conn*, *co*
      :name: aliases-con-conn-co

-  **aliases:** *con*, *co*, *conn*

   .. rubric:: >>>>>>> master
      :name: master-2

-  **aliases:** *co*, *conn*, *con*

                               master

-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  | **Source:** class ``CmdUnconnectedConnect`` in
     `unloggedin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/unloggedin.py>`__.
   | Belongs to command set *‘DefaultUnloggedin’* of class
     ``UnloggedinCmdSet`` in `cmdset\_unloggedin.py`_.

create (CmdUnconnectedCreate)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

::

        create a new account account

        Usage (at login screen):
          create <accountname> <password>
          create "account name" "pass word"

        This creates a new account account.

        If you have spaces in your name, enclose it in double quotes.

-  **key:** *create*
-  **aliases:** *cre*, *cr*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdUnconnectedCreate`` in
   `unloggedin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/unloggedin.py>`__.
   Belongs to command set *‘DefaultUnloggedin’* of class
   ``UnloggedinCmdSet`` in `cmdset\_unloggedin.py`_.

help (CmdUnconnectedHelp)
^^^^^^^^^^^^^^^^^^^^^^^^^

::

        get help when in unconnected-in state

        Usage:
          help

        This is an unconnected version of the help command,
        for simplicity. It shows a pane of info.

-  **key:** *help*
-  **aliases:** *?*, *h*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdUnconnectedHelp`` in
   `unloggedin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/unloggedin.py>`__.
   Belongs to command set *‘DefaultUnloggedin’* of class
   ``UnloggedinCmdSet`` in `cmdset\_unloggedin.py`_.

quit (CmdUnconnectedQuit)
^^^^^^^^^^^^^^^^^^^^^^^^^

::

        quit when in unlogged-in state

        Usage:
          quit

        We maintain a different version of the quit command
        here for unconnected accounts for the sake of simplicity. The logged in
        version is a bit more complicated.

-  **key:** *quit*
-  **aliases:** *qu*, *q*
-  **`locks`_:** *“cmd:all()”*
-  **```help_category```_:** *“General”*
-  **Source:** class ``CmdUnconnectedQuit`` in
   `unloggedin.py <https://github.com/evennia/evennia/tree/master/evennia/commands/default/unloggedin.py>`__.
   Belongs to command set *‘DefaultUnloggedin’* of class
   ``UnloggedinCmdSet`` in `cmdset\_unloggedin.py`_.

.. _: Auto-generated-listing-of-default-Evennia-commands
.. _issue tracker: https://github.com/evennia/evennia/issues
.. _here: Using-Mux-as-a-Standard
.. _Commands: Commands.html
.. _``__unloggedin_look_command``: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-%60--unloggedin-look-command%60-cmdunconnectedlook
.. _about: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-about-cmdabout
.. _access: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-access-cmdaccess
.. _addcom: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-addcom-cmdaddcom
.. _alias: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-alias-cmdsetobjalias
.. _allcom: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-allcom-cmdallcom
.. _ban: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ban-cmdban
.. _batchcode: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-batchcode-cmdbatchcode
.. _batchcommands: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-batchcommands-cmdbatchcommands
.. _boot: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-boot-cmdboot
.. _cboot: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cboot-cmdcboot
.. _ccreate: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ccreate-cmdchannelcreate
.. _cdesc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cdesc-cmdcdesc
.. _cdestroy: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cdestroy-cmdcdestroy
.. _cemit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cemit-cmdcemit
.. _channels: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-channels-cmdchannels
.. _charcreate: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-charcreate-cmdcharcreate
.. _chardelete: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-chardelete-cmdchardelete
.. _clock: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-clock-cmdclock
.. _cmdsets: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cmdsets-cmdlistcmdsets
.. _color: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-color-cmdcolortest
.. _command: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-command-objmanipcommand
.. _connect: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-connect-cmdunconnectedconnect
.. _copy: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-copy-cmdcopy
.. _cpattr: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cpattr-cmdcpattr
.. _create: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-create-cmdunconnectedcreate
.. _cwho: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-cwho-cmdcwho
.. _delcom: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-delcom-cmddelcom
.. _desc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-desc-cmddesc
.. _destroy: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-destroy-cmddestroy
.. _dig: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-dig-cmddig
.. _drop: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-drop-cmddrop
.. _emit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-emit-cmdemit
.. _examine: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-examine-cmdexamine
.. _find: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-find-cmdfind
.. _force: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-force-cmdforce
.. _get: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-get-cmdget
.. _give: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-give-cmdgive
.. _help: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-help-cmdhelp
.. _home: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-home-cmdhome
.. _ic: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ic-cmdic
.. _inventory: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-inventory-cmdinventory
.. _irc2chan: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-irc2chan-cmdirc2chan
.. _link: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-link-cmdlink
.. _lock: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-lock-cmdlock
.. _look: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-look-cmdooclook
.. _mvattr: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-mvattr-cmdmvattr
.. _name: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-name-cmdname
.. _nick: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-nick-cmdnick
.. _objects: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-objects-cmdobjects
.. _ooc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-ooc-cmdooc
.. _open: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-open-cmdopen
.. _option: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-option-cmdoption
.. _page: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-page-cmdpage
.. _password: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-password-cmdpassword
.. _perm: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-perm-cmdperm
.. _pose: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-pose-cmdpose
.. _py: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-py-cmdpy
.. _quell: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-quell-cmdquell
.. _quit: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-quit-cmdquit
.. _reload: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-reload-cmdreload
.. _reset: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-reset-cmdreset
.. _rss2chan: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-rss2chan-cmdrss2chan
.. _say: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-say-cmdsay
.. _script: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-script-cmdscript
.. _scripts: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-scripts-cmdscripts
.. _server: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-server-cmdserverload
.. _service: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-service-cmdservice
.. _sessions: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-sessions-cmdsessions
.. _set: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-set-cmdsetattribute
.. _setdesc: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-setdesc-cmdsetdesc
.. _sethelp: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-sethelp-cmdsethelp
.. _sethome: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-sethome-cmdsethome
.. _shutdown: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-shutdown-cmdshutdown
.. _spawn: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-spawn-cmdspawn
.. _style: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-style-cmdstyle
.. _tag: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-tag-cmdtag
.. _tel: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-tel-cmdteleport
.. _time: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-time-cmdtime
.. _tunnel: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-tunnel-cmdtunnel
.. _typeclass: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-typeclass-cmdtypeclass
.. _unban: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-unban-cmdunban
.. _unlink: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-unlink-cmdunlink
.. _userpassword: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-userpassword-cmdnewpassword
.. _wall: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-wall-cmdwall
.. _whisper: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-whisper-cmdwhisper
.. _who: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-who-cmdwho
.. _wipe: https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-wipe-cmdwipe
.. _account.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#accountpy
.. _admin.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#adminpy
.. _batchprocess.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#batchprocesspy
.. _building.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#buildingpy
.. _comms.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#commspy
.. _general.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#generalpy
.. _help.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#helppy
.. _system.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#systempy
.. _unloggedin.py: https://github.com/evennia/evennia/wiki/Default-Command-Help#unloggedinpy
.. _evennia/commands/default/: https://github.com/evennia/evennia/tree/master/evennia/commands/default/
.. _View account.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/account.py
.. _locks: Locks.html
.. _``help_category``: Help-System.html
.. _cmdset\_account.py: https://github.com/evennia/evennia/tree/master/evennia/commands/default/cmdset_account.py
.. _cmdset\_session.py: https://github.com/evennia/evennia/tree/master/evennia/commands/default/cmdset_session.py
.. _View admin.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/admin.py
.. _cmdset\_character.py: https://github.com/evennia/evennia/tree/master/evennia/commands/default/cmdset_character.py
.. _View batchprocess.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/batchprocess.py
.. _View building.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/building.py
.. _View comms.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/comms.py
.. _View general.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/general.py
.. _View help.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/help.py
.. _View system.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/system.py
.. _View unloggedin.py source: https://github.com/evennia/evennia/tree/master/evennia/commands/default/unloggedin.py
.. _cmdset\_unloggedin.py: https://github.com/evennia/evennia/tree/master/evennia/commands/default/cmdset_unloggedin.py
