
([evennia/utils/dbserialize.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/dbserialize.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - dict (_builtin_)
     - [defaultdict](collections#defaultdict)
   - object (_builtin_)
     - _**[_SaverMutable](evennia.utils.dbserialize#_savermutable)**_
       - _**[_SaverDict](evennia.utils.dbserialize#_saverdict)**_
       - _**[_SaverList](evennia.utils.dbserialize#_saverlist)**_
       - _**[_SaverSet](evennia.utils.dbserialize#_saverset)**_
   - [Mapping](_abcoll#mapping)
     - [MutableMapping](_abcoll#mutablemapping)
       - _**[_SaverDict](evennia.utils.dbserialize#_saverdict)**_
   - [Sequence](_abcoll#sequence)
     - [MutableSequence](_abcoll#mutablesequence)
       - _**[_SaverList](evennia.utils.dbserialize#_saverlist)**_
   - [Set](_abcoll#set)
     - [MutableSet](_abcoll#mutableset)
       - _**[_SaverSet](evennia.utils.dbserialize#_saverset)**_
   - [Model](django.db.models.base#model)
     - [ContentType](django.contrib.contenttypes.models#contenttype)
   - [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
     - [ServerConfig](evennia.server.models#serverconfig)
   - [Exception](exceptions#exception)
     - [ObjectDoesNotExist](django.core.exceptions#objectdoesnotexist)

This module handles serialization of arbitrary python structural data,
intended primarily to be stored in the database. It also supports
storing Django model instances (which plain pickle cannot do).

This serialization is used internally by the server, notably for
storing data in Attributes and for piping data to process pools.

The purpose of dbserialize is to handle all forms of data. For
well-structured non-arbitrary exchange, such as communicating with a
rich web client, a simpler JSON serialization makes more sense.

This module also implements the SaverList, SaverDict and SaverSet
classes. These are iterables that track their position in a nested
structure and makes sure to send updates up to their root. This is
used by Attributes - without it, one would not be able to update mutables
in-situ, e.g obj.db.mynestedlist[3][5] = 3 would never be saved and
be out of sync with the database.



