
**Source:** [evennia/typeclasses/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L0) | **[^up](evennia.typeclasses)**

-------------------

No documentation was found for this module.

-------------------

**Module global variables**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L51)]


 > Defines how to display the attributes




 - **declared_fieldsets**
 - **media**
 - **urls**



### AttributeAdmin.get_readonly_fields
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L62)]

```python
get_readonly_fields(self, request, obj=None)
```






-------------------

## AttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L18)]


 > Inline creation of player attributes




 - **declared_fieldsets**
 - **media**



### AttributeInline.key
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L30)]

```python
key(self, instance=None)
```




### AttributeInline.strvalue
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L45)]

```python
strvalue(self, instance=None)
```




### AttributeInline.value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L40)]

```python
value(self, instance=None)
```






-------------------

## TagAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L7)]







 - **declared_fieldsets**
 - **media**
 - **urls**





-------------------

## TagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L11)]







 - **declared_fieldsets**
 - **media**







