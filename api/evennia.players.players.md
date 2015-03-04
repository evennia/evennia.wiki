
----------------
|[evennia/players/players.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L0) | **[^up](evennia.players)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
     - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
     - [lazy_property](evennia.utils.utils#lazy_property)
   - AbstractUser
     - [PlayerDB](evennia.players.models#playerdb)
       - _**[DefaultPlayer](evennia.players.players#defaultplayer)**_
         - _**[DefaultGuest](evennia.players.players#defaultguest)**_
   - [PlayerDBManager](evennia.players.manager#playerdbmanager)
     - [PlayerManager](evennia.players.manager#playermanager)
   - [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
     - [NickHandler](evennia.typeclasses.attributes#nickhandler)
   - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
     - [PlayerManager](evennia.players.manager#playermanager)
   - [TypedObject](evennia.typeclasses.models#typedobject)
     - [ChannelDB](evennia.comms.models#channeldb)
     - [PlayerDB](evennia.players.models#playerdb)
       - _**[DefaultPlayer](evennia.players.players#defaultplayer)**_
         - _**[DefaultGuest](evennia.players.players#defaultguest)**_
   - [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
     - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

> Typeclass for Player objects
> 
> Note that this object is primarily intended to
> store OOC information, not game info! This
> object represents the actual user (not their
> character) and has NO actual precence in the
> game world (this is handled by the associated
> character object, so you should customize that
> instead for most things).

-------------------

## DefaultGuest

--------
|[evennia/players/players.py#L696](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L696)|
--------

> This class is used for guest logins. Unlike Players, Guests and their
> characters are deleted after disconnection.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.




#### Handler: `DefaultGuest.cmdset`
#### Handler: `DefaultGuest.nicks`
#### Handler: `DefaultGuest.scripts`

### DefaultGuest.access

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```
--------
|[evennia/players/players.py#L484](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L484)|
--------

> Determines if another object has permission to access this object
> in whatever way.
> 
>   accessing_obj (Object)- object trying to access this one
>   access_type (string) - type of access sought
>   default (bool) - what to return if no lock of access_type was found
>   **kwargs - passed to the at_access hook along with the result.

### DefaultGuest.at_access

```python
at_access(self, result, accessing_obj, access_type=None, **kwargs)
```
--------
|[evennia/players/players.py#L578](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L578)|
--------

> This is called with the result of an access call, along with
> any kwargs used for that call. The return of this method does
> not affect the result of the lock check. It can be used e.g. to
> customize error messages in a central location or other effects
> based on the access result.

### DefaultGuest.at_cmdset_get

```python
at_cmdset_get(self, **kwargs)
```
--------
|[evennia/players/players.py#L588](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L588)|
--------

> Called just before cmdsets on this player are requested by the
> command handler. If changes need to be done on the fly to the
> cmdset before passing them on to the cmdhandler, this is the
> place to do it.  This is called also if the player currently
> have no cmdsets.  kwargs are usually not used unless the
> cmdset is generated dynamically.

### DefaultGuest.at_disconnect

```python
at_disconnect(self)
```
--------
|[evennia/players/players.py#L709](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L709)|
--------

> A Guest's characters aren't meant to linger on the server. When a
> Guest disconnects, we remove its character.

### DefaultGuest.at_first_login

```python
at_first_login(self)
```
--------
|[evennia/players/players.py#L599](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L599)|
--------

> Called the very first time this player logs into the game.

### DefaultGuest.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/players/players.py#L556](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L556)|
--------

> This is a generic hook called by Evennia when this object is
> saved to the database the very first time.  You generally
> don't override this method but the hooks called by it.

### DefaultGuest.at_init

```python
at_init(self)
```
--------
|[evennia/players/players.py#L537](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L537)|
--------

> This is always called whenever this object is initiated --
> that is, whenever it its typeclass is cached from memory. This
> happens on-demand first time the object is used or activated
> in some way after being created but also after each server
> restart or reload. In the case of player objects, this usually
> happens the moment the player logs in or reconnects after a
> reload.

### DefaultGuest.at_message_receive

```python
at_message_receive(self, message, from_obj=None)
```
--------
|[evennia/players/players.py#L664](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L664)|
--------

> Called when any text is emitted to this
> object. If it returns False, no text
> will be sent automatically.

### DefaultGuest.at_message_send

```python
at_message_send(self, message, to_object=None)
```
--------
|[evennia/players/players.py#L672](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L672)|
--------

> Called whenever this object tries to send text
> to another object. Only called if the object supplied
> itself as a sender in the msg() call.

### DefaultGuest.at_player_creation

```python
at_player_creation(self)
```
--------
|[evennia/players/players.py#L525](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L525)|
--------

> This is called once, the very first time
> the player is created (i.e. first time they
> register with the game). It's a good place
> to store attributes all players should have,
> like configuration values etc.

### DefaultGuest.at_post_disconnect

```python
at_post_disconnect(self)
```
--------
|[evennia/players/players.py#L728](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L728)|
--------

> Guests aren't meant to linger on the server, either. We need to wait
> until after the Guest disconnects to delete it, though.

### DefaultGuest.at_post_login

```python
at_post_login(self, sessid=None)
```
--------
|[evennia/players/players.py#L701](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L701)|
--------

> In theory, guests only have one character regardless of which
> MULTISESSION_MODE we're in. They don't get a choice.

### DefaultGuest.at_pre_login

```python
at_pre_login(self)
```
--------
|[evennia/players/players.py#L605](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L605)|
--------

> Called every time the user logs in, just before the actual
> login-state is set.

### DefaultGuest.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/players/players.py#L680](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L680)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### DefaultGuest.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/players.py#L719](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L719)|
--------

> We repeat at_disconnect() here just to be on the safe side.

### DefaultGuest.basetype_setup

```python
basetype_setup(self)
```
--------
|[evennia/players/players.py#L511](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L511)|
--------

> This sets up the basic properties for a player.
> Overload this with at_player_creation rather than
> changing this method.

### DefaultGuest.check_permstring

```python
check_permstring(self, permstring=None)
```
--------
|[evennia/players/players.py#L498](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L498)|
--------

> This explicitly checks the given string against this object's
> 'permissions' property without involving any locks.
> 
> permstring (string) - permission string that need to match a permission
>   on the object. (example: 'Builders')
> Note that this method does -not- call the at_access hook.

### DefaultGuest.delete

```python
delete(self, *args, **kwargs)
```
--------
|[evennia/players/players.py#L312](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L312)|
--------

> Deletes the player permanently.

### DefaultGuest.disconnect_session_from_player

```python
disconnect_session_from_player(self, sessid=None)
```
--------
|[evennia/players/players.py#L148](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L148)|
--------

> Access method for disconnecting a given session from the player
> (connection happens automatically in the sessionhandler)

### DefaultGuest.execute_cmd

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```
--------
|[evennia/players/players.py#L370](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L370)|
--------

> Do something as this player. This method is never called normally,
> but only when the player object itself is supposed to execute the
> command. It takes player nicks into account, but not nicks of
> eventual puppets.
> 
> raw_string - raw command input coming from the command line.
> sessid - the optional session id to be responsible for the command-send
> **kwargs - other keyword arguments will be added to the found command
>   object instace as variables before it executes. This is
>   unused by default Evennia but may be used to set flags and
>   change operating paramaters for commands at run-time.

### DefaultGuest.get_all_puppets

```python
get_all_puppets(self, return_dbobj=False)
```
--------
|[evennia/players/players.py#L286](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L286)|
--------

> Get all currently puppeted objects as a list

### DefaultGuest.get_all_sessions

```python
get_all_sessions(self)
```
--------
|[evennia/players/players.py#L140](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L140)|
--------

> Return all sessions connected to this player

### DefaultGuest.get_puppet

```python
get_puppet(self, sessid, return_dbobj=False)
```
--------
|[evennia/players/players.py#L270](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L270)|
--------

> Get an object puppeted by this session through this player. This is
> the main method for retrieving the puppeted object from the
> player's end.
> 
> sessid - return character connected to this sessid,

### DefaultGuest.get_session

```python
get_session(self, sessid=None)
```
--------
|[evennia/players/players.py#L130](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L130)|
--------

> Return session with given sessid connected to this player.
> note that the sessionhandler also accepts sessid as an iterable.

### DefaultGuest.is_typeclass

```python
is_typeclass(self, typeclass, exact=False)
```
--------
|[evennia/players/players.py#L431](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L431)|
--------

> Returns true if this object has this type
>   OR has a typeclass which is an subclass of
>   the given typeclass.
> 
> typeclass - can be a class object or the
>   python path to such an object to match against.
> 
> exact - returns true only if the object's
>   type is exactly this typeclass, ignoring
>   parents.
> 
> #### Returns: Boolean

### DefaultGuest.msg

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```
--------
|[evennia/players/players.py#L329](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L329)|
--------

> Evennia -> User
> This is the main route for sending data back to the user from the
> server.
> 
> #### Args:
>  - **text** (str, optional):  text data to send
>  - **from_obj** (Object or Player, optional):  object sending. If given,
>   its at_msg_send() hook will be called.
>  - **sessid** (int or list, optional):  session id or ids to receive this
>   send. If given, overrules MULTISESSION_MODE.
> #### Notes:
> All other keywords are passed on to the protocol.

### DefaultGuest.puppet_object

```python
puppet_object(self, sessid, obj=None)
```
--------
|[evennia/players/players.py#L163](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L163)|
--------

> Use the given session to control (puppet) the given object (usually
> a Character type).
> 
> #### Args:
>  - **sessid** (int):  session id of session to connect
>  - **obj** (Object):  the object to start puppeting
> 
> Raises:
> RuntimeError with message if puppeting is not possible
> 
> returns True if successful, False otherwise

### DefaultGuest.search

```python
search(self, searchdata, return_puppet=False, nofound_string=None, multimatch_string=None, **kwargs)
```
--------
|[evennia/players/players.py#L399](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L399)|
--------

> This is similar to the ObjectDB search method but will search for
> Players only. Errors will be echoed, and None returned if no Player
> is found.
> searchdata - search criterion, the Player's key or dbref to search for
> return_puppet  - will try to return the object the player controls
>   instead of the Player object itself. If no
>   puppeted object exists (since Player is OOC), None will
>   be returned.
> nofound_string - optional custom string for not-found error message.
> multimatch_string - optional custom string for multimatch error header.
> Extra keywords are ignored, but are allowed in call in order to make
>   API more consistent with objects.models.TypedObject.search.

### DefaultGuest.swap_typeclass

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, no_default=True)
```
--------
|[evennia/players/players.py#L448](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L448)|
--------

> This performs an in-situ swap of the typeclass. This means
> that in-game, this object will suddenly be something else.
> Player will not be affected. To 'move' a player to a different
> object entirely (while retaining this object's type), use
> self.player.swap_object().
> 
> Note that this might be an error prone operation if the
> old/new typeclass was heavily customized - your code
> might expect one and not the other, so be careful to
> bug test your code if using this feature! Often its easiest
> to create a new object and just swap the player over to
> that one instead.
> 
> #### Arguments:
> new_typeclass (path/classobj) - type to switch to
> clean_attributes (bool/list) - will delete all attributes
>   stored on this object (but not any
>   of the database fields such as name or
>   location). You can't get attributes back,
>   but this is often the safest bet to make
>   sure nothing in the new typeclass clashes
>   with the old one. If you supply a list,
>   only those named attributes will be cleared.
> no_default - if this is active, the swapper will not allow for
>   swapping to a default typeclass in case the given
>   one fails for some reason. Instead the old one
>   will be preserved.
> #### Returns:
>   boolean True/False depending on if the swap worked or not.

### DefaultGuest.unpuppet_all

```python
unpuppet_all(self)
```
--------
|[evennia/players/players.py#L262](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L262)|
--------

> Disconnect all puppets. This is called by server
> before a reset/shutdown.

### DefaultGuest.unpuppet_object

```python
unpuppet_object(self, sessid=None)
```
--------
|[evennia/players/players.py#L231](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L231)|
--------

> Disengage control over an object
> 
> #### Args:
>  - **sessid** (int):  the session id to disengage
> 
> Raises:
> RuntimeError with message about error.



-------------------

## DefaultPlayer

--------
|[evennia/players/players.py#L40](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L40)|
--------

> This is the base Typeclass for all Players. Players represent
> the person playing the game and tracks account info, password
> etc. They are OOC entities without presence in-game. A Player
> can connect to a Character Object in order to "enter" the
> game.
> 
> Player Typeclass API:
> 
> * Available properties (only available on initiated typeclass objects)
> 
> key (string) - name of player
> name (string)- wrapper for user.username
> aliases (list of strings) - aliases to the object. Will be saved to
>   database as AliasDB entries but returned as strings.
> dbref (int, read-only) - unique #id-number. Also "id" can be used.
> date_created (string) - time stamp of object creation
> permissions (list of strings) - list of permission strings
> 
> user (User, read-only) - django User authorization object
> obj (Object) - game object controlled by player. 'character' can also
>   be used.
> sessions (list of Sessions) - sessions connected to this player
> is_superuser (bool, read-only) - if the connected user is a superuser
> 
> * Handlers
> 
> locks - lock-handler: use locks.add() to add new lock strings
> db - attribute-handler: store/retrieve database attributes on this
>   self.db.myattr=val, val=self.db.myattr
> ndb - non-persistent attribute handler: same as db but does not
>   create a database entry when storing data
> scripts - script-handler. Add new scripts to object with scripts.add()
> cmdset - cmdset-handler. Use cmdset.add() to add new cmdsets to object
> nicks - nick-handler. New nicks with nicks.add().
> 
> * Helper methods
> 
> msg(outgoing_string, from_obj=None, **kwargs)
> #swap_character(new_character, delete_old_character=False)
> execute_cmd(raw_string)
> search(ostring, global_search=False, attribute_name=None,
>   use_nicks=False, location=None,
>   ignore_errors=False, player=False)
> is_typeclass(typeclass, exact=False)
> swap_typeclass(new_typeclass, clean_attributes=False, no_default=True)
> access(accessing_obj, access_type='read', default=False)
> check_permstring(permstring)
> 
> * Hook methods
> 
> basetype_setup()
> at_player_creation()
> 
> - note that the following hooks are also found on Objects and are
>   usually handled on the character level:
> 
> at_init()
> at_access()
> at_cmdset_get(**kwargs)
> at_first_login()
> at_post_login(sessid=None)
> at_disconnect()
> at_message_receive()
> at_message_send()
> at_server_reload()
> at_server_shutdown()
> 
> 

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.




#### Handler: `DefaultPlayer.cmdset`
#### Handler: `DefaultPlayer.nicks`
#### Handler: `DefaultPlayer.scripts`

### DefaultPlayer.access

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```
--------
|[evennia/players/players.py#L484](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L484)|
--------

> Determines if another object has permission to access this object
> in whatever way.
> 
>   accessing_obj (Object)- object trying to access this one
>   access_type (string) - type of access sought
>   default (bool) - what to return if no lock of access_type was found
>   **kwargs - passed to the at_access hook along with the result.

### DefaultPlayer.at_access

```python
at_access(self, result, accessing_obj, access_type=None, **kwargs)
```
--------
|[evennia/players/players.py#L578](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L578)|
--------

> This is called with the result of an access call, along with
> any kwargs used for that call. The return of this method does
> not affect the result of the lock check. It can be used e.g. to
> customize error messages in a central location or other effects
> based on the access result.

### DefaultPlayer.at_cmdset_get

```python
at_cmdset_get(self, **kwargs)
```
--------
|[evennia/players/players.py#L588](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L588)|
--------

> Called just before cmdsets on this player are requested by the
> command handler. If changes need to be done on the fly to the
> cmdset before passing them on to the cmdhandler, this is the
> place to do it.  This is called also if the player currently
> have no cmdsets.  kwargs are usually not used unless the
> cmdset is generated dynamically.

### DefaultPlayer.at_disconnect

```python
at_disconnect(self, reason=None)
```
--------
|[evennia/players/players.py#L647](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L647)|
--------

> Called just before user is disconnected.

### DefaultPlayer.at_first_login

```python
at_first_login(self)
```
--------
|[evennia/players/players.py#L599](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L599)|
--------

> Called the very first time this player logs into the game.

### DefaultPlayer.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/players/players.py#L556](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L556)|
--------

> This is a generic hook called by Evennia when this object is
> saved to the database the very first time.  You generally
> don't override this method but the hooks called by it.

### DefaultPlayer.at_init

```python
at_init(self)
```
--------
|[evennia/players/players.py#L537](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L537)|
--------

> This is always called whenever this object is initiated --
> that is, whenever it its typeclass is cached from memory. This
> happens on-demand first time the object is used or activated
> in some way after being created but also after each server
> restart or reload. In the case of player objects, this usually
> happens the moment the player logs in or reconnects after a
> reload.

### DefaultPlayer.at_message_receive

```python
at_message_receive(self, message, from_obj=None)
```
--------
|[evennia/players/players.py#L664](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L664)|
--------

> Called when any text is emitted to this
> object. If it returns False, no text
> will be sent automatically.

### DefaultPlayer.at_message_send

```python
at_message_send(self, message, to_object=None)
```
--------
|[evennia/players/players.py#L672](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L672)|
--------

> Called whenever this object tries to send text
> to another object. Only called if the object supplied
> itself as a sender in the msg() call.

### DefaultPlayer.at_player_creation

```python
at_player_creation(self)
```
--------
|[evennia/players/players.py#L525](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L525)|
--------

> This is called once, the very first time
> the player is created (i.e. first time they
> register with the game). It's a good place
> to store attributes all players should have,
> like configuration values etc.

### DefaultPlayer.at_post_disconnect

```python
at_post_disconnect(self)
```
--------
|[evennia/players/players.py#L654](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L654)|
--------

> This is called after disconnection is complete. No messages
> can be relayed to the player from here. After this call, the
> player should not be accessed any more, making this a good
> spot for deleting it (in the case of a guest player account,
> for example).

### DefaultPlayer.at_post_login

```python
at_post_login(self, sessid=None)
```
--------
|[evennia/players/players.py#L628](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L628)|
--------

> Called at the end of the login process, just before letting
> the player loose. This is called before an eventual Character's
> at_post_login hook.

### DefaultPlayer.at_pre_login

```python
at_pre_login(self)
```
--------
|[evennia/players/players.py#L605](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L605)|
--------

> Called every time the user logs in, just before the actual
> login-state is set.

### DefaultPlayer.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/players/players.py#L680](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L680)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### DefaultPlayer.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/players.py#L688](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L688)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### DefaultPlayer.basetype_setup

```python
basetype_setup(self)
```
--------
|[evennia/players/players.py#L511](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L511)|
--------

> This sets up the basic properties for a player.
> Overload this with at_player_creation rather than
> changing this method.

### DefaultPlayer.check_permstring

```python
check_permstring(self, permstring=None)
```
--------
|[evennia/players/players.py#L498](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L498)|
--------

> This explicitly checks the given string against this object's
> 'permissions' property without involving any locks.
> 
> permstring (string) - permission string that need to match a permission
>   on the object. (example: 'Builders')
> Note that this method does -not- call the at_access hook.

### DefaultPlayer.delete

```python
delete(self, *args, **kwargs)
```
--------
|[evennia/players/players.py#L312](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L312)|
--------

> Deletes the player permanently.

### DefaultPlayer.disconnect_session_from_player

```python
disconnect_session_from_player(self, sessid=None)
```
--------
|[evennia/players/players.py#L148](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L148)|
--------

> Access method for disconnecting a given session from the player
> (connection happens automatically in the sessionhandler)

### DefaultPlayer.execute_cmd

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```
--------
|[evennia/players/players.py#L370](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L370)|
--------

> Do something as this player. This method is never called normally,
> but only when the player object itself is supposed to execute the
> command. It takes player nicks into account, but not nicks of
> eventual puppets.
> 
> raw_string - raw command input coming from the command line.
> sessid - the optional session id to be responsible for the command-send
> **kwargs - other keyword arguments will be added to the found command
>   object instace as variables before it executes. This is
>   unused by default Evennia but may be used to set flags and
>   change operating paramaters for commands at run-time.

### DefaultPlayer.get_all_puppets

```python
get_all_puppets(self, return_dbobj=False)
```
--------
|[evennia/players/players.py#L286](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L286)|
--------

> Get all currently puppeted objects as a list

### DefaultPlayer.get_all_sessions

```python
get_all_sessions(self)
```
--------
|[evennia/players/players.py#L140](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L140)|
--------

> Return all sessions connected to this player

### DefaultPlayer.get_puppet

```python
get_puppet(self, sessid, return_dbobj=False)
```
--------
|[evennia/players/players.py#L270](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L270)|
--------

> Get an object puppeted by this session through this player. This is
> the main method for retrieving the puppeted object from the
> player's end.
> 
> sessid - return character connected to this sessid,

### DefaultPlayer.get_session

```python
get_session(self, sessid=None)
```
--------
|[evennia/players/players.py#L130](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L130)|
--------

> Return session with given sessid connected to this player.
> note that the sessionhandler also accepts sessid as an iterable.

### DefaultPlayer.is_typeclass

```python
is_typeclass(self, typeclass, exact=False)
```
--------
|[evennia/players/players.py#L431](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L431)|
--------

> Returns true if this object has this type
>   OR has a typeclass which is an subclass of
>   the given typeclass.
> 
> typeclass - can be a class object or the
>   python path to such an object to match against.
> 
> exact - returns true only if the object's
>   type is exactly this typeclass, ignoring
>   parents.
> 
> #### Returns: Boolean

### DefaultPlayer.msg

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```
--------
|[evennia/players/players.py#L329](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L329)|
--------

> Evennia -> User
> This is the main route for sending data back to the user from the
> server.
> 
> #### Args:
>  - **text** (str, optional):  text data to send
>  - **from_obj** (Object or Player, optional):  object sending. If given,
>   its at_msg_send() hook will be called.
>  - **sessid** (int or list, optional):  session id or ids to receive this
>   send. If given, overrules MULTISESSION_MODE.
> #### Notes:
> All other keywords are passed on to the protocol.

### DefaultPlayer.puppet_object

```python
puppet_object(self, sessid, obj=None)
```
--------
|[evennia/players/players.py#L163](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L163)|
--------

> Use the given session to control (puppet) the given object (usually
> a Character type).
> 
> #### Args:
>  - **sessid** (int):  session id of session to connect
>  - **obj** (Object):  the object to start puppeting
> 
> Raises:
> RuntimeError with message if puppeting is not possible
> 
> returns True if successful, False otherwise

### DefaultPlayer.search

```python
search(self, searchdata, return_puppet=False, nofound_string=None, multimatch_string=None, **kwargs)
```
--------
|[evennia/players/players.py#L399](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L399)|
--------

> This is similar to the ObjectDB search method but will search for
> Players only. Errors will be echoed, and None returned if no Player
> is found.
> searchdata - search criterion, the Player's key or dbref to search for
> return_puppet  - will try to return the object the player controls
>   instead of the Player object itself. If no
>   puppeted object exists (since Player is OOC), None will
>   be returned.
> nofound_string - optional custom string for not-found error message.
> multimatch_string - optional custom string for multimatch error header.
> Extra keywords are ignored, but are allowed in call in order to make
>   API more consistent with objects.models.TypedObject.search.

### DefaultPlayer.swap_typeclass

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, no_default=True)
```
--------
|[evennia/players/players.py#L448](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L448)|
--------

> This performs an in-situ swap of the typeclass. This means
> that in-game, this object will suddenly be something else.
> Player will not be affected. To 'move' a player to a different
> object entirely (while retaining this object's type), use
> self.player.swap_object().
> 
> Note that this might be an error prone operation if the
> old/new typeclass was heavily customized - your code
> might expect one and not the other, so be careful to
> bug test your code if using this feature! Often its easiest
> to create a new object and just swap the player over to
> that one instead.
> 
> #### Arguments:
> new_typeclass (path/classobj) - type to switch to
> clean_attributes (bool/list) - will delete all attributes
>   stored on this object (but not any
>   of the database fields such as name or
>   location). You can't get attributes back,
>   but this is often the safest bet to make
>   sure nothing in the new typeclass clashes
>   with the old one. If you supply a list,
>   only those named attributes will be cleared.
> no_default - if this is active, the swapper will not allow for
>   swapping to a default typeclass in case the given
>   one fails for some reason. Instead the old one
>   will be preserved.
> #### Returns:
>   boolean True/False depending on if the swap worked or not.

### DefaultPlayer.unpuppet_all

```python
unpuppet_all(self)
```
--------
|[evennia/players/players.py#L262](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L262)|
--------

> Disconnect all puppets. This is called by server
> before a reset/shutdown.

### DefaultPlayer.unpuppet_object

```python
unpuppet_object(self, sessid=None)
```
--------
|[evennia/players/players.py#L231](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L231)|
--------

> Disengage control over an object
> 
> #### Args:
>  - **sessid** (int):  the session id to disengage
> 
> Raises:
> RuntimeError with message about error.





