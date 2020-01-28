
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
- **DUMMYSESSION**
- **PCONN**
- **PDISCONN**
- **PSYNC**
- **SLOGIN**
- **SDISCONN**
- **SDISCONNALL**
- **SSHUTD**
- **SSYNC**
- **SCONN**
- **PCONNSYNC**
- **PDISCONNALL**
- **SRELOAD**
- **SSTART**
- **PSHUTD**
- **PSTATUS**
- **SRESET**
- **modname**
- **SESSION_HANDLER**
- **SESSIONS**

-------------------

**Module functions**

- [delayed_import](evennia.server.sessionhandler#delayed_import)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict
  - _**[SessionHandler](evennia.server.sessionhandler#sessionhandler)**_
    - _**[ServerSessionHandler](evennia.server.sessionhandler#serversessionhandler)**_
- object
  - _**[DummySession](evennia.server.sessionhandler#dummysession)**_

-------------------

### delayed_import
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L87)]

```python
delayed_import()
```


 *Helper method for delayed import of all needed entities.*



-------------------

## DummySession
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L44)]












-------------------

## ServerSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L272)]


 *This object holds the stack of sessions active in the game at*
 *any time.*

 *A session register with the handler in two steps, first by*
 *registering itself with the connect() method. This indicates an*
 *non-authenticated session. Whenever the session is authenticated*
 *the session together with the related account is sent to the login()*
 *method.*



### ServerSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L287)]

```python
__init__(self, *args, **kwargs)
```


 *Init the handler.*







-------------------

## SessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L115)]


 *This handler holds a stack of sessions.*











