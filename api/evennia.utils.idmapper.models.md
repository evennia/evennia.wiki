
**Source:** [evennia/utils/idmapper/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L0) | **[^up](evennia.utils.idmapper)**

-------------------

Django ID mapper

Modified for Evennia by making sure that no model references
leave caching unexpectedly (no use of WeakRefs).

Also adds `cache_size()` for monitoring the size of the cache.

-------------------

**Module global variables**

- **LAST_FLUSH**
- **PROC_MODIFIED_COUNT**
- **AUTO_FLUSH_MIN_INTERVAL**

-------------------

**Module functions**

- [cache_size](evennia.utils.idmapper.models#cache_size)
- [conditional_flush](evennia.utils.idmapper.models#conditional_flush)
- [flush_cache](evennia.utils.idmapper.models#flush_cache)
- [flush_cached_instance](evennia.utils.idmapper.models#flush_cached_instance)
- [update_cached_instance](evennia.utils.idmapper.models#update_cached_instance)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- UserDict
  - WeakValueDictionary
- object (_builtin_)
  - Model
    - _**[SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)**_
      - _**[WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)**_
  - newobject
- type (_builtin_)
  - ModelBase
    - _**[SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)**_
      - _**[WeakSharedMemoryModelBase](evennia.utils.idmapper.models#weaksharedmemorymodelbase)**_
- Manager
  - [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
- Exception
  - FieldError
  - ObjectDoesNotExist

-------------------

### cache_size
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L572)]

```python
cache_size(mb=True)
```


 > Calculate statistics about the cache.

#### Note: we cannot get reliable memory statistics from the cache -
 > whereas we could do `getsizof` each object in cache, the result is
 > highly imprecise and for a large number of objects the result is
 > many times larger than the actual memory usage of the entire server;
 > Python is clearly reusing memory behind the scenes that we cannot
 > catch in an easy way here.  Ideas are appreciated. /Griatch

#### Returns:
  total_num, {objclass:total_num, ...}


### conditional_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L504)]

```python
conditional_flush(max_rmem, force=False)
```


 > Flush the cache if the estimated memory usage exceeds `max_rmem`.

 > The flusher has a timeout to avoid flushing over and over
 > in particular situations (this means that for some setups
 > the memory usage will exceed the requirement and a server with
 > more memory is probably required for the given game).

#### Args:
 - **max_rmem** (int):  memory-usage estimation-treshold after which
  cache is flushed.
 - **force** (bool, optional):  forces a flush, regardless of timeout.
  Defaults to `False`.


### flush_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L445)]

```python
flush_cache(**kwargs)
```


 > Flush idmapper cache. When doing so the cache will fire the
 > at_idmapper_flush hook to allow the object to optionally handle
 > its own flushing.

 > Uses a signal so we make sure to catch cascades.


### flush_cached_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L474)]

```python
flush_cached_instance(sender, instance, **kwargs)
```


 > Flush the idmapper cache only for a given instance.


### update_cached_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L488)]

```python
update_cached_instance(sender, instance, **kwargs)
```


 > Re-cache the given instance in the idmapper cache.



-------------------

## SharedMemoryModel
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L209)]


 > Base class for idmapped objects. Inherit from `this`.


#### SharedMemoryModel.pk
 



### SharedMemoryModel.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/base.py#L473)]

```python
__init__(self, *args, **kwargs)
```








### SharedMemoryModel.at_idmapper_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L337)]

```python
at_idmapper_flush(self)
```


 > This is called when the idmapper cache is flushed and
 > allows customized actions when this happens.

#### Returns:
 - **do_flush** (bool):  If True, flush this object as normal. If
  False, don't flush and expect this object to handle
  the flushing on its own.

### SharedMemoryModel.cache_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L262)]

```python
cache_instance(cls, instance, new=False)
```


 > Method to store an instance in the cache.

#### Args:
 - **instance** (Class instance):  the instance to cache.
 - **new** (bool, optional):  this is the first time this instance is
  cached (i.e. this is not an update operation like after a
  db save).

### SharedMemoryModel.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L360)]

```python
delete(self, *args, **kwargs)
```


 > Delete the object, clearing cache.

### SharedMemoryModel.flush_cached_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L309)]

```python
flush_cached_instance(cls, instance, force=True)
```


 > Method to flush an instance from the cache. The instance will
 > always be flushed from the cache, since this is most likely
 > called from delete(), and we want to make sure we don't cache
 > dead objects.

### SharedMemoryModel.flush_from_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L349)]

```python
flush_from_cache(self, force=False)
```


 > Flush this instance from the instance cache. Use
 > `force` to override the result of at_idmapper_flush() for the object.

### SharedMemoryModel.flush_instance_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L321)]

```python
flush_instance_cache(cls, force=False)
```


 > This will clean safe objects from the cache. Use `force`
 > keyword to remove all objects, safe or not.

### SharedMemoryModel.get_all_cached_instances
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L286)]

```python
get_all_cached_instances(cls)
```


 > Return the objects so far cached by idmapper for this class.

### SharedMemoryModel.get_cached_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L251)]

```python
get_cached_instance(cls, id)
```


 > Method to retrieve a cached instance by pk value. Returns None
 > when not found (which will always be the case when caching is
 > disabled for this class). Please note that the lookup will be
 > done even when instance caching is disabled.

### SharedMemoryModel.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L369)]

```python
save(self, *args, **kwargs)
```


 > Central database save operation.

#### Notes:
  Arguments as per Django documentation.
  Calls `self.at_<fieldname>_postsave(new)`
  (this is a wrapper set by oobhandler:
  self._oob_at_<fieldname>_postsave())



-------------------

## SharedMemoryModelBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L49)]












-------------------

## WeakSharedMemoryModel
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L436)]


 > Uses a WeakValue dictionary for caching instead of a regular one


#### WeakSharedMemoryModel.pk
 



### WeakSharedMemoryModel.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/base.py#L473)]

```python
__init__(self, *args, **kwargs)
```








### WeakSharedMemoryModel.at_idmapper_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L337)]

```python
at_idmapper_flush(self)
```


 > This is called when the idmapper cache is flushed and
 > allows customized actions when this happens.

#### Returns:
 - **do_flush** (bool):  If True, flush this object as normal. If
  False, don't flush and expect this object to handle
  the flushing on its own.

### WeakSharedMemoryModel.cache_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L262)]

```python
cache_instance(cls, instance, new=False)
```


 > Method to store an instance in the cache.

#### Args:
 - **instance** (Class instance):  the instance to cache.
 - **new** (bool, optional):  this is the first time this instance is
  cached (i.e. this is not an update operation like after a
  db save).

### WeakSharedMemoryModel.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L360)]

```python
delete(self, *args, **kwargs)
```


 > Delete the object, clearing cache.

### WeakSharedMemoryModel.flush_cached_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L309)]

```python
flush_cached_instance(cls, instance, force=True)
```


 > Method to flush an instance from the cache. The instance will
 > always be flushed from the cache, since this is most likely
 > called from delete(), and we want to make sure we don't cache
 > dead objects.

### WeakSharedMemoryModel.flush_from_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L349)]

```python
flush_from_cache(self, force=False)
```


 > Flush this instance from the instance cache. Use
 > `force` to override the result of at_idmapper_flush() for the object.

### WeakSharedMemoryModel.flush_instance_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L321)]

```python
flush_instance_cache(cls, force=False)
```


 > This will clean safe objects from the cache. Use `force`
 > keyword to remove all objects, safe or not.

### WeakSharedMemoryModel.get_all_cached_instances
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L286)]

```python
get_all_cached_instances(cls)
```


 > Return the objects so far cached by idmapper for this class.

### WeakSharedMemoryModel.get_cached_instance
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L251)]

```python
get_cached_instance(cls, id)
```


 > Method to retrieve a cached instance by pk value. Returns None
 > when not found (which will always be the case when caching is
 > disabled for this class). Please note that the lookup will be
 > done even when instance caching is disabled.

### WeakSharedMemoryModel.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L369)]

```python
save(self, *args, **kwargs)
```


 > Central database save operation.

#### Notes:
  Arguments as per Django documentation.
  Calls `self.at_<fieldname>_postsave(new)`
  (this is a wrapper set by oobhandler:
  self._oob_at_<fieldname>_postsave())



-------------------

## WeakSharedMemoryModelBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L426)]


 > Uses a WeakValue dictionary for caching instead of a regular one.











