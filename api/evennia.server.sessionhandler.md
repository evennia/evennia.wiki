
**Source:** [evennia/server/sessionhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L0) | **[^up](evennia.server)**

-------------------

> This module defines handlers for storing sessions when handles
> sessions of users connecting to the server.
> 
> There are two similar but separate stores of sessions:
>   ServerSessionHandler - this stores generic game sessions
>   for the game. These sessions has no knowledge about
>   how they are connected to the world.
>   PortalSessionHandler - this stores sessions created by
>   twisted protocols. These are dumb connectors that
>   handle network communication but holds no game info.

-------------------

**Module functions**

- [delayed_import](evennia.server.sessionhandler#delayed_import)

-------------------

 **Module classes**

- object (_builtin_)
  - _**[SessionHandler](evennia.server.sessionhandler#sessionhandler)**_
    - _**[ServerSessionHandler](evennia.server.sessionhandler#serversessionhandler)**_

_(classes found in this module are **bold**)_

-------------------

### delayed_import

```python
delayed_import()
```
**Source:** [evennia/server/sessionhandler.py#L59](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L59)

> Helper method for delayed import of all needed entities



-------------------

## ServerSessionHandler

**Source:** [evennia/server/sessionhandler.py#L117](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L117)

> This object holds the stack of sessions active in the game at
> any time.
> 
> A session register with the handler in two steps, first by
> registering itself with the connect() method. This indicates an
> non-authenticated session. Whenever the session is authenticated
> the session together with the related player is sent to the login()
> method.

### `__init__`

```python
__init__(self)
```
**Source:** [evennia/server/sessionhandler.py#L132](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L132)

> Init the handler.





### ServerSessionHandler.all_connected_players

```python
all_connected_players(self)
```
**Source:** [evennia/server/sessionhandler.py#L394](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L394)

> Returns all conected players (not sessions, since a player may
> have more than one session depending on sessions)

### ServerSessionHandler.all_sessions_portal_sync

```python
all_sessions_portal_sync(self)
```
**Source:** [evennia/server/sessionhandler.py#L327](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L327)

> This is called by the server when it reboots. It syncs all session data
> to the portal. Returns a deferred!

### ServerSessionHandler.announce_all

```python
announce_all(self, message=None)
```
**Source:** [evennia/server/sessionhandler.py#L437](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L437)

> Send message to all connected sessions

### ServerSessionHandler.data_in

```python
data_in(self, sessid, text="", **kwargs)
```
**Source:** [evennia/server/sessionhandler.py#L494](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L494)

> Data Portal -> Server.
> We also intercept OOB communication here.

### ServerSessionHandler.data_out

```python
data_out(self, session, text="", **kwargs)
```
**Source:** [evennia/server/sessionhandler.py#L444](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L444)

> Sending data Server -> Portal
> 
> #### Args:
>  - **session** (Session):  Session object
>  - **text** (str, optional):  text data to return
>  - **_nomulti** (bool, optional):  if given, only this
>   session will receive the rest of the data,
>   regardless of MULTISESSION_MODE. This is an
>   internal variable that will not be passed on.
>   This is ignored for MULTISESSION_MODE = 1,
>   since all messages are mirrored everywhere for
>   that.
>  - **_forced_nomulti** (bool, optional):  Like _nomulti,
>   but works even when MULTISESSION_MODE = 1.
>   Useful for connection handling messages.

### ServerSessionHandler.disconnect

```python
disconnect(self, session, reason="")
```
**Source:** [evennia/server/sessionhandler.py#L304](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L304)

> Called from server side to remove session and inform portal
> of this fact.

### ServerSessionHandler.disconnect_all_sessions

```python
disconnect_all_sessions(self, reason="You have been disconnected.")
```
**Source:** [evennia/server/sessionhandler.py#L337](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L337)

> Cleanly disconnect all of the connected sessions.

### ServerSessionHandler.disconnect_duplicate_sessions

```python
disconnect_duplicate_sessions(self, curr_session, reason="Logged in from elsewhere. Disconnecting.")
```
**Source:** [evennia/server/sessionhandler.py#L349](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L349)

> Disconnects any existing sessions with the same user.

### ServerSessionHandler.get_all_sync_data

```python
get_all_sync_data(self)
```
**Source:** [evennia/server/sessionhandler.py#L105](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L105)

> Create a dictionary of sessdata dicts representing all
> sessions in store.

### ServerSessionHandler.get_session

```python
get_session(self, sessid=None)
```
**Source:** [evennia/server/sessionhandler.py#L99](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L99)

> Get session by sessid

### ServerSessionHandler.get_sessions

```python
get_sessions(self, include_unloggedin=False)
```
**Source:** [evennia/server/sessionhandler.py#L90](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L90)

> Returns the connected session objects.

### ServerSessionHandler.login

```python
login(self, session, player, testmode=False)
```
**Source:** [evennia/server/sessionhandler.py#L258](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L258)

> Log in the previously unloggedin session and the player we by
> now should know is connected to it. After this point we
> assume the session to be logged in one way or another.
> 
> testmode - this is used by unittesting for faking login without
> any AMP being actually active

### ServerSessionHandler.player_count

```python
player_count(self, count=True)
```
**Source:** [evennia/server/sessionhandler.py#L374](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L374)

> Get the number of connected players (not sessions since a
> player may have more than one session depending on settings).
> Only logged-in players are counted here.
> 
> #### Args:
>  - **count** (bool):  If true, return a count of players, otherwise
>   return a list.
> 
> #### Returns:
>  - **number** (int):  If count=True
>  - **players** (list):  I count=False

### ServerSessionHandler.portal_connect

```python
portal_connect(self, portalsession=None)
```
**Source:** [evennia/server/sessionhandler.py#L140](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L140)

> Called by Portal when a new session has connected.
> Creates a new, unlogged-in game session.
> 
> portalsession is a dictionary of all property:value keys
>   defining the session and which is marked to
>   be synced.

### ServerSessionHandler.portal_disconnect

```python
portal_disconnect(self, sessid=None)
```
**Source:** [evennia/server/sessionhandler.py#L180](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L180)

> Called by Portal when portal reports a closing of a session
> from the portal side.

### ServerSessionHandler.portal_session_sync

```python
portal_session_sync(self, portalsessiondata=None)
```
**Source:** [evennia/server/sessionhandler.py#L165](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L165)

> Called by Portal when it wants to update a single session (e.g.
> because of all negotiation protocols have finally replied)

### ServerSessionHandler.portal_sessions_sync

```python
portal_sessions_sync(self, portalsessions=None)
```
**Source:** [evennia/server/sessionhandler.py#L197](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L197)

> Syncing all session ids of the portal with the ones of the
> server. This is instantiated by the portal when reconnecting.
> 
> portalsessions is a dictionary {sessid: {property:value},...} defining
>   each session and the properties in it which should
>   be synced.

### ServerSessionHandler.portal_shutdown

```python
portal_shutdown(self)
```
**Source:** [evennia/server/sessionhandler.py#L250](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L250)

> Called by server when shutting down the portal.

### ServerSessionHandler.session_from_player

```python
session_from_player(self, player, sessid=None)
```
**Source:** [evennia/server/sessionhandler.py#L409](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L409)

> Given a player and a session id, return the actual session object

### ServerSessionHandler.session_from_sessid

```python
session_from_sessid(self, sessid=None)
```
**Source:** [evennia/server/sessionhandler.py#L401](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L401)

> Return session based on sessid, or None if not found

### ServerSessionHandler.sessions_from_puppet

```python
sessions_from_puppet(self, puppet=None)
```
**Source:** [evennia/server/sessionhandler.py#L427](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L427)

> Given a puppeted object, return all controlling sessions.

### ServerSessionHandler.sessions_from_player

```python
sessions_from_player(self, player=None)
```
**Source:** [evennia/server/sessionhandler.py#L420](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L420)

> Given a player, return all matching sessions.

### ServerSessionHandler.sessions_from_puppet

```python
sessions_from_puppet(self, puppet=None)
```
**Source:** [evennia/server/sessionhandler.py#L427](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L427)

> Given a puppeted object, return all controlling sessions.

### ServerSessionHandler.start_bot_session

```python
start_bot_session(self, protocol_path, configdict=None)
```
**Source:** [evennia/server/sessionhandler.py#L233](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L233)

> This method allows the server-side to force the Portal to create
> a new bot session using the protocol specified by protocol_path,
> which should be the full python path to the class, including the
> class name, like "evennia.server.portal.irc.IRCClient".
> The new session will use the supplied player-bot uid to
> initiate an already logged-in connection. The Portal will
> treat this as a normal connection and henceforth so will the
> Server.

### ServerSessionHandler.validate_sessions

```python
validate_sessions(self)
```
**Source:** [evennia/server/sessionhandler.py#L362](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L362)

> Check all currently connected sessions (logged in and not)
> and see if any are dead or idle



-------------------

## SessionHandler

**Source:** [evennia/server/sessionhandler.py#L80](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L80)

> This handler holds a stack of sessions.

### `__init__`

```python
__init__(self)
```
**Source:** [evennia/server/sessionhandler.py#L84](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L84)

> Init the handler.





### SessionHandler.get_all_sync_data

```python
get_all_sync_data(self)
```
**Source:** [evennia/server/sessionhandler.py#L105](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L105)

> Create a dictionary of sessdata dicts representing all
> sessions in store.

### SessionHandler.get_session

```python
get_session(self, sessid=None)
```
**Source:** [evennia/server/sessionhandler.py#L99](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L99)

> Get session by sessid

### SessionHandler.get_sessions

```python
get_sessions(self, include_unloggedin=False)
```
**Source:** [evennia/server/sessionhandler.py#L90](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L90)

> Returns the connected session objects.





