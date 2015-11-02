
**Source:** [evennia/utils/dbserialize.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L0) | **[^up](evennia.utils)**

-------------------

This module handles serialization of arbitrary python structural data,
intended primarily to be stored in the database. It also supports
storing Django model instances (which plain pickle cannot do).

This serialization is used internally by the server, notably for
storing data in Attributes and for piping data to process pools.

The purpose of dbserialize is to handle all forms of data. For
well-structured non-arbitrary exchange, such as communicating with a
rich web client, a simpler JSON serialization makes more sense.

This module also implements the `SaverList`, `SaverDict` and `SaverSet`
classes. These are iterables that track their position in a nested
structure and makes sure to send updates up to their root. This is
used by Attributes - without it, one would not be able to update mutables
in-situ, e.g `obj.db.mynestedlist[3][5] = 3` would never be saved and
be out of sync with the database.

-------------------

**Module global variables**

- **PICKLE_PROTOCOL**

-------------------

**Module functions**

- [dbserialize](evennia.utils.dbserialize#dbserialize)
- [dbunserialize](evennia.utils.dbserialize#dbunserialize)
- [do_pickle](evennia.utils.dbserialize#do_pickle)
- [do_unpickle](evennia.utils.dbserialize#do_unpickle)
- [from_pickle](evennia.utils.dbserialize#from_pickle)
- [pack_dbobj](evennia.utils.dbserialize#pack_dbobj)
- [to_pickle](evennia.utils.dbserialize#to_pickle)
- [unpack_dbobj](evennia.utils.dbserialize#unpack_dbobj)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- long (_builtin_)
  - newint
- object (_builtin_)
  - newobject
    - _**[_SaverMutable](evennia.utils.dbserialize#_savermutable)**_
      - _**[_SaverDict](evennia.utils.dbserialize#_saverdict)**_
      - _**[_SaverList](evennia.utils.dbserialize#_saverlist)**_
      - _**[_SaverSet](evennia.utils.dbserialize#_saverset)**_
- Mapping
  - MutableMapping
    - _**[_SaverDict](evennia.utils.dbserialize#_saverdict)**_
- Sequence
  - MutableSequence
    - _**[_SaverList](evennia.utils.dbserialize#_saverlist)**_
- Set
  - MutableSet
    - _**[_SaverSet](evennia.utils.dbserialize#_saverset)**_
- Model
  - ContentType
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)
- Exception
  - ObjectDoesNotExist

-------------------

### dbserialize
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L413)]

```python
dbserialize(data)
```


 > Serialize to pickled form in one step


### dbunserialize
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L418)]

```python
dbunserialize(data, db_obj=None)
```


 > Un-serialize in one step. See from_pickle for help db_obj.


### do_pickle
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L403)]

```python
do_pickle(data)
```


 > Perform pickle to string


### do_unpickle
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L408)]

```python
do_unpickle(data)
```


 > Retrieve pickle from pickled string


### from_pickle
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L305)]

```python
from_pickle(data, db_obj=None)
```


 > This should be fed a just de-pickled data object. It will be converted back
 > to a form that may contain database objects again. Note that if a database
 > object was removed (or changed in-place) in the database, None will be
 > returned.

 > Args_
 - **data** (any):  Pickled data to unpickle.
 - **db_obj** (Atribute, any):  This is the model instance (normally
  an Attribute) that _Saver*-type iterables (_SaverList etc)
  will save to when they update. It must have a 'value' property
  that saves assigned data to the database. Skip if not
  serializing onto a given object.  If db_obj is given, this
  function will convert lists, dicts and sets to their
  _SaverList, _SaverDict and _SaverSet counterparts.

#### Returns:
 - **data** (any):  Unpickled data.


### pack_dbobj
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L216)]

```python
pack_dbobj(item)
```


 > Check and convert django database objects to an internal representation.

#### Args:
 - **item** (any):  A database entity to pack

#### Returns:
 - **packed** (any or tuple):  Either returns the original input item
  or the packing tuple `("__packed_dbobj__", key, creation_time, id)`.


### to_pickle
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L266)]

```python
to_pickle(data)
```


 > This prepares data on arbitrary form to be pickled. It handles any
 > nested structure and returns data on a form that is safe to pickle
 > (including having converted any database models to their internal
 > representation).  We also convert any Saver*-type objects back to
 > their normal representations, they are not pickle-safe.

#### Args:
 - **data** (any):  Data to pickle.

#### Returns:
 - **data** (any):  Pickled data.


### unpack_dbobj
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L238)]

```python
unpack_dbobj(item)
```


 > Check and convert internal representations back to Django database
 > models.

#### Args:
 - **item** (packed_dbobj):  The fact that item is a packed dbobj
  should be checked before this call.

#### Returns:
 - **unpacked** (any):  Either the original input or converts the
  internal store back to a database representation (its
  typeclass is returned if applicable).



*No classes found*

