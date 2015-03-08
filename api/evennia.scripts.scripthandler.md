
**Source:** [evennia/scripts/scripthandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L0) | **[^up](evennia.scripts)**

-------------------

The script handler makes sure to check through all stored scripts
to make sure they are still relevant.
An scripthandler is automatically added to all game objects. You
access it through the property 'scripts' on the game object.

-------------------

**Module global variables**



-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - _**[ScriptHandler](evennia.scripts.scripthandler#scripthandler)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ScriptDB](evennia.scripts.models#scriptdb)

_(classes found in this module are **bold**)_

-------------------



-------------------

## ScriptHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L14)]


 > Implements the handler.  This sits on each game object.

('ScriptHandler', '### ScriptHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L18)]\n\n```python\n`__init__`(self, obj=None)\n```\n\n\n > Set up internal state.\n > obj - a reference to the object this handler is attached to.\n\n > We retrieve all scripts attached to this object and check\n > if they are all peristent. If they are not, they are just\n > cruft left over from a server shutdown.\n\n')





### ScriptHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L50)]

```python
add(self, scriptclass, key=None, autostart=True)
```


 > Add an script to this object.

 > scriptclass - either a class object
  inheriting from Script, an instantiated script object
  or a python path to such a class object.
 > key - optional identifier for the script (often set in script
  definition)
 > autostart - start the script upon adding it

### ScriptHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L114)]

```python
all(self, scriptid=None)
```


 > Get all scripts stored in the handler, alternatively all matching a key.

### ScriptHandler.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L91)]

```python
delete(self, scriptid=None)
```


 > Forcibly delete a script from this object.

 > scriptid can be a script key or the path to a script (in the
  latter case all scripts with this path will be deleted!)
  If no scriptid is set, delete all scripts on the object.

### ScriptHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L84)]

```python
get(self, scriptid=None)
```


 > Return one or all scripts on this object matching scriptid. Will return
 > a list.

### ScriptHandler.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L74)]

```python
start(self, scriptid=None)
```


 > Find an already added script and force-start it

### ScriptHandler.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L108)]

```python
stop(self, scriptid=None)
```


 > Alias for delete. scriptid can be a script key or a script path string.

### ScriptHandler.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L120)]

```python
validate(self, init_mode=False)
```


 > Runs a validation on this object's scripts only.
 > This should be called regularly to crank the wheels.





