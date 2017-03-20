
**Source:** [evennia/server/sessionhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L0) | **[^up](evennia.server)**

-------------------

This module defines handlers for storing sessions when handles
sessions of users connecting to the server.

There are two similar but separate stores of sessions:

  - ServerSessionHandler - this stores generic game sessions
         for the game. These sessions has no knowledge about
         how they are connected to the world.
  - PortalSessionHandler - this stores sessions created by
         twisted protocols. These are dumb connectors that
         handle network communication but holds no game info.

-------------------

**Module global variables**

- **CMD_LOGINSTART**
- **SSHUTD**
- **PCONN**
- **PSYNC**
- **PDISCONNALL**
- **SDISCONNALL**
- **PCONNSYNC**
- **SSYNC**
- **PDISCONN**
- **SESSIONS**
- **SCONN**
- **SLOGIN**
- **SDISCONN**
- **modname**
- **DUMMYSESSION**
- **SESSION_HANDLER**

-------------------

**Module functions**

- [delayed_import](evennia.server.sessionhandler#delayed_import)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - _**[SessionHandler](evennia.server.sessionhandler#sessionhandler)**_
    - _**[ServerSessionHandler](evennia.server.sessionhandler#serversessionhandler)**_
- object (_builtin_)
  - newobject
    - _**[DummySession](evennia.server.sessionhandler#dummysession)**_

-------------------

### delayed_import
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L75)]

```python
delayed_import()
```


 > Helper method for delayed import of all needed entities.



-------------------

## DummySession
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L42)]












-------------------

## ServerSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L244)]


 > This object holds the stack of sessions active in the game at
 > any time.

 > A session register with the handler in two steps, first by
 > registering itself with the connect() method. This indicates an
 > non-authenticated session. Whenever the session is authenticated
 > the session together with the related player is sent to the login()
 > method.



### ServerSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L259)]

```python
__init__(self, *args, **kwargs)
```


 > Init the handler.





### ServerSessionHandler.all_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L590)]

```python
all_connected_players(self)
```


 > Get a unique list of connected and logged-in Players.

#### Returns:
 - **players** (list):  All conected Players (which may be fewer than the
  amount of Sessions due to multi-playing).

### ServerSessionHandler.all_sessions_portal_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L508)]

```python
all_sessions_portal_sync(self)
```


 > This is called by the server when it reboots. It syncs all session data
 > to the portal. Returns a deferred!

### ServerSessionHandler.announce_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L676)]

```python
announce_all(self, message)
```


 > Send message to all connected sessions

#### Args:
 - **message** (str):  Message to send.

### ServerSessionHandler.call_inputfuncs
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L727)]

```python
call_inputfuncs(self, session, **kwargs)
```


 > Split incoming data into its inputfunc counterparts.
 > This should be called by the serversession.data_in
 > as sessionhandler.call_inputfunc(self, **kwargs).

 > We also intercept OOB communication here.

#### Args:
 - **sessions** (Session):  Session.

#### Kwargs:
 - **kwargs** (any):  Incoming data from protocol on
  the form `{"commandname": ((args), {kwargs}),...}`

### ServerSessionHandler.clean_senddata
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L157)]

```python
clean_senddata(self, session, kwargs)
```


 > Clean up data for sending across the AMP wire. Also apply INLINEFUNCS.

#### Args:
 - **session** (Session):  The relevant session instance.
kwargs (dict) Each keyword represents a
  send-instruction, with the keyword itself being the name
  of the instruction (like "text"). Suitable values for each
  keyword are:
  - arg                ->  [[arg], {}]
  - [args]             ->  [[args], {}]
  - {kwargs}           ->  [[], {kwargs}]
  - [args, {kwargs}]   ->  [[arg], {kwargs}]
  - [[args], {kwargs}] ->  [[args], {kwargs}]

#### Returns:
 - **kwargs** (dict):  A cleaned dictionary of cmdname:[[args],{kwargs}] pairs,
  where the keys, args and kwargs have all been converted to
  send-safe entities (strings or numbers), and inlinefuncs have been
  applied.

### ServerSessionHandler.data_in
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L715)]

```python
data_in(self, session, **kwargs)
```


 > We let the data take a "detour" to session.data_in
 > so the user can override and see it all in one place.
 > That method is responsible to in turn always call
 > this class' `sessionhandler.call_inputfunc` with the
 > (possibly processed) data.

### ServerSessionHandler.data_out
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L687)]

```python
data_out(self, session, **kwargs)
```


 > Sending data Server -> Portal

#### Args:
 - **session** (Session):  Session to relay to.
 - **text** (str, optional):  text data to return

#### Notes:
The outdata will be scrubbed for sending across
the wire here.

### ServerSessionHandler.disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L474)]

```python
disconnect(self, session, reason="", sync_portal=True)
```


 > Called from server side to remove session and inform portal
 > of this fact.

#### Args:
 - **session** (Session):  The Session to disconnect.
 - **reason** (str, optional):  A motivation for the disconnect.
 - **sync_portal** (bool, optional):  Sync the disconnect to
  Portal side. This should be done unless this was
  called by self.portal_disconnect().

### ServerSessionHandler.disconnect_all_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L531)]

```python
disconnect_all_sessions(self, reason="You have been disconnected.")
```


 > Cleanly disconnect all of the connected sessions.

#### Args:
 - **reason** (str, optional):  The reason for the disconnection.

### ServerSessionHandler.disconnect_duplicate_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L547)]

```python
disconnect_duplicate_sessions(self, curr_session, \
    reason="Logged in from elsewhere. Disconnecting.")
```


 > Disconnects any existing sessions with the same user.

#### args:
 - **curr_session** (Session):  Disconnect all Sessions matching this one.
 - **reason** (str, optional):  A motivation for disconnecting.

### ServerSessionHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L114)]

```python
get(self, key, default=None)
```


 > Clean out None-sessions automatically.

### ServerSessionHandler.get_all_sync_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L146)]

```python
get_all_sync_data(self)
```


 > Create a dictionary of sessdata dicts representing all
 > sessions in store.

#### Returns:
 - **syncdata** (dict):  A dict of sync data.

### ServerSessionHandler.get_inputfuncs
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L706)]

```python
get_inputfuncs(self)
```


 > Get all registered inputfuncs (access function)

#### Returns:
 - **inputfuncs** (dict):  A dict of {key:inputfunc,...}

### ServerSessionHandler.get_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L129)]

```python
get_sessions(self, include_unloggedin=False)
```


 > Returns the connected session objects.

#### Args:
 - **include_unloggedin** (bool, optional):  Also list Sessions
  that have not yet authenticated.

#### Returns:
 - **sessions** (list):  A list of `Session` objects.

### ServerSessionHandler.login
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L423)]

```python
login(self, session, player, force=False, testmode=False)
```


 > Log in the previously unloggedin session and the player we by
 > now should know is connected to it. After this point we assume
 > the session to be logged in one way or another.

#### Args:
 - **session** (Session):  The Session to authenticate.
 - **player** (Player):  The Player identified as associated with this Session.
 - **force** (bool):  Login also if the session thinks it's already logged in
  (this can happen for auto-authenticating protocols)
 - **testmode** (bool, optional):  This is used by unittesting for
  faking login without any AMP being actually active.

### ServerSessionHandler.player_count
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L578)]

```python
player_count(self)
```


 > Get the number of connected players (not sessions since a
 > player may have more than one session depending on settings).
 > Only logged-in players are counted here.

#### Returns:
 - **nplayer** (int):  Number of connected players

### ServerSessionHandler.portal_connect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L268)]

```python
portal_connect(self, portalsessiondata)
```


 > Called by Portal when a new session has connected.
 > Creates a new, unlogged-in game session.

#### Args:
 - **portalsessiondata** (dict):  a dictionary of all property:value
  keys defining the session and which is marked to be
  synced.

### ServerSessionHandler.portal_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L361)]

```python
portal_disconnect(self, session)
```


 > Called from Portal when Portal session closed from the portal
 > side. There is no message to report in this case.

#### Args:
 - **session** (Session):  The Session to disconnect

### ServerSessionHandler.portal_disconnect_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L374)]

```python
portal_disconnect_all(self)
```


 > Called from Portal when Portal is closing down. All
 > Sessions should die. The Portal should not be informed.

### ServerSessionHandler.portal_session_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L306)]

```python
portal_session_sync(self, portalsessiondata)
```


 > Called by Portal when it wants to update a single session (e.g.
 > because of all negotiation protocols have finally replied)

#### Args:
 - **portalsessiondata** (dict):  a dictionary of all property:value
  keys defining the session and which is marked to be
  synced.

### ServerSessionHandler.portal_sessions_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L327)]

```python
portal_sessions_sync(self, portalsessionsdata)
```


 > Syncing all session ids of the portal with the ones of the
 > server. This is instantiated by the portal when reconnecting.

#### Args:
 - **portalsessionsdata** (dict):  A dictionary
  `{sessid: {property:value},...}` defining each session and
  the properties in it which should be synced.

### ServerSessionHandler.portal_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L415)]

```python
portal_shutdown(self)
```


 > Called by server when shutting down the portal.

### ServerSessionHandler.session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L617)]

```python
session_from_player(self, player, sessid)
```


 > Given a player and a session id, return the actual session
 > object.

#### Args:
 - **player** (Player):  The Player to get the Session from.
 - **sessid** (int or list):  Session id(s).

#### Returns:
 - **sessions** (Session or list):  Session(s) found.

### ServerSessionHandler.session_from_sessid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L601)]

```python
session_from_sessid(self, sessid)
```


 > Get session based on sessid, or None if not found

#### Args:
 - **sessid** (int or list):  Session id(s).

 > Return:
 - **sessions** (Session or list):  Session(s) found. This
  is a list if input was a list.

### ServerSessionHandler.session_portal_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L519)]

```python
session_portal_sync(self, session)
```


 > This is called by the server when it wants to sync a single session
 > with the Portal for whatever reason. Returns a deferred!

### ServerSessionHandler.sessions_from_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L648)]

```python
sessions_from_puppet(self, puppet)
```


 > Given a puppeted object, return all controlling sessions.

#### Args:
 - **puppet** (Object):  Object puppeted

 > Returns.
 - **sessions** (Session or list):  Can be more than one of Object is controlled by
  more than one Session (MULTISESSION_MODE > 1).

### ServerSessionHandler.sessions_from_csessid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L664)]

```python
sessions_from_csessid(self, csessid)
```


 > Given a cliend identification hash (for session types that offer them) return all sessions with
 > a matching hash.

 > Args
 - **csessid** (str):  The session hash

### ServerSessionHandler.sessions_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L634)]

```python
sessions_from_player(self, player)
```


 > Given a player, return all matching sessions.

#### Args:
 - **player** (Player):  Player to get sessions from.

#### Returns:
 - **sessions** (list):  All Sessions associated with this player.

### ServerSessionHandler.sessions_from_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L648)]

```python
sessions_from_puppet(self, puppet)
```


 > Given a puppeted object, return all controlling sessions.

#### Args:
 - **puppet** (Object):  Object puppeted

 > Returns.
 - **sessions** (Session or list):  Can be more than one of Object is controlled by
  more than one Session (MULTISESSION_MODE > 1).

### ServerSessionHandler.start_bot_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L389)]

```python
start_bot_session(self, protocol_path, configdict)
```


 > This method allows the server-side to force the Portal to
 > create a new bot session.

#### Args:
 - **protocol_path** (str):  The  full python path to the bot's
  class.
 - **configdict** (dict):  This dict will be used to configure
  the bot (this depends on the bot protocol).

#### Examples:
start_bot_session("evennia.server.portal.irc.IRCClient",
  {"uid":1,  "botname":"evbot", "channel":"#evennia",
  "network:"irc.freenode.net", "port": 6667})

#### Notes:
The new session will use the supplied player-bot uid to
initiate an already logged-in connection. The Portal will
treat this as a normal connection and henceforth so will
the Server.

### ServerSessionHandler.validate_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L565)]

```python
validate_sessions(self)
```


 > Check all currently connected sessions (logged in and not) and
 > see if any are dead or idle.



-------------------

## SessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L102)]


 > This handler holds a stack of sessions.







### SessionHandler.clean_senddata
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L157)]

```python
clean_senddata(self, session, kwargs)
```


 > Clean up data for sending across the AMP wire. Also apply INLINEFUNCS.

#### Args:
 - **session** (Session):  The relevant session instance.
kwargs (dict) Each keyword represents a
  send-instruction, with the keyword itself being the name
  of the instruction (like "text"). Suitable values for each
  keyword are:
  - arg                ->  [[arg], {}]
  - [args]             ->  [[args], {}]
  - {kwargs}           ->  [[], {kwargs}]
  - [args, {kwargs}]   ->  [[arg], {kwargs}]
  - [[args], {kwargs}] ->  [[args], {kwargs}]

#### Returns:
 - **kwargs** (dict):  A cleaned dictionary of cmdname:[[args],{kwargs}] pairs,
  where the keys, args and kwargs have all been converted to
  send-safe entities (strings or numbers), and inlinefuncs have been
  applied.

### SessionHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L114)]

```python
get(self, key, default=None)
```


 > Clean out None-sessions automatically.

### SessionHandler.get_all_sync_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L146)]

```python
get_all_sync_data(self)
```


 > Create a dictionary of sessdata dicts representing all
 > sessions in store.

#### Returns:
 - **syncdata** (dict):  A dict of sync data.

### SessionHandler.get_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L129)]

```python
get_sessions(self, include_unloggedin=False)
```


 > Returns the connected session objects.

#### Args:
 - **include_unloggedin** (bool, optional):  Also list Sessions
  that have not yet authenticated.

#### Returns:
 - **sessions** (list):  A list of `Session` objects.





