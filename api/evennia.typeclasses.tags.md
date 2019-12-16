
**Source:** [evennia/typeclasses/tags.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L0) | **[^up](evennia.typeclasses)**

-------------------

Tags are entities that are attached to objects in the same way as
Attributes. But contrary to Attributes, which are unique to an
individual object, a single Tag can be attached to any number of
objects at the same time.

Tags are used for tagging, obviously, but the data structure is also
used for storing Aliases and Permissions. This module contains the
respective handlers.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict
  - defaultdict
- object
  - _**[TagHandler](evennia.typeclasses.tags#taghandler)**_
    - _**[AliasHandler](evennia.typeclasses.tags#aliashandler)**_
    - _**[PermissionHandler](evennia.typeclasses.tags#permissionhandler)**_
- Model
  - _**[Tag](evennia.typeclasses.tags#tag)**_

-------------------

*No functions found.*

-------------------

## AliasHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L500)]


 *A handler for the Alias Tag type.*



### AliasHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L115)]

```python
__init__(self, obj)
```


 *Tags are stored internally in the TypedObject.db_tags m2m*
 *field with an tag.db_model based on the obj the taghandler is*
 *stored on and with a tagtype given by self.handlertype*

#### Args:
 - **obj** (object):  The object on which the handler is set.







-------------------

## PermissionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L509)]


 *A handler for the Permission Tag type.*



### PermissionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L115)]

```python
__init__(self, obj)
```


 *Tags are stored internally in the TypedObject.db_tags m2m*
 *field with an tag.db_model based on the obj the taghandler is*
 *stored on and with a tagtype given by self.handlertype*

#### Args:
 - **obj** (object):  The object on which the handler is set.







-------------------

## Tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L28)]


 *Tags are quick markers for objects in-game. An typeobject can have*
 *any number of tags, stored via its db_tags property.  Tagging*
 *similar objects will make it easier to quickly locate the group*
 *later (such as when implementing zones). The main advantage of*
 *tagging as opposed to using tags is speed; a tag is very*
 *limited in what data it can hold, and the tag key+category is*
 *indexed for efficient lookup in the database. Tags are shared*
 *between objects - a new tag is only created if the key+category*
 *combination did not previously exist, making them unsuitable for*
 *storing object-related data (for this a full tag should be*
 *used).*

 *The 'db_data' field is intended as a documentation field for the*
 *tag itself, such as to document what this tag+category stands for*
 *and display that in a web interface or similar.*

 *The main default use for Tags is to implement Aliases for objects.*
 *this uses the 'aliases' tag category, which is also checked by the*
 *default search functions of Evennia to allow quick searches by alias.*


#### Tag.pk
 



### Tag.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv3.7/lib/python3.7/site-packages/django/db/models/base.py#L401)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## TagHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L106)]


 *Generic tag-handler. Accessed via TypedObject.tags.*



### TagHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L115)]

```python
__init__(self, obj)
```


 *Tags are stored internally in the TypedObject.db_tags m2m*
 *field with an tag.db_model based on the obj the taghandler is*
 *stored on and with a tagtype given by self.handlertype*

#### Args:
 - **obj** (object):  The object on which the handler is set.









