
**Source:** [evennia/commands/default/system.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L0) | **[^up](evennia.commands.default)**

-------------------

System commands

-------------------

**Module global variables**

- **is_pypy**

-------------------

**Module functions**

- [format_script_list](evennia.commands.default.system#format_script_list)

-------------------

 **Module classes**

- object (_builtin_)
  - [EvTable](evennia.utils.evtable#evtable)
- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdAbout](evennia.commands.default.system#cmdabout)**_
    - _**[CmdObjects](evennia.commands.default.system#cmdobjects)**_
    - _**[CmdPlayers](evennia.commands.default.system#cmdplayers)**_
    - _**[CmdPy](evennia.commands.default.system#cmdpy)**_
    - _**[CmdReload](evennia.commands.default.system#cmdreload)**_
    - _**[CmdReset](evennia.commands.default.system#cmdreset)**_
    - _**[CmdScripts](evennia.commands.default.system#cmdscripts)**_
    - _**[CmdServerLoad](evennia.commands.default.system#cmdserverload)**_
    - _**[CmdService](evennia.commands.default.system#cmdservice)**_
    - _**[CmdShutdown](evennia.commands.default.system#cmdshutdown)**_
    - _**[CmdTime](evennia.commands.default.system#cmdtime)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [PlayerDB](evennia.players.models#playerdb)
  - [ScriptDB](evennia.scripts.models#scriptdb)

_(classes found in this module are **bold**)_

-------------------

### format_script_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L211)]

```python
format_script_list(scripts=None)
```


 > Takes a list of scripts and formats the output.



-------------------

## CmdAbout
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L544)]


 > show Evennia info

 > Usage:
  @about

 > Display info about the game engine.

('CmdAbout', '### CmdAbout.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdAbout.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L559)]

```python
func(self)
```


 > Show the version



-------------------

## CmdObjects
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L340)]


 > statistics on objects in the database

 > Usage:
  @objects [<nr>]

 > Gives statictics on objects in database as well as
 > a list of <nr> latest objects in database. If not
 > given, <nr> defaults to 10.

('CmdObjects', '### CmdObjects.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdObjects.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L356)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdPlayers
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L404)]


 > list all registered players

 > Usage:
  @players [nr]

 > Lists statistics about the Players registered with the game.
 > It will list the <nr> amount of latest registered players
 > If not given, <nr> defaults to 10.

('CmdPlayers', '### CmdPlayers.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdPlayers.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L420)]

```python
func(self)
```


 > List the players



-------------------

## CmdPy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L117)]


 > execute a snippet of python code

 > Usage:
  @py <cmd>

 > Switch:
  time - output an approximate execution time for <cmd>

 > Separate multiple commands by ';'.  A few variables are made
 > available for convenience in order to offer access to the system
 > (you can import more at execution time).

 > Available variables in @py environment:
  self, me                   : caller
  here                       : caller.location
  ev                         : the evennia API
  inherits_from(obj, parent) : check object inheritance

 > You can explore The evennia API from inside the game by calling
 > evennia.help(), evennia.managers.help() etc.

 > {rNote: In the wrong hands this command is a severe security risk.
 > It should only be accessible by trusted server admins/superusers.{n

('CmdPy', '### CmdPy.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdPy.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L149)]

```python
func(self)
```


 > hook function



-------------------

## CmdReload
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L35)]


 > reload the server

 > Usage:
  @reload [reason]

 > This restarts the server. The Portal is not
 > affected. Non-persistent scripts will survive a @reload (use
 > @reset to purge) and at_reload() hooks will be called.

('CmdReload', '### CmdReload.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdReload.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L50)]

```python
func(self)
```


 > Reload the system.



-------------------

## CmdReset
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L61)]


 > reset and reboot the server

 > Usage:
  @reset

 > A cold reboot. This works like a mixture of @reload and @shutdown,
 > - all shutdown hooks will be called and non-persistent scripts will
 > be purged. But the Portal will not be affected and the server will
 > automatically restart again.

('CmdReset', '### CmdReset.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdReset.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L78)]

```python
func(self)
```


 > Reload the system.



-------------------

## CmdScripts
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L244)]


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

('CmdScripts', '### CmdScripts.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdScripts.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L270)]

```python
func(self)
```


 > implement method



-------------------

## CmdServerLoad
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L611)]


 > show server load and memory statistics

 > Usage:
  @server[/mem]

 > Switch:
  mem - return only a string of the current memory usage
  flushmem - flush the idmapper cache

 > This command shows server load statistics and dynamic memory
 > usage. It also allows to flush the cache of accessed database
 > objects.

 > Some Important statistics in the table:

 > {wServer load{n is an average of processor usage. It's usually
 > between 0 (no usage) and 1 (100% usage), but may also be
 > temporarily higher if your computer has multiple CPU cores.

 > The {wResident/Virtual memory{n displays the total memory used by
 > the server process.

 > Evennia {wcaches{n all retrieved database entities when they are
 > loaded by use of the idmapper functionality. This allows Evennia
 > to maintain the same instances of an entity and allowing
 > non-persistent storage schemes. The total amount of cached objects
 > are displayed plus a breakdown of database object types.

 > The {wflushmem{n switch allows to flush the object cache. Please
 > note that due to how Python's memory management works, releasing
 > caches may not show you a lower Residual/Virtual memory footprint,
 > the released memory will instead be re-used by the program.

('CmdServerLoad', '### CmdServerLoad.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdServerLoad.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L652)]

```python
func(self)
```


 > Show list.



-------------------

## CmdService
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L447)]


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

('CmdService', '### CmdService.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdService.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L472)]

```python
func(self)
```


 > Implement command



-------------------

## CmdShutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L86)]


 > stop the server completely

 > Usage:
  @shutdown [announcement]

 > Gracefully shut down both Server and Portal.

('CmdShutdown', '### CmdShutdown.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdShutdown.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L100)]

```python
func(self)
```


 > Define function



-------------------

## CmdTime
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L585)]


 > show server time statistics

 > Usage:
  @time

 > List Server time statistics such as uptime
 > and the current time stamp.

('CmdTime', '### CmdTime.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdTime.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/system.py#L600)]

```python
func(self)
```


 > Show server time data in a table.





