
**Source:** [evennia/prototypes/prototypes.py#L0](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L0) | **[^up](evennia.prototypes)**

-------------------

Handling storage of prototypes, both database-based ones (DBPrototypes) and those defined in modules
(Read-only prototypes). Also contains utility functions, formatters and manager functions.

-------------------

**Module global variables**

- **PROT_FUNCS**
- **mod**
- **prots**
- **variable_name**
- **prot**
- **prototype_key**
- **actual_prot_key**
- **callables**

-------------------

**Module functions**

- [check_permission](evennia.prototypes.prototypes#check_permission)
- [create_prototype](evennia.prototypes.prototypes#create_prototype)
- [delete_prototype](evennia.prototypes.prototypes#delete_prototype)
- [format_available_protfuncs](evennia.prototypes.prototypes#format_available_protfuncs)
- [homogenize_prototype](evennia.prototypes.prototypes#homogenize_prototype)
- [init_spawn_value](evennia.prototypes.prototypes#init_spawn_value)
- [list_prototypes](evennia.prototypes.prototypes#list_prototypes)
- [protfunc_parser](evennia.prototypes.prototypes#protfunc_parser)
- [prototype_to_str](evennia.prototypes.prototypes#prototype_to_str)
- [save_prototype](evennia.prototypes.prototypes#save_prototype)
- [search_objects_with_prototype](evennia.prototypes.prototypes#search_objects_with_prototype)
- [search_prototype](evennia.prototypes.prototypes#search_prototype)
- [validate_prototype](evennia.prototypes.prototypes#validate_prototype)
- [value_to_obj](evennia.prototypes.prototypes#value_to_obj)
- [value_to_obj_or_any](evennia.prototypes.prototypes#value_to_obj_or_any)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- RuntimeError
  - _**[PermissionError](evennia.prototypes.prototypes#permissionerror)**_
  - _**[ValidationError](evennia.prototypes.prototypes#validationerror)**_
- object
  - [EvTable](evennia.utils.evtable#evtable)
- [ScriptBase](evennia.scripts.scripts#scriptbase)
  - [DefaultScript](evennia.scripts.scripts#defaultscript)
    - _**[DbPrototype](evennia.prototypes.prototypes#dbprototype)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)

-------------------

### check_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L778)]

```python
check_permission(prototype_key, action, default=True)
```


 *Helper function to check access to actions on given prototype.*

#### Args:
 - **prototype_key** (str):  The prototype to affect.
 - **action** (str):  One of "spawn" or "edit".
 - **default** (str):  If action is unknown or prototype has no locks

#### Returns:
 - **passes** (bool):  If permission for action is granted or not.


### save_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L183)]

```python
save_prototype(prototype)
```


 *Create/Store a prototype persistently.*

#### Args:
 - **prototype** (dict):  The prototype to save. A `prototype_key` key is
  required.

#### Returns:
 - **prototype** (dict or None):  The prototype stored using the given kwargs, None if deleting.

#### Raises:
prototypes.ValidationError: If prototype does not validate.

#### Note:
No edit/spawn locks will be checked here - if this function is called the caller
is expected to have valid permissions.


### delete_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L276)]

```python
delete_prototype(prototype_key, caller=None)
```


 *Delete a stored prototype*

#### Args:
 - **key** (str):  The persistent prototype to delete.
 - **caller** (Account or Object, optionsl):  Caller aiming to delete a prototype.
  Note that no locks will be checked if`caller` is not passed.
#### Returns:
 - **success** (bool):  If deletion worked or not.
#### Raises:
 - **PermissionError**:  If 'edit' lock was not passed or deletion failed for some other reason.


### format_available_protfuncs
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L678)]

```python
format_available_protfuncs()
```


 *Get all protfuncs in a pretty-formatted form.*

#### Args:
 - **clr** (str, optional):  What coloration tag to use.


### homogenize_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L72)]

```python
homogenize_prototype(prototype, custom_keys=None)
```


 *Homogenize the more free-form prototype supported pre Evennia 0.7 into the stricter form.*


#### Args:
 - **prototype** (dict):  Prototype.
 - **custom_keys** (list, optional):  Custom keys which should not be interpreted as attrs, beyond
  the default reserved keys.

#### Returns:
 - **homogenized** (dict):  Prototype where all non-identified keys grouped as attributes and other
  homogenizations like adding missing prototype_keys and setting a default typeclass.


### init_spawn_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L811)]

```python
init_spawn_value(value, validator=None)
```


 *Analyze the prototype value and produce a value useful at the point of spawning.*

#### Args:
 - **value** (any):  This can be:
  callable - will be called as callable()
  (callable, (args,)) - will be called as callable(*args)
  other - will be assigned depending on the variable type
 - **validator** (callable, optional):  If given, this will be called with the value to
  check and guarantee the outcome is of a given type.

#### Returns:
 - **any** (any):  The (potentially pre-processed value to use for this prototype key)


### list_prototypes
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L416)]

```python
list_prototypes(caller, key=None, tags=None, show_non_use=False, \
    show_non_edit=True)
```


 *Collate a list of found prototypes based on search criteria and access.*

#### Args:
 - **caller** (Account or Object):  The object requesting the list.
 - **key** (str, optional):  Exact or partial prototype key to query for.
 - **tags** (str or list, optional):  Tag key or keys to query for.
 - **show_non_use** (bool, optional):  Show also prototypes the caller may not use.
 - **show_non_edit** (bool, optional):  Show also prototypes the caller may not edit.
#### Returns:
 - **table** (EvTable or None):  An EvTable representation of the prototypes. None
  if no prototypes were found.


### protfunc_parser
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L621)]

```python
protfunc_parser(value, available_functions=None, testing=False, \
    stacktrace=False, **kwargs)
```


 *Parse a prototype value string for a protfunc and process it.*

 *Available protfuncs are specified as callables in one of the modules of*
 *`settings.PROTFUNC_MODULES`, or specified on the command line.*

#### Args:
 - **value** (any):  The value to test for a parseable protfunc. Only strings will be parsed for
  protfuncs, all other types are returned as-is.
 - **available_functions** (dict, optional):  Mapping of name:protfunction to use for this parsing.
  If not set, use default sources.
 - **testing** (bool, optional):  Passed to protfunc. If in a testing mode, some protfuncs may
  behave differently.
 - **stacktrace** (bool, optional):  If set, print the stack parsing process of the protfunc-parser.

#### Kwargs:
 - **session** (Session):  Passed to protfunc. Session of the entity spawning the prototype.
 - **protototype** (dict):  Passed to protfunc. The dict this protfunc is a part of.
 - **current_key** (str):  Passed to protfunc. The key in the prototype that will hold this value.
 - **any** (any):  Passed on to the protfunc.

#### Returns:
 - **testresult** (tuple):  If `testing` is set, returns a tuple (error, result) where error is
  either None or a string detailing the error from protfunc_parser or seen when trying to
  run `literal_eval` on the parsed string.
 - **any** (any):  A structure to replace the string on the prototype level. If this is a
  callable or a (callable, (args,)) structure, it will be executed as if one had supplied
  it to the prototype directly. This structure is also passed through literal_eval so one
  can get actual Python primitives out of it (not just strings). It will also identify
  eventual object #dbrefs in the output from the protfunc.


### prototype_to_str
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L695)]

```python
prototype_to_str(prototype)
```


 *Format a prototype to a nice string representation.*

#### Args:
 - **prototype** (dict):  The prototype.


### save_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L183)]

```python
save_prototype(prototype)
```


 *Create/Store a prototype persistently.*

#### Args:
 - **prototype** (dict):  The prototype to save. A `prototype_key` key is
  required.

#### Returns:
 - **prototype** (dict or None):  The prototype stored using the given kwargs, None if deleting.

#### Raises:
prototypes.ValidationError: If prototype does not validate.

#### Note:
No edit/spawn locks will be checked here - if this function is called the caller
is expected to have valid permissions.


### search_objects_with_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L402)]

```python
search_objects_with_prototype(prototype_key)
```


 *Retrieve all object instances created by a given prototype.*

#### Args:
 - **prototype_key** (str):  The exact (and unique) prototype identifier to query for.

#### Returns:
 - **matches** (Queryset):  All matching objects spawned from this prototype.


### search_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L312)]

```python
search_prototype(key=None, tags=None, require_single=False)
```


 *Find prototypes based on key and/or tags, or all prototypes.*

#### Kwargs:
 - **key** (str):  An exact or partial key to query for.
 - **tags** (str or list):  Tag key or keys to query for. These
  will always be applied with the 'db_protototype'
  tag category.
 - **require_single** (bool):  If set, raise KeyError if the result
  was not found or if there are multiple matches.

 *Return:*
 - **matches** (list):  All found prototype dicts. Empty list if
  no match was found. Note that if neither `key` nor `tags`
  were given, *all* available prototypes will be returned.

#### Raises:
 - **KeyError**:  If `require_single` is True and there are 0 or >1 matches.

#### Note:
The available prototypes is a combination of those supplied in
PROTOTYPE_MODULES and those stored in the database. Note that if
tags are given and the prototype has no tags defined, it will not
be found as a match.


### validate_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L487)]

```python
validate_prototype(prototype, protkey=None, protparents=None, \
    is_prototype_base=True, strict=True, _flags=None)
```


 *Run validation on a prototype, checking for inifinite regress.*

#### Args:
 - **prototype** (dict):  Prototype to validate.
 - **protkey** (str, optional):  The name of the prototype definition. If not given, the prototype
  dict needs to have the `prototype_key` field set.
 - **protpartents** (dict, optional):  The available prototype parent library. If
  note given this will be determined from settings/database.
 - **is_prototype_base** (bool, optional):  We are trying to create a new object *based on this
  object*. This means we can't allow 'mixin'-style prototypes without typeclass/parent
  etc.
 - **strict** (bool, optional):  If unset, don't require needed keys, only check against infinite
  recursion etc.
 - **_flags** (dict, optional):  Internal work dict that should not be set externally.
#### Raises:
 - **RuntimeError**:  If prototype has invalid structure.
 - **RuntimeWarning**:  If prototype has issues that would make it unsuitable to build an object
  with (it may still be useful as a mix-in prototype).


### value_to_obj
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L853)]

```python
value_to_obj(value, force=True)
```


 *Always convert value(s) to Object, or None*


### value_to_obj_or_any
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L839)]

```python
value_to_obj_or_any(value)
```


 *Convert value(s) to Object if possible, otherwise keep original value*



-------------------

## DbPrototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L160)]


 *This stores a single prototype, in an Attribute `prototype`.*


#### DbPrototype.account
 
 *A wrapper for getting database field `db_account`.*

#### DbPrototype.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DbPrototype.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DbPrototype.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DbPrototype.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DbPrototype.desc
 
 *A wrapper for getting database field `db_desc`.*

#### DbPrototype.interval
 
 *A wrapper for getting database field `db_interval`.*

#### DbPrototype.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### DbPrototype.key
 


#### DbPrototype.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DbPrototype.name
 


#### DbPrototype.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DbPrototype.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DbPrototype.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DbPrototype.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### DbPrototype.pk
 


#### DbPrototype.prototype
 
 *Make sure to decouple from db!*

#### DbPrototype.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### DbPrototype.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### DbPrototype.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DbPrototype.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.







-------------------

## PermissionError
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L60)]


 *Unspecified run-time error.*









-------------------

## ValidationError
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/prototypes.py#L64)]


 *Raised on prototype validation errors*











