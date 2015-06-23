
**Source:** [evennia/comms/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L0) | **[^up](evennia.comms)**

-------------------

This defines how Comm models are displayed in the web admin interface.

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L44)]


 > Defines display for Channel objects


#### ChannelAdmin.declared_fieldsets
 


#### ChannelAdmin.media
 


#### ChannelAdmin.urls
 







### ChannelAdmin.subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L61)]

```python
subscriptions(self, obj)
```


 > Helper method to get subs from a channel.

#### Args:
 - **obj** (Channel):  The channel to get subs from.



-------------------

## ChannelAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L11)]


 > Inline display of Channel Attribute - experimental


#### ChannelAttributeInline.declared_fieldsets
 


#### ChannelAttributeInline.media
 









-------------------

## ChannelTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L19)]


 > Inline display of Channel Tags - experimental


#### ChannelTagInline.declared_fieldsets
 


#### ChannelTagInline.media
 









-------------------

## MsgAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L27)]


 > Defines display for Msg objects


#### MsgAdmin.declared_fieldsets
 


#### MsgAdmin.media
 


#### MsgAdmin.urls
 











