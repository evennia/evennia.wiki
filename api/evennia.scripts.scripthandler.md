
**Source:** [evennia/scripts/scripthandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L0) | **[^up](evennia.scripts)**

-------------------

The script handler makes sure to check through all stored scripts to
make sure they are still relevant. A scripthandler is automatically
added to all game objects. You access it through the property
`scripts` on the game object.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - _**[ScriptHandler](evennia.scripts.scripthandler#scripthandler)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ScriptDB](evennia.scripts.models#scriptdb)

-------------------

*No functions found.*

-------------------

## ScriptHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L17)]


 *Implements the handler.  This sits on each game object.*



### ScriptHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L23)]

```python
__init__(self, obj)
```


 *Set up internal state.*

#### Args:
 - **obj** (Object):  A reference to the object this handler is
  attached to.





### ScriptHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L58)]

```python
add(self, scriptclass, key=None, autostart=True)
```


 *Add a script to this object.*

#### Args:
 - **scriptclass** (Scriptclass, Script or str):  Either a class
  object inheriting from DefaultScript, an instantiated
  script object or a python path to such a class object.
 - **key** (str, optional):  Identifier for the script (often set
  in script definition and listings)
 - **autostart** (bool, optional):  Start the script upon adding it.

### ScriptHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L134)]

```python
all(self)
```


 *Get all scripts stored in this handler.*

### ScriptHandler.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L114)]

```python
delete(self, key=None)
```


 *Forcibly delete a script from this object.*

#### Args:
 - **key** (str, optional):  A script key or the path to a script (in the
  latter case all scripts with this path will be deleted!)
  If no key is given, delete *all* scripts on the object!

### ScriptHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L101)]

```python
get(self, key)
```


 *Search scripts on this object.*

#### Args:
 - **key** (str):  Search criterion, the script's key or dbref.

#### Returns:
 - **scripts** (list):  The found scripts matching `key`.

### ScriptHandler.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L84)]

```python
start(self, key)
```


 *Find scripts and force-start them*

#### Args:
 - **key** (str):  The script's key or dbref.

#### Returns:
 - **nr_started** (int):  The number of started scripts found.

### ScriptHandler.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L114)]

```python
delete(self, key=None)
```


 *Forcibly delete a script from this object.*

#### Args:
 - **key** (str, optional):  A script key or the path to a script (in the
  latter case all scripts with this path will be deleted!)
  If no key is given, delete *all* scripts on the object!

### ScriptHandler.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L141)]

```python
validate(self, init_mode=False)
```


 *Runs a validation on this object's scripts only.  This should*
 *be called regularly to crank the wheels.*

#### Args:
 - **init_mode** (str, optional):  - This is used during server
  upstart and can have three values:
  - `False` (no init mode). Called during run.
  - `"reset"` - server reboot. Kill non-persistent scripts
  - `"reload"` - server reload. Keep non-persistent scripts.





