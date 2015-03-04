
**Source:** [evennia/utils/dbserialize.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L0) | **[^up](evennia.utils)**

-------------------

> This module handles serialization of arbitrary python structural data,
> intended primarily to be stored in the database. It also supports
> storing Django model instances (which plain pickle cannot do).
> 
> This serialization is used internally by the server, notably for
> storing data in Attributes and for piping data to process pools.
> 
> The purpose of dbserialize is to handle all forms of data. For
> well-structured non-arbitrary exchange, such as communicating with a
> rich web client, a simpler JSON serialization makes more sense.
> 
> This module also implements the SaverList, SaverDict and SaverSet
> classes. These are iterables that track their position in a nested
> structure and makes sure to send updates up to their root. This is
> used by Attributes - without it, one would not be able to update mutables
> in-situ, e.g obj.db.mynestedlist[3][5] = 3 would never be saved and
> be out of sync with the database.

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

 **Module classes**

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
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

_(classes found in this module are **bold**)_

-------------------

### dbserialize

```python
dbserialize(data=None)
```
**Source:** [evennia/utils/dbserialize.py#L380](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L380)

> Serialize to pickled form in one step


### dbunserialize

```python
dbunserialize(data, db_obj=None)
```
**Source:** [evennia/utils/dbserialize.py#L385](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L385)

> Un-serialize in one step. See from_pickle for help db_obj.


### do_pickle

```python
do_pickle(data=None)
```
**Source:** [evennia/utils/dbserialize.py#L370](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L370)

> Perform pickle to string


### do_unpickle

```python
do_unpickle(data=None)
```
**Source:** [evennia/utils/dbserialize.py#L375](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L375)

> Retrieve pickle from pickled string


### from_pickle

```python
from_pickle(data, db_obj=None)
```
**Source:** [evennia/utils/dbserialize.py#L277](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L277)

> This should be fed a just de-pickled data object. It will be converted back
> to a form that may contain database objects again. Note that if a database
> object was removed (or changed in-place) in the database, None will be
> returned.
> 
> db_obj - this is the model instance (normally an Attribute) that
>   _Saver*-type iterables (_SaverList etc) will save to when they
>   update. It must have a 'value' property that saves assigned data
>   to the database. Skip if not serializing onto a given object.
> 
> If db_obj is given, this function will convert lists, dicts and sets
> to their _SaverList, _SaverDict and _SaverSet counterparts.


### pack_dbobj

```python
pack_dbobj(item=None)
```
**Source:** [evennia/utils/dbserialize.py#L209](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L209)

> Check and convert django database objects to an internal representation.
> This either returns the original input item or a tuple
>   ("__packed_dbobj__", key, creation_time, id)


### to_pickle

```python
to_pickle(data=None)
```
**Source:** [evennia/utils/dbserialize.py#L245](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L245)

> This prepares data on arbitrary form to be pickled. It handles any nested
> structure and returns data on a form that is safe to pickle (including
> having converted any database models to their internal representation).
> We also convert any Saver*-type objects back to their normal
> representations, they are not pickle-safe.


### unpack_dbobj

```python
unpack_dbobj(item=None)
```
**Source:** [evennia/utils/dbserialize.py#L225](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L225)

> Check and convert internal representations back to Django database models.
> The fact that item is a packed dbobj should be checked before this call.
> This either returns the original input or converts the internal store back
> to a database representation (its typeclass is returned if applicable).





