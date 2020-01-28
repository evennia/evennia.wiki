
**Source:** [evennia/commands/default/system.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L0) | **[^up](evennia.commands.default)**

-------------------

System commands

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [evennia_local_vars](evennia.commands.default.system#evennia_local_vars)
- [format_script_list](evennia.commands.default.system#format_script_list)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - [EvEditor](evennia.utils.eveditor#eveditor)
  - [EvMore](evennia.utils.evmore#evmore)
  - [EvTable](evennia.utils.evtable#evtable)
- InteractiveConsole
  - _**[EvenniaPythonConsole](evennia.commands.default.system#evenniapythonconsole)**_
- AbstractUser
  - [AccountDB](evennia.accounts.models#accountdb)
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdAbout](evennia.commands.default.system#cmdabout)**_
    - _**[CmdAccounts](evennia.commands.default.system#cmdaccounts)**_
    - _**[CmdObjects](evennia.commands.default.system#cmdobjects)**_
    - _**[CmdPy](evennia.commands.default.system#cmdpy)**_
    - _**[CmdReload](evennia.commands.default.system#cmdreload)**_
    - _**[CmdReset](evennia.commands.default.system#cmdreset)**_
    - _**[CmdScripts](evennia.commands.default.system#cmdscripts)**_
    - _**[CmdServerLoad](evennia.commands.default.system#cmdserverload)**_
    - _**[CmdService](evennia.commands.default.system#cmdservice)**_
    - _**[CmdShutdown](evennia.commands.default.system#cmdshutdown)**_
    - _**[CmdTickers](evennia.commands.default.system#cmdtickers)**_
    - _**[CmdTime](evennia.commands.default.system#cmdtime)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [AccountDB](evennia.accounts.models#accountdb)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [ScriptDB](evennia.scripts.models#scriptdb)

-------------------

### evennia_local_vars
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L248)]

```python
evennia_local_vars(caller)
```


 *Return Evennia local variables usable in the py command as a dictionary.*


### format_script_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L413)]

```python
format_script_list(scripts)
```


 *Takes a list of scripts and formats the output.*



-------------------

## CmdAbout
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L849)]


 *show Evennia info*

 *Usage:*
  about

 *Display info about the game engine.*



### CmdAbout.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdAccounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L643)]


 *Manage registered accounts*

 *Usage:*
  accounts [nr]
  accounts/delete <name or #id> [: reason]

 *Switches:*
  delete    - delete an account from the server

 *By default, lists statistics about the Accounts registered with the game.*
 *It will list the <nr> amount of latest registered accounts*
 *If not given, <nr> defaults to 10.*



### CmdAccounts.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdObjects
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L556)]


 *statistics on objects in the database*

 *Usage:*
  objects [<nr>]

 *Gives statictics on objects in database as well as*
 *a list of <nr> latest objects in database. If not*
 *given, <nr> defaults to 10.*



### CmdObjects.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdPy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L298)]


 *execute a snippet of python code*

 *Usage:*
  py [cmd]
  py/edit
  py/time <cmd>
  py/clientraw <cmd>
  py/noecho

 *Switches:*
  time - output an approximate execution time for <cmd>
  edit - open a code editor for multi-line code experimentation
  clientraw - turn off all client-specific escaping. Note that this may
  lead to different output depending on prototocol (such as angular brackets
  being parsed as HTML in the webclient but not in telnet clients)
  noecho - in Python console mode, turn off the input echo (e.g. if your client
  does this for you already)

 *Without argument, open a Python console in-game. This is a full console,*
 *accepting multi-line Python code for testing and debugging. Type `exit()` to*
 *return to the game. If Evennia is reloaded, the console will be closed.*

 *Enter a line of instruction after the 'py' command to execute it*
 *immediately.  Separate multiple commands by ';' or open the code editor*
 *using the /edit switch (all lines added in editor will be executed*
 *immediately when closing or using the execute command in the editor).*

 *A few variables are made available for convenience in order to offer access*
 *to the system (you can import more at execution time).*

 *Available variables in py environment:*
  self, me                   : caller
  here                       : caller.location
  evennia                    : the evennia API
  inherits_from(obj, parent) : check object inheritance

 *You can explore The evennia API from inside the game by calling*
 *the `__doc__` property on entities:*
  py evennia.__doc__
  py evennia.managers.__doc__

 *|rNote: In the wrong hands this command is a severe security risk.  It*
 *should only be accessible by trusted server admins/superusers.|n*



### CmdPy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdReload
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L50)]


 *reload the server*

 *Usage:*
  reload [reason]

 *This restarts the server. The Portal is not*
 *affected. Non-persistent scripts will survive a reload (use*
 *reset to purge) and at_reload() hooks will be called.*



### CmdReload.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdReset
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L78)]


 *reset and reboot the server*

 *Usage:*
  reset

#### Notes:
  For normal updating you are recommended to use reload rather
  than this command. Use shutdown for a complete stop of
  everything.

 *This emulates a cold reboot of the Server component of Evennia.*
 *The difference to shutdown is that the Server will auto-reboot*
 *and that it does not affect the Portal, so no users will be*
 *disconnected. Contrary to reload however, all shutdown hooks will*
 *be called and any non-database saved scripts, ndb-attributes,*
 *cmdsets etc will be wiped.*



### CmdReset.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdScripts
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L462)]


 *list and manage all running scripts*

 *Usage:*
  scripts[/switches] [#dbref, key, script.path or <obj>]

 *Switches:*
  start - start a script (must supply a script path)
  stop - stops an existing script
  kill - kills a script - without running its cleanup hooks
  validate - run a validation on the script(s)

 *If no switches are given, this command just views all active*
 *scripts. The argument can be either an object, at which point it*
 *will be searched for all scripts defined on it, or a script name*
 *or #dbref. For using the /stop switch, a unique script #dbref is*
 *required since whole classes of scripts often have the same name.*

 *Use script for managing commands on objects.*



### CmdScripts.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdServerLoad
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L935)]


 *show server load and memory statistics*

 *Usage:*
  server[/mem]

 *Switches:*
  mem - return only a string of the current memory usage
  flushmem - flush the idmapper cache

 *This command shows server load statistics and dynamic memory*
 *usage. It also allows to flush the cache of accessed database*
 *objects.*

 *Some Important statistics in the table:*

 *|wServer load|n is an average of processor usage. It's usually*
 *between 0 (no usage) and 1 (100% usage), but may also be*
 *temporarily higher if your computer has multiple CPU cores.*

 *The |wResident/Virtual memory|n displays the total memory used by*
 *the server process.*

 *Evennia |wcaches|n all retrieved database entities when they are*
 *loaded by use of the idmapper functionality. This allows Evennia*
 *to maintain the same instances of an entity and allowing*
 *non-persistent storage schemes. The total amount of cached objects*
 *are displayed plus a breakdown of database object types.*

 *The |wflushmem|n switch allows to flush the object cache. Please*
 *note that due to how Python's memory management works, releasing*
 *caches may not show you a lower Residual/Virtual memory footprint,*
 *the released memory will instead be re-used by the program.*



### CmdServerLoad.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdService
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L753)]


 *manage system services*

 *Usage:*
  service[/switch] <service>

 *Switches:*
  list   - shows all available services (default)
  start  - activates or reactivate a service
  stop   - stops/inactivate a service (can often be restarted)
  delete - tries to permanently remove a service

 *Service management system. Allows for the listing,*
 *starting, and stopping of services. If no switches*
 *are given, services will be listed. Note that to operate on the*
 *service you have to supply the full (green or red) name as given*
 *in the list.*



### CmdService.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdShutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L112)]


 *stop the server completely*

 *Usage:*
  shutdown [announcement]

 *Gracefully shut down both Server and Portal.*



### CmdShutdown.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTickers
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L1108)]


 *View running tickers*

 *Usage:*
  tickers

#### Note: Tickers are created, stopped and manipulated in Python code
 *using the TickerHandler. This is merely a convenience function for*
 *inspecting the current status.*



### CmdTickers.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTime
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L893)]


 *show server time statistics*

 *Usage:*
  time

 *List Server time statistics such as uptime*
 *and the current time stamp.*



### CmdTime.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## EvenniaPythonConsole
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L262)]


 *Evennia wrapper around a Python interactive console.*



### EvenniaPythonConsole.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L266)]

```python
__init__(self, caller)
```


 *Constructor.*

 *The optional locals argument will be passed to the*
 *InteractiveInterpreter base class.*

 *The optional filename argument should specify the (file)name*
 *of the input stream; it will show up in tracebacks.*









