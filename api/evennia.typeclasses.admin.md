
([evennia/typeclasses/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - [BaseModelAdmin](django.contrib.admin.options#basemodeladmin)
     - [ModelAdmin](django.contrib.admin.options#modeladmin)
       - _**[AttributeAdmin](evennia.typeclasses.admin#attributeadmin)**_
       - _**[TagAdmin](evennia.typeclasses.admin#tagadmin)**_
   - [TabularInline](django.contrib.admin.options#tabularinline)
     - _**[AttributeInline](evennia.typeclasses.admin#attributeinline)**_
     - _**[TagInline](evennia.typeclasses.admin#taginline)**_
   - [Model](django.db.models.base#model)
     - [Tag](evennia.typeclasses.tags#tag)
   - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
     - [Attribute](evennia.typeclasses.attributes#attribute)




## AttributeAdmin

([evennia/typeclasses/admin.py#L51](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L51))

Defines how to display the attributes






### AttributeAdmin.get_readonly_fields

```python
get_readonly_fields(self, request, obj=None)
```

([evennia/typeclasses/admin.py#L62](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L62))





## AttributeInline

([evennia/typeclasses/admin.py#L18](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L18))

Inline creation of player attributes






### AttributeInline.key

```python
key(self, instance=None)
```

([evennia/typeclasses/admin.py#L30](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L30))



### AttributeInline.strvalue

```python
strvalue(self, instance=None)
```

([evennia/typeclasses/admin.py#L45](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L45))



### AttributeInline.value

```python
value(self, instance=None)
```

([evennia/typeclasses/admin.py#L40](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L40))





## TagAdmin

([evennia/typeclasses/admin.py#L7](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L7))










## TagInline

([evennia/typeclasses/admin.py#L11](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L11))











