
**Source:** [evennia/typeclasses/attributes.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L0) | **[^up](evennia.typeclasses)**

-------------------

Attributes are arbitrary data stored on objects. Attributes supports
both pure-string values and pickled arbitrary data.

Attributes are also used to implement Nicks. This module also contains
the Attribute- and NickHandlers as well as the `NAttributeHandler`,
which is a non-db version of Attributes.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [initialize_nick_templates](evennia.typeclasses.attributes#initialize_nick_templates)
- [parse_nick_template](evennia.typeclasses.attributes#parse_nick_template)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- ValueError
  - _**[NickTemplateInvalid](evennia.typeclasses.attributes#nicktemplateinvalid)**_
- object
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - _**[AttributeHandler](evennia.typeclasses.attributes#attributehandler)**_
    - _**[NickHandler](evennia.typeclasses.attributes#nickhandler)**_
  - _**[NAttributeHandler](evennia.typeclasses.attributes#nattributehandler)**_
  - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - _**[Attribute](evennia.typeclasses.attributes#attribute)**_
- Field
  - [PickledObjectField](evennia.utils.picklefield#pickledobjectfield)

-------------------

### initialize_nick_templates
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L839)]

```python
initialize_nick_templates(in_template, out_template)
```


 *Initialize the nick templates for matching and remapping a string.*

#### Args:
 - **in_template** (str):  The template to be used for nick recognition.
 - **out_template** (str):  The template to be used to replace the string
  matched by the in_template.

#### Returns:
 - **regex** (regex):  Regex to match against strings
 - **template** (str):  Template with markers {arg1}, {arg2}, etc for
  replacement using the standard .format method.

#### Raises:
 - **NickTemplateInvalid**:  If the in/out template does not have a matching
  number of $args.


### parse_nick_template
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L880)]

```python
parse_nick_template(string, template_regex, outtemplate)
```


 *Parse a text using a template and map it to another template*

#### Args:
 - **string** (str):  The input string to processj
 - **template_regex** (regex):  A template regex created with
  initialize_nick_template.
 - **outtemplate** (str):  The template to which to map the matches
  produced by the template_regex. This should have $1, $2,
  etc to match the regex.



-------------------

## Attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L34)]


 *Attributes are things that are specific to different types of objects. For*
 *example, a drink container needs to store its fill level, whereas an exit*
 *needs to store its open/closed/locked/unlocked state. These are done via*
 *attributes, rather than making different classes for each object type and*
 *storing them directly. The added benefit is that we can add/remove*
 *attributes on the fly as we like.*

 *The Attribute class defines the following properties:*
- key (str): Primary identifier.
- lock_storage (str): Perm strings.
- model (str): A string defining the model this is connected to. This
  is a natural_key, like "objects.objectdb"
- date_created (datetime): When the attribute was created.
- value (any): The data stored in the attribute, in pickled form
  using wrappers to be able to store/retrieve models.
- strvalue (str): String-only data. This data is not pickled and
  is thus faster to search for in the database.
- category (str): Optional character string for grouping the
  Attribute.


#### Attribute.attrtype
 


#### Attribute.category
 


#### Attribute.date_created
 


#### Attribute.key
 


#### Attribute.lock_storage
 


#### Attribute.model
 


#### Attribute.pk
 


#### Attribute.strvalue
 


#### Attribute.value
 
 *Getter. Allows for `value = self.value`.*
 *We cannot cache here since it makes certain cases (such*
 *as storing a dbobj which is then deleted elsewhere) out-of-sync.*
 *The overhead of unpickling seems hard to avoid.*


### Attribute.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv3.7/lib/python3.7/site-packages/django/db/models/base.py#L401)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*




#### Attribute.locks
 *Handler*



-------------------

## AttributeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L216)]


 *Handler for adding Attributes to the object.*



### AttributeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L227)]

```python
__init__(self, obj)
```


 *Initialize handler.*







-------------------

## NAttributeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L1042)]


 *This stand-alone handler manages non-database saving.*
 *It is similar to `AttributeHandler` and is used*
 *by the `.ndb` handler in the same way as `.db` does*
 *for the `AttributeHandler`.*



### NAttributeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L1050)]

```python
__init__(self, obj)
```


 *Initialized on the object*







-------------------

## NickHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L899)]


 *Handles the addition and removal of Nicks. Nicks are special*
 *versions of Attributes with an `_attrtype` hardcoded to `nick`.*
 *They also always use the `strvalue` fields for their data.*



### NickHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L909)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize handler.*







-------------------

## NickTemplateInvalid
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L835)]


 *Inappropriate argument value (of correct type).*











