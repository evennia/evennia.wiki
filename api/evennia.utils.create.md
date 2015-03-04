
**Source:** [evennia/utils/create.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L0) | **[^up](evennia.utils)**

-------------------

> This module gathers all the essential database-creation
> functions for the game engine's various object types.
> 
> Only objects created 'stand-alone' are in here, e.g. object Attributes
> are always created directly through their respective objects.
> 
> Each creation_* function also has an alias named for the entity being
> created, such as create_object() and object().  This is for
> consistency with the utils.search module and allows you to do the
> shorter "create.object()".
> 
> The respective object managers hold more methods for manipulating and
> searching objects already existing in the database.
> 
> Models covered:
> Objects
> Scripts
> Help
> Message
> Channel
> Players

-------------------

**Module functions**

- [channel](evennia.utils.create#channel)
- [create_channel](evennia.utils.create#create_channel)
- [create_help_entry](evennia.utils.create#create_help_entry)
- [create_message](evennia.utils.create#create_message)
- [create_object](evennia.utils.create#create_object)
- [create_player](evennia.utils.create#create_player)
- [create_script](evennia.utils.create#create_script)
- [help_entry](evennia.utils.create#help_entry)
- [message](evennia.utils.create#message)
- [object](evennia.utils.create#object)
- [player](evennia.utils.create#player)
- [script](evennia.utils.create#script)

-------------------

 **Module classes**

- DatabaseError
  - IntegrityError

_(classes found in this module are **bold**)_

-------------------

### create_channel

```python
create_channel(key, aliases=None, desc=None, locks=None, keep_log=True, typeclass=None)
```
**Source:** [evennia/utils/create.py#L273](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L273)

> Create A communication Channel. A Channel serves as a central
> hub for distributing Msgs to groups of people without
> specifying the receivers explicitly. Instead players may
> 'connect' to the channel and follow the flow of messages. By
> default the channel allows access to all old messages, but
> this can be turned off with the keep_log switch.
> 
> key - this must be unique.
> aliases - list of alternative (likely shorter) keynames.
> locks - lock string definitions


### create_channel

```python
create_channel(key, aliases=None, desc=None, locks=None, keep_log=True, typeclass=None)
```
**Source:** [evennia/utils/create.py#L273](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L273)

> Create A communication Channel. A Channel serves as a central
> hub for distributing Msgs to groups of people without
> specifying the receivers explicitly. Instead players may
> 'connect' to the channel and follow the flow of messages. By
> default the channel allows access to all old messages, but
> this can be turned off with the keep_log switch.
> 
> key - this must be unique.
> aliases - list of alternative (likely shorter) keynames.
> locks - lock string definitions


### create_help_entry

```python
create_help_entry(key, entrytext, category="General", locks=None)
```
**Source:** [evennia/utils/create.py#L193](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L193)

> Create a static help entry in the help database. Note that Command
> help entries are dynamic and directly taken from the __doc__ entries
> of the command. The database-stored help entries are intended for more
> general help on the game, more extensive info, in-game setting information
> and so on.


### create_message

```python
create_message(senderobj, message, channels=None, receivers=None, locks=None, header=None)
```
**Source:** [evennia/utils/create.py#L229](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L229)

> Create a new communication message. Msgs are used for all
> player-to-player communication, both between individual players
> and over channels.
> senderobj - the player sending the message. This must be the actual object.
> message - text with the message. Eventual headers, titles etc
>   should all be included in this text string. Formatting
>   will be retained.
> channels - a channel or a list of channels to send to. The channels
>   may be actual channel objects or their unique key strings.
> receivers - a player to send to, or a list of them. May be Player objects
>   or playernames.
> locks - lock definition string
> header - mime-type or other optional information for the message
> 
> The Comm system is created very open-ended, so it's fully possible
> to let a message both go to several channels and to several receivers
> at the same time, it's up to the command definitions to limit this as
> desired.


### create_object

```python
create_object(typeclass=None, key=None, location=None, home=None, permissions=None, locks=None, aliases=None, destination=None, report_to=None, nohome=False)
```
**Source:** [evennia/utils/create.py#L55](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L55)

> Create a new in-game object.
> 
> keywords:
>   typeclass - class or python path to a typeclass
>   key - name of the new object. If not set, a name of #dbref will be set.
>   home - obj or #dbref to use as the object's home location
>   permissions - a comma-separated string of permissions
>   locks - one or more lockstrings, separated by semicolons
>   aliases - a list of alternative keys
>   destination - obj or #dbref to use as an Exit's target
> 
>   nohome - this allows the creation of objects without a default home location;
>   only used when creating the default location itself or during unittests


### create_player

```python
create_player(key, email, password, typeclass=None, is_superuser=False, locks=None, permissions=None, report_to=None)
```
**Source:** [evennia/utils/create.py#L315](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L315)

> This creates a new player.
> 
> key - the player's name. This should be unique.
> email - email on valid addr@addr.domain form.
> password - password in cleartext
> is_superuser - wether or not this player is to be a superuser
> locks - lockstring
> permission - list of permissions
> report_to - an object with a msg() method to report errors to. If
>   not given, errors will be logged.
> 
> Will return the Player-typeclass or None/raise Exception if the
> Typeclass given failed to load.
> 
> Concerning is_superuser:
> Usually only the server admin should need to be superuser, all
> other access levels can be handled with more fine-grained
> permissions or groups. A superuser bypasses all lock checking
> operations and is thus not suitable for play-testing the game.


### create_script

```python
create_script(typeclass, key=None, obj=None, player=None, locks=None, interval=None, start_delay=None, repeats=None, persistent=None, autostart=True, report_to=None)
```
**Source:** [evennia/utils/create.py#L122](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L122)

> Create a new script. All scripts are a combination
> of a database object that communicates with the
> database, and an typeclass that 'decorates' the
> database object into being different types of scripts.
> It's behaviour is similar to the game objects except
> scripts has a time component and are more limited in
> scope.
> 
> Argument 'typeclass' can be either an actual
> typeclass object or a python path to such an object.
> Only set key here if you want a unique name for this
> particular script (set it in config to give
> same key to all scripts of the same type). Set obj
> to tie this script to a particular object.
> 
> See evennia.scripts.manager for methods to manipulate existing
> scripts in the database.
> 
> report_to is an obtional object to receive error messages.
>   If report_to is not set, an Exception with the
>   error will be raised. If set, this method will
>   return None upon errors.


### create_help_entry

```python
create_help_entry(key, entrytext, category="General", locks=None)
```
**Source:** [evennia/utils/create.py#L193](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L193)

> Create a static help entry in the help database. Note that Command
> help entries are dynamic and directly taken from the __doc__ entries
> of the command. The database-stored help entries are intended for more
> general help on the game, more extensive info, in-game setting information
> and so on.


### create_message

```python
create_message(senderobj, message, channels=None, receivers=None, locks=None, header=None)
```
**Source:** [evennia/utils/create.py#L229](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L229)

> Create a new communication message. Msgs are used for all
> player-to-player communication, both between individual players
> and over channels.
> senderobj - the player sending the message. This must be the actual object.
> message - text with the message. Eventual headers, titles etc
>   should all be included in this text string. Formatting
>   will be retained.
> channels - a channel or a list of channels to send to. The channels
>   may be actual channel objects or their unique key strings.
> receivers - a player to send to, or a list of them. May be Player objects
>   or playernames.
> locks - lock definition string
> header - mime-type or other optional information for the message
> 
> The Comm system is created very open-ended, so it's fully possible
> to let a message both go to several channels and to several receivers
> at the same time, it's up to the command definitions to limit this as
> desired.


### create_object

```python
create_object(typeclass=None, key=None, location=None, home=None, permissions=None, locks=None, aliases=None, destination=None, report_to=None, nohome=False)
```
**Source:** [evennia/utils/create.py#L55](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L55)

> Create a new in-game object.
> 
> keywords:
>   typeclass - class or python path to a typeclass
>   key - name of the new object. If not set, a name of #dbref will be set.
>   home - obj or #dbref to use as the object's home location
>   permissions - a comma-separated string of permissions
>   locks - one or more lockstrings, separated by semicolons
>   aliases - a list of alternative keys
>   destination - obj or #dbref to use as an Exit's target
> 
>   nohome - this allows the creation of objects without a default home location;
>   only used when creating the default location itself or during unittests


### create_player

```python
create_player(key, email, password, typeclass=None, is_superuser=False, locks=None, permissions=None, report_to=None)
```
**Source:** [evennia/utils/create.py#L315](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L315)

> This creates a new player.
> 
> key - the player's name. This should be unique.
> email - email on valid addr@addr.domain form.
> password - password in cleartext
> is_superuser - wether or not this player is to be a superuser
> locks - lockstring
> permission - list of permissions
> report_to - an object with a msg() method to report errors to. If
>   not given, errors will be logged.
> 
> Will return the Player-typeclass or None/raise Exception if the
> Typeclass given failed to load.
> 
> Concerning is_superuser:
> Usually only the server admin should need to be superuser, all
> other access levels can be handled with more fine-grained
> permissions or groups. A superuser bypasses all lock checking
> operations and is thus not suitable for play-testing the game.


### create_script

```python
create_script(typeclass, key=None, obj=None, player=None, locks=None, interval=None, start_delay=None, repeats=None, persistent=None, autostart=True, report_to=None)
```
**Source:** [evennia/utils/create.py#L122](https://github.com/evennia/evennia/blob/master/evennia/utils/create.py#L122)

> Create a new script. All scripts are a combination
> of a database object that communicates with the
> database, and an typeclass that 'decorates' the
> database object into being different types of scripts.
> It's behaviour is similar to the game objects except
> scripts has a time component and are more limited in
> scope.
> 
> Argument 'typeclass' can be either an actual
> typeclass object or a python path to such an object.
> Only set key here if you want a unique name for this
> particular script (set it in config to give
> same key to all scripts of the same type). Set obj
> to tie this script to a particular object.
> 
> See evennia.scripts.manager for methods to manipulate existing
> scripts in the database.
> 
> report_to is an obtional object to receive error messages.
>   If report_to is not set, an Exception with the
>   error will be raised. If set, this method will
>   return None upon errors.





