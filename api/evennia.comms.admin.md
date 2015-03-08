
**Source:** [evennia/comms/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L0) | **[^up](evennia.comms)**

-------------------

No documentation was found for this module.

-------------------

**Module global variables**



-------------------

**Module functions**



-------------------

 **Module classes**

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

_(classes found in this module are **bold**)_

-------------------



-------------------

## ChannelAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L32)]







 - **declared_fieldsets**
 - **media**
 - **urls**



### ChannelAdmin.subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L45)]

```python
subscriptions(self, obj=None)
```


 > Helper method to get subs from a channel



-------------------

## ChannelAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L11)]







 - **declared_fieldsets**
 - **media**





-------------------

## ChannelTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L15)]







 - **declared_fieldsets**
 - **media**





-------------------

## MsgAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L19)]







 - **declared_fieldsets**
 - **media**
 - **urls**







