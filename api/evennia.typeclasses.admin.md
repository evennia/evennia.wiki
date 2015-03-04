
**Source:** [evennia/typeclasses/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L0) | **[^up](evennia.typeclasses)**

-------------------

> 

-------------------

**Module functions**



-------------------

 **Module classes**

- BaseModelAdmin
  - ModelAdmin
    - _**[AttributeAdmin](evennia.typeclasses.admin#attributeadmin)**_
    - _**[TagAdmin](evennia.typeclasses.admin#tagadmin)**_
- TabularInline
  - _**[AttributeInline](evennia.typeclasses.admin#attributeinline)**_
  - _**[TagInline](evennia.typeclasses.admin#taginline)**_
- Model
  - [Tag](evennia.typeclasses.tags#tag)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Attribute](evennia.typeclasses.attributes#attribute)

_(classes found in this module are **bold**)_

-------------------



-------------------

## AttributeAdmin

**Source:** [evennia/typeclasses/admin.py#L51](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L51)

> Defines how to display the attributes





### AttributeAdmin.get_readonly_fields

```python
get_readonly_fields(self, request, obj=None)
```
**Source:** [evennia/typeclasses/admin.py#L62](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L62)

> 



-------------------

## AttributeInline

**Source:** [evennia/typeclasses/admin.py#L18](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L18)

> Inline creation of player attributes





### AttributeInline.key

```python
key(self, instance=None)
```
**Source:** [evennia/typeclasses/admin.py#L30](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L30)

> 

### AttributeInline.strvalue

```python
strvalue(self, instance=None)
```
**Source:** [evennia/typeclasses/admin.py#L45](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L45)

> 

### AttributeInline.value

```python
value(self, instance=None)
```
**Source:** [evennia/typeclasses/admin.py#L40](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L40)

> 



-------------------

## TagAdmin

**Source:** [evennia/typeclasses/admin.py#L7](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L7)

> 







-------------------

## TagInline

**Source:** [evennia/typeclasses/admin.py#L11](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L11)

> 









