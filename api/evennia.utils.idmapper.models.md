
**Source:** [evennia/utils/idmapper/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L0) | **[^up](evennia.utils.idmapper)**

-------------------

> Django ID mapper
> 
> Modified for Evennia by making sure that no model references
> leave caching unexpectedly (no use of WeakRefs).
> 
> Also adds cache_size() for monitoring the size of the cache.

-------------------

**Module functions**

- [cache_size](evennia.utils.idmapper.models#cache_size)
- [conditional_flush](evennia.utils.idmapper.models#conditional_flush)
- [flush_cache](evennia.utils.idmapper.models#flush_cache)
- [flush_cached_instance](evennia.utils.idmapper.models#flush_cached_instance)
- [update_cached_instance](evennia.utils.idmapper.models#update_cached_instance)

-------------------

 **Module classes**

- UserDict
  - WeakValueDictionary
- object (_builtin_)
  - Model
    - _**[SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)**_
      - _**[WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)**_
- type (_builtin_)
  - ModelBase
    - _**[SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)**_
      - _**[WeakSharedMemoryModelBase](evennia.utils.idmapper.models#weaksharedmemorymodelbase)**_
- Manager
  - [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
- Exception
  - FieldError
  - ObjectDoesNotExist

_(classes found in this module are **bold**)_

-------------------

### cache_size

```python
cache_size(mb=True)
```
**Source:** [evennia/utils/idmapper/models.py#L515](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L515)

> Calculate statistics about the cache.
> 
> Note: we cannot get reliable memory statistics from the cache -
> whereas we could do getsizof each object in cache, the result is
> highly imprecise and for a large number of object the result is
> many times larger than the actual memory use of the entire server;
> Python is clearly reusing memory behind the scenes that we cannot
> catch in an easy way here.  Ideas are appreciated. /Griatch
> 
> Returns
>   total_num, {objclass:total_num, ...}


### conditional_flush

```python
conditional_flush(max_rmem, force=False)
```
**Source:** [evennia/utils/idmapper/models.py#L453](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L453)

> Flush the cache if the estimated memory usage exceeds max_rmem.
> 
> The flusher has a timeout to avoid flushing over and over
> in particular situations (this means that for some setups
> the memory usage will exceed the requirement and a server with
> more memory is probably required for the given game)
> 
> force - forces a flush, regardless of timeout.


### flush_cache

```python
flush_cache(**kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L402](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L402)

> Flush idmapper cache. When doing so the cache will
> look for a property _idmapper_cache_flush_safe on the
> class/subclass instance and only flush if this
> is True.
> 
> Uses a signal so we make sure to catch cascades.


### flush_cached_instance

```python
flush_cached_instance(sender, instance=None, **kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L431](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L431)

> Flush the idmapper cache only for a given instance


### update_cached_instance

```python
update_cached_instance(sender, instance=None, **kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L442](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L442)

> Re-cache the given instance in the idmapper cache



-------------------

## SharedMemoryModel

**Source:** [evennia/utils/idmapper/models.py#L193](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L193)

> Base class for idmapped objects. Inherit from this.





### SharedMemoryModel.cache_instance

```python
cache_instance(cls, instance, new=False)
```
**Source:** [evennia/utils/idmapper/models.py#L248](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L248)

> Method to store an instance in the cache.
> 
> #### Args:
>  - **instance** (Class instance):  the instance to cache
>  - **new** (bool, optional):  this is the first time this
>   instance is cached (i.e. this is not an update
>   operation).

### SharedMemoryModel.delete

```python
delete(self, *args, **kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L323](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L323)

> Delete the object, clearing cache

### SharedMemoryModel.flush_cached_instance

```python
flush_cached_instance(cls, instance, force=True)
```
**Source:** [evennia/utils/idmapper/models.py#L284](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L284)

> Method to flush an instance from the cache. The instance will
> always be flushed from the cache, since this is most likely
> called from delete(), and we want to make sure we don't cache
> dead objects.

### SharedMemoryModel.flush_from_cache

```python
flush_from_cache(self, force=False)
```
**Source:** [evennia/utils/idmapper/models.py#L311](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L311)

> Flush this instance from the instance cache. Use
> force to override recache_protection for the object.

### SharedMemoryModel.flush_instance_cache

```python
flush_instance_cache(cls, force=False)
```
**Source:** [evennia/utils/idmapper/models.py#L296](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L296)

> This will clean safe objects from the cache. Use force
> keyword to remove all objects, safe or not.

### SharedMemoryModel.get_all_cached_instances

```python
get_all_cached_instances(cls=None)
```
**Source:** [evennia/utils/idmapper/models.py#L270](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L270)

> return the objects so far cached by idmapper for this class.

### SharedMemoryModel.get_cached_instance

```python
get_cached_instance(cls, id=None)
```
**Source:** [evennia/utils/idmapper/models.py#L239](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L239)

> Method to retrieve a cached instance by pk value. Returns None when not found
> (which will always be the case when caching is disabled for this class). Please
> note that the lookup will be done even when instance caching is disabled.

### SharedMemoryModel.save

```python
save(self, *args, **kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L331](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L331)

> Central database save operation.
> 
> Arguments as per django documentation
> 
> Calls:
>   self.at_<fieldname>_postsave(new)
>   # this is a wrapper set by oobhandler:
>   self._oob_at_<fieldname>_postsave()

### SharedMemoryModel.set_recache_protection

```python
set_recache_protection(self, mode=True)
```
**Source:** [evennia/utils/idmapper/models.py#L319](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L319)

> set if this instance should be allowed to be recached.



-------------------

## SharedMemoryModelBase

**Source:** [evennia/utils/idmapper/models.py#L44](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L44)

> 







-------------------

## WeakSharedMemoryModel

**Source:** [evennia/utils/idmapper/models.py#L393](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L393)

> Uses a WeakValue dictionary for caching instead of a regular one





### WeakSharedMemoryModel.cache_instance

```python
cache_instance(cls, instance, new=False)
```
**Source:** [evennia/utils/idmapper/models.py#L248](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L248)

> Method to store an instance in the cache.
> 
> #### Args:
>  - **instance** (Class instance):  the instance to cache
>  - **new** (bool, optional):  this is the first time this
>   instance is cached (i.e. this is not an update
>   operation).

### WeakSharedMemoryModel.delete

```python
delete(self, *args, **kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L323](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L323)

> Delete the object, clearing cache

### WeakSharedMemoryModel.flush_cached_instance

```python
flush_cached_instance(cls, instance, force=True)
```
**Source:** [evennia/utils/idmapper/models.py#L284](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L284)

> Method to flush an instance from the cache. The instance will
> always be flushed from the cache, since this is most likely
> called from delete(), and we want to make sure we don't cache
> dead objects.

### WeakSharedMemoryModel.flush_from_cache

```python
flush_from_cache(self, force=False)
```
**Source:** [evennia/utils/idmapper/models.py#L311](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L311)

> Flush this instance from the instance cache. Use
> force to override recache_protection for the object.

### WeakSharedMemoryModel.flush_instance_cache

```python
flush_instance_cache(cls, force=False)
```
**Source:** [evennia/utils/idmapper/models.py#L296](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L296)

> This will clean safe objects from the cache. Use force
> keyword to remove all objects, safe or not.

### WeakSharedMemoryModel.get_all_cached_instances

```python
get_all_cached_instances(cls=None)
```
**Source:** [evennia/utils/idmapper/models.py#L270](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L270)

> return the objects so far cached by idmapper for this class.

### WeakSharedMemoryModel.get_cached_instance

```python
get_cached_instance(cls, id=None)
```
**Source:** [evennia/utils/idmapper/models.py#L239](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L239)

> Method to retrieve a cached instance by pk value. Returns None when not found
> (which will always be the case when caching is disabled for this class). Please
> note that the lookup will be done even when instance caching is disabled.

### WeakSharedMemoryModel.save

```python
save(self, *args, **kwargs)
```
**Source:** [evennia/utils/idmapper/models.py#L331](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L331)

> Central database save operation.
> 
> Arguments as per django documentation
> 
> Calls:
>   self.at_<fieldname>_postsave(new)
>   # this is a wrapper set by oobhandler:
>   self._oob_at_<fieldname>_postsave()

### WeakSharedMemoryModel.set_recache_protection

```python
set_recache_protection(self, mode=True)
```
**Source:** [evennia/utils/idmapper/models.py#L319](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L319)

> set if this instance should be allowed to be recached.



-------------------

## WeakSharedMemoryModelBase

**Source:** [evennia/utils/idmapper/models.py#L383](https://github.com/evennia/evennia/blob/master/evennia/utils/idmapper/models.py#L383)

> Uses a WeakValue dictionary for caching instead of a regular one









