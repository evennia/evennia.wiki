
**Source:** [evennia/typeclasses/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L0) | **[^up](evennia.typeclasses)**

-------------------

*No documentation found for this module.*

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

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

-------------------

*No functions found.*

-------------------

## AttributeAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L51)]


 > Defines how to display the attributes


#### AttributeAdmin.declared_fieldsets
 


#### AttributeAdmin.media
 


#### AttributeAdmin.urls
 







### AttributeAdmin.get_readonly_fields
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L62)]

```python
get_readonly_fields(self, request, obj=None)
```






-------------------

## AttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L18)]


 > Inline creation of player attributes


#### AttributeInline.declared_fieldsets
 


#### AttributeInline.media
 







### AttributeInline.key
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L30)]

```python
key(self, instance)
```




### AttributeInline.strvalue
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L45)]

```python
strvalue(self, instance)
```




### AttributeInline.value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L40)]

```python
value(self, instance)
```






-------------------

## TagAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L7)]





#### TagAdmin.declared_fieldsets
 


#### TagAdmin.media
 


#### TagAdmin.urls
 









-------------------

## TagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L11)]





#### TagInline.declared_fieldsets
 


#### TagInline.media
 











