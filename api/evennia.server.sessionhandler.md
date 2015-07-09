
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
- **PSYNC**
- **SDISCONNALL**
- **PCONNSYNC**
- **SSYNC**
- **PDISCONN**
- **SESSIONS**
- **SCONN**
- **SDISCONN**
- **SLOGIN**
- **PCONN**
- **SESSION_HANDLER**

-------------------

**Module functions**

- [delayed_import](evennia.server.sessionhandler#delayed_import)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[SessionHandler](evennia.server.sessionhandler#sessionhandler)**_
    - _**[ServerSessionHandler](evennia.server.sessionhandler#serversessionhandler)**_

-------------------

### delayed_import
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L56)]

```python
delayed_import()
```


 > Helper method for delayed import of all needed entities.



-------------------

## ServerSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L138)]


 > This object holds the stack of sessions active in the game at
 > any time.

 > A session register with the handler in two steps, first by
 > registering itself with the connect() method. This indicates an
 > non-authenticated session. Whenever the session is authenticated
 > the session together with the related player is sent to the login()
 > method.



### ServerSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L153)]

```python
__init__(self)
```


 > Init the handler.





### ServerSessionHandler.all_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L450)]

```python
all_connected_players(self)
```


 > Get a unique list of connected and logged-in Players.

#### Returns:
 - **players** (list):  All conected Players (which may be fewer than the
  amount of Sessions due to multi-playing).

### ServerSessionHandler.all_sessions_portal_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L380)]

```python
all_sessions_portal_sync(self)
```


 > This is called by the server when it reboots. It syncs all session data
 > to the portal. Returns a deferred!

### ServerSessionHandler.announce_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L528)]

```python
announce_all(self, message)
```


 > Send message to all connected sessions

#### Args:
 - **message** (str):  Message to send.

### ServerSessionHandler.data_in
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L589)]

```python
data_in(self, sessid, text="", **kwargs)
```


 > Data Portal -> Server.
 > We also intercept OOB communication here.

#### Args:
 - **sessid** (int):  Session id.

#### Kwargs:
 - **text** (str):  Text from protocol.
 - **kwargs** (any):  Other data from protocol.

### ServerSessionHandler.data_out
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L539)]

```python
data_out(self, session, text="", **kwargs)
```


 > Sending data Server -> Portal

#### Args:
 - **session** (Session):  Session object
 - **text** (str, optional):  text data to return
 - **_nomulti** (bool, optional):  if given, only this
  session will receive the rest of the data,
  regardless of MULTISESSION_MODE. This is an
  internal variable that will not be passed on.
  This is ignored for MULTISESSION_MODE = 1,
  since all messages are mirrored everywhere for
  that.
 - **_forced_nomulti** (bool, optional):  Like _nomulti,
  but works even when MULTISESSION_MODE = 1.
  Useful for connection handling messages.

### ServerSessionHandler.disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L351)]

```python
disconnect(self, session, reason="")
```


 > Called from server side to remove session and inform portal
 > of this fact.

#### Args:
 - **session** (Session):  The Session to disconnect.
 - **reason** (str, optional):  A motivation for the disconnect.

### ServerSessionHandler.disconnect_all_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L391)]

```python
disconnect_all_sessions(self, reason="You have been disconnected.")
```


 > Cleanly disconnect all of the connected sessions.

#### Args:
 - **reason** (str, optional):  The reason for the disconnection.

### ServerSessionHandler.disconnect_duplicate_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L407)]

```python
disconnect_duplicate_sessions(self, curr_session, \
    reason="Logged in from elsewhere. Disconnecting.")
```


 > Disconnects any existing sessions with the same user.

#### args:
 - **curr_session** (Session):  Disconnect all Sessions matching this one.
 - **reason** (str, optional):  A motivation for disconnecting.

### ServerSessionHandler.get_all_sync_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L122)]

```python
get_all_sync_data(self)
```


 > Create a dictionary of sessdata dicts representing all
 > sessions in store.

#### Returns:
 - **syncdata** (dict):  A dict of sync data.

### ServerSessionHandler.get_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L109)]

```python
get_session(self, sessid)
```


 > Get session by sessid.

#### Args:
 - **sessid** (int):  Session id.

#### Returns:
 - **session** (Session):  A `Session` object, if found.

### ServerSessionHandler.get_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L92)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L300)]

```python
login(self, session, player, testmode=False)
```


 > Log in the previously unloggedin session and the player we by
 > now should know is connected to it. After this point we assume
 > the session to be logged in one way or another.

#### Args:
 - **session** (Session):  The Session to authenticate.
 - **player** (Player):  The Player identified as associated with this Session.
 - **testmode** (bool, optional):  This is used by unittesting for
  faking login without any AMP being actually active.

### ServerSessionHandler.player_count
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L438)]

```python
player_count(self)
```


 > Get the number of connected players (not sessions since a
 > player may have more than one session depending on settings).
 > Only logged-in players are counted here.

#### Returns:
 - **nplayer** (int):  Number of connected players

### ServerSessionHandler.portal_connect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L162)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L210)]

```python
portal_disconnect(self, sessid)
```


 > Called by Portal when portal reports a closing of a session
 > from the portal side.

#### Args:
 - **sessid** (int):  Session id.

### ServerSessionHandler.portal_session_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L189)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L224)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L291)]

```python
portal_shutdown(self)
```


 > Called by server when shutting down the portal.

### ServerSessionHandler.session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L476)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L461)]

```python
session_from_sessid(self, sessid)
```


 > Get session based on sessid, or None if not found

#### Args:
 - **sessid** (int or list):  Session id(s)

 > Return:
 - **sessions** (Session or list):  Session(s) found.

### ServerSessionHandler.sessions_from_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L510)]

```python
sessions_from_puppet(self, puppet)
```


 > Given a puppeted object, return all controlling sessions.

#### Args:
 - **puppet** (Object):  Object puppeted

 > Returns.
 - **sessions** (Session or list):  Can be more than one of Object is controlled by
  more than one Session (MULTISESSION_MODE > 1).

### ServerSessionHandler.sessions_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L496)]

```python
sessions_from_player(self, player)
```


 > Given a player, return all matching sessions.

#### Args:
 - **player** (Player):  Player to get sessions from.

#### Returns:
 - **sessions** (list):  All Sessions associated with this player.

### ServerSessionHandler.sessions_from_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L510)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L262)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L425)]

```python
validate_sessions(self)
```


 > Check all currently connected sessions (logged in and not) and
 > see if any are dead or idle.



-------------------

## SessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L80)]


 > This handler holds a stack of sessions.



### SessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L85)]

```python
__init__(self)
```


 > Init the handler.





### SessionHandler.get_all_sync_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L122)]

```python
get_all_sync_data(self)
```


 > Create a dictionary of sessdata dicts representing all
 > sessions in store.

#### Returns:
 - **syncdata** (dict):  A dict of sync data.

### SessionHandler.get_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L109)]

```python
get_session(self, sessid)
```


 > Get session by sessid.

#### Args:
 - **sessid** (int):  Session id.

#### Returns:
 - **session** (Session):  A `Session` object, if found.

### SessionHandler.get_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L92)]

```python
get_sessions(self, include_unloggedin=False)
```


 > Returns the connected session objects.

#### Args:
 - **include_unloggedin** (bool, optional):  Also list Sessions
  that have not yet authenticated.

#### Returns:
 - **sessions** (list):  A list of `Session` objects.





