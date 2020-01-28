
**Source:** [evennia/typeclasses/managers.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L0) | **[^up](evennia.typeclasses)**

-------------------

This implements the common managers that are used by the
abstract models in dbobjects.py (and which are thus shared by
all Attributes and TypedObjects).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Aggregate
  - Count
- Model
  - [Tag](evennia.typeclasses.tags#tag)
- Combinable
  - F
- Expression
  - ExpressionWrapper
- Func
  - Cast
- Field
  - FloatField
- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - _**[TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)**_
    - _**[TypeclassManager](evennia.typeclasses.managers#typeclassmanager)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Attribute](evennia.typeclasses.attributes#attribute)

-------------------

*No functions found.*

-------------------

## TypeclassManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L579)]


 *Manager for the typeclasses. The main purpose of this manager is*
 *to limit database queries to the given typeclass despite all*
 *typeclasses technically being defined in the same core database*
 *model.*


#### TypeclassManager.db
 



### TypeclassManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv3.7/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## TypedObjectManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L23)]


 *Common ObjectManager for all dbobjects.*


#### TypedObjectManager.db
 



### TypedObjectManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv3.7/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









