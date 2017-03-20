
**Source:** [evennia/server/inputfuncs.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L0) | **[^up](evennia.server)**

-------------------

Functions for processing input commands.

All global functions in this module whose name does not start with "_"
is considered an inputfunc. Each function must have the following
callsign:

    inputfunc(session, *args, **kwargs)

Where "options" is always one of the kwargs, containing eventual
protocol-options.
There is one special function, the "default" function, which is called
on a no-match. It has this callsign:

    default(session, cmdname, *args, **kwargs)

Evennia knows which modules to use for inputfuncs by
settings.INPUT_FUNC_MODULES.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [bot_data_in](evennia.server.inputfuncs#bot_data_in)
- [browser_sessid](evennia.server.inputfuncs#browser_sessid)
- [client_options](evennia.server.inputfuncs#client_options)
- [default](evennia.server.inputfuncs#default)
- [echo](evennia.server.inputfuncs#echo)
- [get_client_options](evennia.server.inputfuncs#get_client_options)
- [get_inputfuncs](evennia.server.inputfuncs#get_inputfuncs)
- [get_value](evennia.server.inputfuncs#get_value)
- [hello](evennia.server.inputfuncs#hello)
- [login](evennia.server.inputfuncs#login)
- [monitor](evennia.server.inputfuncs#monitor)
- [repeat](evennia.server.inputfuncs#repeat)
- [supports_set](evennia.server.inputfuncs#supports_set)
- [text](evennia.server.inputfuncs#text)
- [unmonitor](evennia.server.inputfuncs#unmonitor)
- [unrepeat](evennia.server.inputfuncs#unrepeat)
- [webclient_options](evennia.server.inputfuncs#webclient_options)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- SessionBase
  - SessionStore
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [PlayerDB](evennia.players.models#playerdb)

-------------------

### bot_data_in
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L84)]

```python
bot_data_in(session, *args, **kwargs)
```


 > Text input from the IRC and RSS bots.
 > This will trigger the execute_cmd method on the bots in-game counterpart.

#### Args:
 - **session** (Session):  The active Session to receive the input.
 - **text** (str):  First arg is text input. Other arguments are ignored.


### browser_sessid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L136)]

```python
browser_sessid(session, *args, **kwargs)
```


 > This is a utility function for the webclient (only) to communicate its
 > current browser session hash. This is important in order to link
 > the browser session to the evennia session. Only the very first
 > storage request will be accepted, the following ones will be ignored.

#### Args:
 - **browserid** (str):  Browser session hash


### client_options
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L165)]

```python
client_options(session, *args, **kwargs)
```


 > This allows the client an OOB way to inform us about its name and capabilities.
 > This will be integrated into the session settings

#### Kwargs:
 - **get** (bool):  If this is true, return the settings as a dict
  (ignore all other kwargs).
 - **client** (str):  A client identifier, like "mushclient".
 - **version** (str):  A client version
 - **ansi** (bool):  Supports ansi colors
 - **xterm256** (bool):  Supports xterm256 colors or not
 - **mxp** (bool):  Supports MXP or not
utf-8 (bool): Supports UTF-8 or not
 - **screenreader** (bool):  Screen-reader mode on/off
 - **mccp** (bool):  MCCP compression on/off
 - **screenheight** (int):  Screen height in lines
 - **screenwidth** (int):  Screen width in characters
 - **inputdebug** (bool):  Debug input functions
 - **nocolor** (bool):  Strip color
 - **raw** (bool):  Turn off parsing


### default
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L119)]

```python
default(session, cmdname, *args, **kwargs)
```


 > Default catch-function. This is like all other input functions except
 > it will get `cmdname` as the first argument.


### echo
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L112)]

```python
echo(session, *args, **kwargs)
```


 > Echo test function


### get_client_options
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L264)]

```python
get_client_options(session, *args, **kwargs)
```


 > Alias wrapper for getting options.


### get_inputfuncs
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L271)]

```python
get_inputfuncs(session, *args, **kwargs)
```


 > Get the keys of all available inputfuncs. Note that we don't get
 > it from this module alone since multiple modules could be added.
 > So we get it from the sessionhandler.


### get_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L305)]

```python
get_value(session, *args, **kwargs)
```


 > Return the value of a given attribute or db_property on the
 > session's current player or character.

#### Kwargs:
 - **name** (str):  Name of info value to return. Only names
  in the _gettable dictionary earlier in this module
  are accepted.


### client_options
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L165)]

```python
client_options(session, *args, **kwargs)
```


 > This allows the client an OOB way to inform us about its name and capabilities.
 > This will be integrated into the session settings

#### Kwargs:
 - **get** (bool):  If this is true, return the settings as a dict
  (ignore all other kwargs).
 - **client** (str):  A client identifier, like "mushclient".
 - **version** (str):  A client version
 - **ansi** (bool):  Supports ansi colors
 - **xterm256** (bool):  Supports xterm256 colors or not
 - **mxp** (bool):  Supports MXP or not
utf-8 (bool): Supports UTF-8 or not
 - **screenreader** (bool):  Screen-reader mode on/off
 - **mccp** (bool):  MCCP compression on/off
 - **screenheight** (int):  Screen height in lines
 - **screenwidth** (int):  Screen width in characters
 - **inputdebug** (bool):  Debug input functions
 - **nocolor** (bool):  Strip color
 - **raw** (bool):  Turn off parsing


### login
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L282)]

```python
login(session, *args, **kwargs)
```


 > Peform a login. This only works if session is currently not logged
 > in. This will also automatically throttle too quick attempts.

#### Kwargs:
 - **name** (str):  Player name
 - **password** (str):  Plain-text password


### monitor
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L393)]

```python
monitor(session, *args, **kwargs)
```


 > Adds monitoring to a given property or Attribute.

#### Kwargs:
 - **name** (str):  The name of the property or Attribute
  to report. No db_* prefix is needed. Only names
  in the _monitorable dict earlier in this module
  are accepted.
 - **stop** (bool):  Stop monitoring the above name.


### repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L338)]

```python
repeat(session, *args, **kwargs)
```


 > Call a named function repeatedly. Note that
 > this is meant as an example of limiting the number of
 > possible call functions.

#### Kwargs:
 - **callback** (str):  The function to call. Only functions
  from the _repeatable dictionary earlier in this
  module are available.
 - **interval** (int):  How often to call function (s).
  Defaults to once every 60 seconds with a minimum
  of 5 seconds.
 - **stop** (bool):  Stop a previously assigned ticker with
  the above settings.


### client_options
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L165)]

```python
client_options(session, *args, **kwargs)
```


 > This allows the client an OOB way to inform us about its name and capabilities.
 > This will be integrated into the session settings

#### Kwargs:
 - **get** (bool):  If this is true, return the settings as a dict
  (ignore all other kwargs).
 - **client** (str):  A client identifier, like "mushclient".
 - **version** (str):  A client version
 - **ansi** (bool):  Supports ansi colors
 - **xterm256** (bool):  Supports xterm256 colors or not
 - **mxp** (bool):  Supports MXP or not
utf-8 (bool): Supports UTF-8 or not
 - **screenreader** (bool):  Screen-reader mode on/off
 - **mccp** (bool):  MCCP compression on/off
 - **screenheight** (int):  Screen height in lines
 - **screenwidth** (int):  Screen width in characters
 - **inputdebug** (bool):  Debug input functions
 - **nocolor** (bool):  Strip color
 - **raw** (bool):  Turn off parsing


### text
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L45)]

```python
text(session, *args, **kwargs)
```


 > Main text input from the client. This will execute a command
 > string on the server.

#### Args:
 - **session** (Session):  The active Session to receive the input.
 - **text** (str):  First arg is used as text-command input. Other
  arguments are ignored.


### unmonitor
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L418)]

```python
unmonitor(session, *args, **kwargs)
```


 > Wrapper for turning off monitoring


### unrepeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L369)]

```python
unrepeat(session, *args, **kwargs)
```


 > Wrapper for OOB use


### webclient_options
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/inputfuncs.py#L442)]

```python
webclient_options(session, *args, **kwargs)
```


 > Handles retrieving and changing of options related to the webclient.

 > If kwargs is empty (or contains just a "cmdid"), the saved options will be
 > sent back to the session.
 > A monitor handler will be created to inform the client of any future options
 > that changes.

 > If kwargs is not empty, the key/values stored in there will be persisted
 > to the player object.

#### Kwargs:
  <option name>: an option to save



*No classes found*

