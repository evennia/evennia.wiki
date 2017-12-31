
**Source:** [evennia/utils/picklefield.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L0) | **[^up](evennia.utils)**

-------------------

Pickle field implementation for Django.

Modified for Evennia by Griatch.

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

- object (_builtin_)
  - newobject
    - _**[_ObjectWrapper](evennia.utils.picklefield#_objectwrapper)**_
- str (_builtin_)
  - _**[PickledObject](evennia.utils.picklefield#pickledobject)**_
- Field
  - _**[PickledObjectField](evennia.utils.picklefield#pickledobjectfield)**_
- Field
  - CharField
    - _**[PickledFormField](evennia.utils.picklefield#pickledformfield)**_
- Widget
  - Textarea
    - _**[PickledWidget](evennia.utils.picklefield#pickledwidget)**_
- Exception
  - ValidationError

-------------------

### dbsafe_decode
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L113)]

```python
dbsafe_decode(value, compress_object=False)
```





### dbsafe_encode
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L99)]

```python
dbsafe_encode(value, compress_object=False, pickle_protocol=2)
```





### wrap_conflictual_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L93)]

```python
wrap_conflictual_object(obj)
```






-------------------

## PickledFormField
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L143)]






### PickledFormField.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L153)]

```python
__init__(self, *args, **kwargs)
```








### PickledFormField.clean
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L158)]

```python
clean(self, value)
```






-------------------

## PickledObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L64)]


 > A subclass of string so it can be told whether a string is a pickled
 > object or not (if the object is an instance of this class then it must
 > [well, should] be a pickled one).

 > Only really useful for passing pre-encoded values to ``default``
 > with ``dbsafe_encode``, not that doing so is necessary. If you
 > remove PickledObject and its references, you won't be able to pass
 > in pre-encoded values anymore, but you can always just pass in the
 > python objects themselves.









-------------------

## PickledObjectField
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L175)]


 > A field that will accept *any* python object and store it in the
 > database. PickledObjectField will optionally compress its values if
 > declared with the keyword argument ``compress=True``.

 > Does not actually encode and compress ``None`` objects (although you
 > can still do lookups using None). This way, it is still possible to
 > use the ``isnull`` lookup type correctly.


#### PickledObjectField.description
 


#### PickledObjectField.flatchoices
 
 > Flattened version of choices tuple.

#### PickledObjectField.rel
 


#### PickledObjectField.unique
 



### PickledObjectField.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L186)]

```python
__init__(self, *args, **kwargs)
```








### PickledObjectField.formfield
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L234)]

```python
formfield(self, **kwargs)
```




### PickledObjectField.from_db_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L211)]

```python
from_db_value(self, value, *args)
```


 > B64decode and unpickle the object, optionally decompressing it.

 > If an error is raised in de-pickling and we're sure the value is
 > a definite pickle, the error is allowed to propagate. If we
 > aren't sure if the value is a pickle or not, then we catch the
 > error and return the original value instead.

### PickledObjectField.get_db_prep_lookup
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L269)]

```python
get_db_prep_lookup(self, lookup_type, value, connection=None, \
    prepared=False)
```




### PickledObjectField.get_db_prep_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L241)]

```python
get_db_prep_value(self, value, connection=None, prepared=False)
```


 > Pickle and b64encode the object, optionally compressing it.

 > The pickling protocol is specified explicitly (by default 2),
 > rather than as -1 or HIGHEST_PROTOCOL, because we don't want the
 > protocol to change over time. If it did, ``exact`` and ``in``
 > lookups would likely fail, since pickle would now be generating
 > a different string.

### PickledObjectField.get_default
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L191)]

```python
get_default(self)
```


 > Returns the default value for this field.

 > The default implementation on models.Field calls force_unicode
 > on the default, which means you can't set arbitrary Python
 > objects as the default. To fix this, we just return the value
 > without calling force_unicode on it. Note that if you set a
 > callable as a default, the field will still call it. It will
 > *not* try to pickle and encode it.

### PickledObjectField.get_internal_type
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L266)]

```python
get_internal_type(self)
```




### PickledObjectField.pre_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L237)]

```python
pre_save(self, model_instance, add)
```




### PickledObjectField.value_to_string
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L262)]

```python
value_to_string(self, obj)
```






-------------------

## PickledWidget
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L121)]





#### PickledWidget.is_hidden
 


#### PickledWidget.media
 



### PickledWidget.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/forms/widgets.py#L449)]

```python
__init__(self, attrs=None)
```








### PickledWidget.render
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L122)]

```python
render(self, name, value, attrs=None)
```


 > Display of the PickledField in django admin





