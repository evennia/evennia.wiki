
**Source:** [evennia/commands/default/system.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L0) | **[^up](evennia.commands.default)**

-------------------

System commands

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [format_script_list](evennia.commands.default.system#format_script_list)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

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
- newobject
  - [EvEditor](evennia.utils.eveditor#eveditor)
  - [EvTable](evennia.utils.evtable#evtable)

-------------------

### format_script_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L276)]

```python
format_script_list(scripts)
```


 > Takes a list of scripts and formats the output.



-------------------

## CmdAbout
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L653)]


 > show Evennia info

 > Usage:
  @about

 > Display info about the game engine.



### CmdAbout.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAbout.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L668)]

```python
func(self)
```


 > Display information about server or target



-------------------

## CmdAccounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L461)]


 > Manage registered accounts

 > Usage:
  @accounts [nr]
  @accounts/delete <name or #id> [: reason]

 > Switches:
  delete    - delete an account from the server

 > By default, lists statistics about the Accounts registered with the game.
 > It will list the <nr> amount of latest registered accounts
 > If not given, <nr> defaults to 10.



### CmdAccounts.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAccounts.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L482)]

```python
func(self)
```


 > List the accounts



-------------------

## CmdObjects
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L402)]


 > statistics on objects in the database

 > Usage:
  @objects [<nr>]

 > Gives statictics on objects in database as well as
 > a list of <nr> latest objects in database. If not
 > given, <nr> defaults to 10.



### CmdObjects.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdObjects.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L418)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdPy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L216)]


 > execute a snippet of python code

 > Usage:
  @py <cmd>
  @py/edit

 > Switches:
  time - output an approximate execution time for <cmd>
  edit - open a code editor for multi-line code experimentation

 > Separate multiple commands by ';' or open the editor using the
 > /edit switch.  A few variables are made available for convenience
 > in order to offer access to the system (you can import more at
 > execution time).

 > Available variables in @py environment:
  self, me                   : caller
  here                       : caller.location
  ev                         : the evennia API
  inherits_from(obj, parent) : check object inheritance

 > You can explore The evennia API from inside the game by calling
 > evennia.help(), evennia.managers.help() etc.

 > |rNote: In the wrong hands this command is a severe security risk.
 > It should only be accessible by trusted server admins/superusers.|n



### CmdPy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPy.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L252)]

```python
func(self)
```


 > hook function



-------------------

## CmdReload
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L38)]


 > reload the server

 > Usage:
  @reload [reason]

 > This restarts the server. The Portal is not
 > affected. Non-persistent scripts will survive a @reload (use
 > @reset to purge) and at_reload() hooks will be called.



### CmdReload.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdReload.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L53)]

```python
func(self)
```


 > Reload the system.



-------------------

## CmdReset
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L64)]


 > reset and reboot the server

 > Usage:
  @reset

#### Notes:
  For normal updating you are recommended to use @reload rather
  than this command. Use @shutdown for a complete stop of
  everything.

 > This emulates a cold reboot of the Server component of Evennia.
 > The difference to @shutdown is that the Server will auto-reboot
 > and that it does not affect the Portal, so no users will be
 > disconnected. Contrary to @reload however, all shutdown hooks will
 > be called and any non-database saved scripts, ndb-attributes,
 > cmdsets etc will be wiped.



### CmdReset.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdReset.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L89)]

```python
func(self)
```


 > Reload the system.



-------------------

## CmdScripts
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L309)]


 > list and manage all running scripts

 > Usage:
  @scripts[/switches] [#dbref, key, script.path or <obj>]

 > Switches:
  start - start a script (must supply a script path)
  stop - stops an existing script
  kill - kills a script - without running its cleanup hooks
  validate - run a validation on the script(s)

 > If no switches are given, this command just views all active
 > scripts. The argument can be either an object, at which point it
 > will be searched for all scripts defined on it, or a script name
 > or #dbref. For using the /stop switch, a unique script #dbref is
 > required since whole classes of scripts often have the same name.

 > Use @script for managing commands on objects.



### CmdScripts.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdScripts.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L336)]

```python
func(self)
```


 > implement method



-------------------

## CmdServerLoad
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L727)]


 > show server load and memory statistics

 > Usage:
  @server[/mem]

 > Switches:
  mem - return only a string of the current memory usage
  flushmem - flush the idmapper cache

 > This command shows server load statistics and dynamic memory
 > usage. It also allows to flush the cache of accessed database
 > objects.

 > Some Important statistics in the table:

 > |wServer load|n is an average of processor usage. It's usually
 > between 0 (no usage) and 1 (100% usage), but may also be
 > temporarily higher if your computer has multiple CPU cores.

 > The |wResident/Virtual memory|n displays the total memory used by
 > the server process.

 > Evennia |wcaches|n all retrieved database entities when they are
 > loaded by use of the idmapper functionality. This allows Evennia
 > to maintain the same instances of an entity and allowing
 > non-persistent storage schemes. The total amount of cached objects
 > are displayed plus a breakdown of database object types.

 > The |wflushmem|n switch allows to flush the object cache. Please
 > note that due to how Python's memory management works, releasing
 > caches may not show you a lower Residual/Virtual memory footprint,
 > the released memory will instead be re-used by the program.



### CmdServerLoad.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdServerLoad.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L769)]

```python
func(self)
```


 > Show list.



-------------------

## CmdService
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L559)]


 > manage system services

 > Usage:
  @service[/switch] <service>

 > Switches:
  list   - shows all available services (default)
  start  - activates or reactivate a service
  stop   - stops/inactivate a service (can often be restarted)
  delete - tries to permanently remove a service

 > Service management system. Allows for the listing,
 > starting, and stopping of services. If no switches
 > are given, services will be listed. Note that to operate on the
 > service you have to supply the full (green or red) name as given
 > in the list.



### CmdService.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdService.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L585)]

```python
func(self)
```


 > Implement command



-------------------

## CmdShutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L97)]


 > stop the server completely

 > Usage:
  @shutdown [announcement]

 > Gracefully shut down both Server and Portal.



### CmdShutdown.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdShutdown.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L111)]

```python
func(self)
```


 > Define function



-------------------

## CmdTickers
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L873)]


 > View running tickers

 > Usage:
  @tickers

#### Note: Tickers are created, stopped and manipulated in Python code
 > using the TickerHandler. This is merely a convenience function for
 > inspecting the current status.



### CmdTickers.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTickers.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L889)]

```python
func(self)
```






-------------------

## CmdTime
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L694)]


 > show server time statistics

 > Usage:
  @time

 > List Server time statistics such as uptime
 > and the current time stamp.



### CmdTime.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTime.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L709)]

```python
func(self)
```


 > Show server time data in a table.





