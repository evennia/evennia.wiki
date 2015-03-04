
**Source:** [evennia/utils/picklefield.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L0) | **[^up](evennia.utils)**

-------------------

> Pickle field implementation for Django.
> 
> Modified for Evennia by Griatch.

-------------------

**Module functions**

- [dbsafe_decode](evennia.utils.picklefield#dbsafe_decode)
- [dbsafe_encode](evennia.utils.picklefield#dbsafe_encode)
- [wrap_conflictual_object](evennia.utils.picklefield#wrap_conflictual_object)

-------------------

 **Module classes**

- object (_builtin_)
  - _**[_ObjectWrapper](evennia.utils.picklefield#_objectwrapper)**_
- str (_builtin_)
  - _**[PickledObject](evennia.utils.picklefield#pickledobject)**_
- NewBase
  - _**[PickledObjectField](evennia.utils.picklefield#pickledobjectfield)**_
- Field
  - CharField
    - _**[PickledFormField](evennia.utils.picklefield#pickledformfield)**_
- Widget
  - Textarea
    - _**[PickledWidget](evennia.utils.picklefield#pickledwidget)**_
- Exception
  - ValidationError

_(classes found in this module are **bold**)_

-------------------

### dbsafe_decode

```python
dbsafe_decode(value, compress_object=False)
```
**Source:** [evennia/utils/picklefield.py#L110](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L110)

> 


### dbsafe_encode

```python
dbsafe_encode(value, compress_object=False, pickle_protocol=2)
```
**Source:** [evennia/utils/picklefield.py#L96](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L96)

> 


### wrap_conflictual_object

```python
wrap_conflictual_object(obj=None)
```
**Source:** [evennia/utils/picklefield.py#L90](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L90)

> 



-------------------

## PickledFormField

**Source:** [evennia/utils/picklefield.py#L145](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L145)

> 

### `__init__`

```python
__init__(self, *args, **kwargs)
```
**Source:** [evennia/utils/picklefield.py#L155](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L155)

> 





### PickledFormField.clean

```python
clean(self, value=None)
```
**Source:** [evennia/utils/picklefield.py#L160](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L160)

> 



-------------------

## PickledObject

**Source:** [evennia/utils/picklefield.py#L61](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L61)

> A subclass of string so it can be told whether a string is a pickled
> object or not (if the object is an instance of this class then it must
> [well, should] be a pickled one).
> 
> Only really useful for passing pre-encoded values to ``default``
> with ``dbsafe_encode``, not that doing so is necessary. If you
> remove PickledObject and its references, you won't be able to pass
> in pre-encoded values anymore, but you can always just pass in the
> python objects themselves.







-------------------

## PickledObjectField

**Source:** [evennia/utils/picklefield.py#L170](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L170)

> A field that will accept *any* python object and store it in the
> database. PickledObjectField will optionally compress its values if
> declared with the keyword argument ``compress=True``.
> 
> Does not actually encode and compress ``None`` objects (although you
> can still do lookups using None). This way, it is still possible to
> use the ``isnull`` lookup type correctly.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
**Source:** [evennia/utils/picklefield.py#L182](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L182)

> 





### PickledObjectField.formfield

```python
formfield(self, **kwargs)
```
**Source:** [evennia/utils/picklefield.py#L229](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L229)

> 

### PickledObjectField.get_db_prep_lookup

```python
get_db_prep_lookup(self, lookup_type, value, connection=None, prepared=False)
```
**Source:** [evennia/utils/picklefield.py#L264](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L264)

> 

### PickledObjectField.get_db_prep_value

```python
get_db_prep_value(self, value, connection=None, prepared=False)
```
**Source:** [evennia/utils/picklefield.py#L236](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L236)

> Pickle and b64encode the object, optionally compressing it.
> 
> The pickling protocol is specified explicitly (by default 2),
> rather than as -1 or HIGHEST_PROTOCOL, because we don't want the
> protocol to change over time. If it did, ``exact`` and ``in``
> lookups would likely fail, since pickle would now be generating
> a different string.

### PickledObjectField.get_default

```python
get_default(self)
```
**Source:** [evennia/utils/picklefield.py#L187](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L187)

> Returns the default value for this field.
> 
> The default implementation on models.Field calls force_unicode
> on the default, which means you can't set arbitrary Python
> objects as the default. To fix this, we just return the value
> without calling force_unicode on it. Note that if you set a
> callable as a default, the field will still call it. It will
> *not* try to pickle and encode it.

### PickledObjectField.get_internal_type

```python
get_internal_type(self)
```
**Source:** [evennia/utils/picklefield.py#L261](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L261)

> 

### PickledObjectField.pre_save

```python
pre_save(self, model_instance, add=None)
```
**Source:** [evennia/utils/picklefield.py#L232](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L232)

> 

### PickledObjectField.to_python

```python
to_python(self, value=None)
```
**Source:** [evennia/utils/picklefield.py#L206](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L206)

> B64decode and unpickle the object, optionally decompressing it.
> 
> If an error is raised in de-pickling and we're sure the value is
> a definite pickle, the error is allowed to propagate. If we
> aren't sure if the value is a pickle or not, then we catch the
> error and return the original value instead.

### PickledObjectField.value_to_string

```python
value_to_string(self, obj=None)
```
**Source:** [evennia/utils/picklefield.py#L257](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L257)

> 



-------------------

## PickledWidget

**Source:** [evennia/utils/picklefield.py#L131](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L131)

> 





### PickledWidget.render

```python
render(self, name, value, attrs=None)
```
**Source:** [evennia/utils/picklefield.py#L132](https://github.com/evennia/evennia/blob/master/evennia/utils/picklefield.py#L132)

> 





