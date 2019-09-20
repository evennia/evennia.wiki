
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

- object
  - _**[ScriptHandler](evennia.scripts.scripthandler#scripthandler)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ScriptDB](evennia.scripts.models#scriptdb)

-------------------

*No functions found.*

-------------------

## ScriptHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L15)]


 *Implements the handler.  This sits on each game object.*



### ScriptHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripthandler.py#L21)]

```python
__init__(self, obj)
```


 *Set up internal state.*

#### Args:
 - **obj** (Object):  A reference to the object this handler is
  attached to.









