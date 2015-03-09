
**Source:** [evennia/comms/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L0) | **[^up](evennia.comms)**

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

- ModelAdmin
  - _**[ChannelAdmin](evennia.comms.admin#channeladmin)**_
  - _**[MsgAdmin](evennia.comms.admin#msgadmin)**_
- TabularInline
  - [AttributeInline](evennia.typeclasses.admin#attributeinline)
    - _**[ChannelAttributeInline](evennia.comms.admin#channelattributeinline)**_
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[ChannelTagInline](evennia.comms.admin#channeltaginline)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)

-------------------

*No functions found.*

-------------------

## ChannelAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L32)]





#### ChannelAdmin.declared_fieldsets
 


#### ChannelAdmin.media
 


#### ChannelAdmin.urls
 







### ChannelAdmin.subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L45)]

```python
subscriptions(self, obj)
```


 > Helper method to get subs from a channel



-------------------

## ChannelAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L11)]





#### ChannelAttributeInline.declared_fieldsets
 


#### ChannelAttributeInline.media
 









-------------------

## ChannelTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L15)]





#### ChannelTagInline.declared_fieldsets
 


#### ChannelTagInline.media
 









-------------------

## MsgAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L19)]





#### MsgAdmin.declared_fieldsets
 


#### MsgAdmin.media
 


#### MsgAdmin.urls
 











