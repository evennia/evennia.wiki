
**Source:** [evennia/utils/picklefield.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L0) | **[^up](evennia.utils)**

-------------------

Pickle field implementation for Django.

Modified for Evennia by Griatch and the Evennia community.

-------------------

**Module global variables**

- **DEFAULT_PROTOCOL**

-------------------

**Module functions**

- [dbsafe_decode](evennia.utils.picklefield#dbsafe_decode)
- [dbsafe_encode](evennia.utils.picklefield#dbsafe_encode)
- [wrap_conflictual_object](evennia.utils.picklefield#wrap_conflictual_object)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - ValidationError
- object
  - _**[_ObjectWrapper](evennia.utils.picklefield#_objectwrapper)**_
- str
  - _**[PickledObject](evennia.utils.picklefield#pickledobject)**_
- date
  - datetime
- Field
  - _**[PickledObjectField](evennia.utils.picklefield#pickledobjectfield)**_
- Field
  - CharField
    - _**[PickledFormField](evennia.utils.picklefield#pickledformfield)**_
- Widget
  - Textarea
    - _**[PickledWidget](evennia.utils.picklefield#pickledwidget)**_

-------------------

### dbsafe_decode
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L101)]

```python
dbsafe_decode(value, compress_object=False)
```





### dbsafe_encode
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L87)]

```python
dbsafe_encode(value, compress_object=False, pickle_protocol=4)
```





### wrap_conflictual_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L81)]

```python
wrap_conflictual_object(obj)
```






-------------------

## PickledFormField
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L144)]


 *This represents one input field for the form.*



### PickledFormField.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L159)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## PickledObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L52)]


 *A subclass of string so it can be told whether a string is a pickled*
 *object or not (if the object is an instance of this class then it must*
 *[well, should] be a pickled one).*

 *Only really useful for passing pre-encoded values to ``default``*
 *with ``dbsafe_encode``, not that doing so is necessary. If you*
 *remove PickledObject and its references, you won't be able to pass*
 *in pre-encoded values anymore, but you can always just pass in the*
 *python objects themselves.*









-------------------

## PickledObjectField
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L189)]


 *A field that will accept *any* python object and store it in the*
 *database. PickledObjectField will optionally compress its values if*
 *declared with the keyword argument ``compress=True``.*

 *Does not actually encode and compress ``None`` objects (although you*
 *can still do lookups using None). This way, it is still possible to*
 *use the ``isnull`` lookup type correctly.*


#### PickledObjectField.db_tablespace
 


#### PickledObjectField.description
 


#### PickledObjectField.flatchoices
 
 *Flattened version of choices tuple.*

#### PickledObjectField.unique
 



### PickledObjectField.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L200)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## PickledWidget
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L109)]


 *This is responsible for outputting HTML representing a given field.*


#### PickledWidget.is_hidden
 


#### PickledWidget.media
 



### PickledWidget.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/widgets.py#L455)]

```python
__init__(self, attrs=None)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









