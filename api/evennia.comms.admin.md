
([evennia/comms/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - [ModelAdmin](django.contrib.admin.options#modeladmin)
     - _**[ChannelAdmin](evennia.comms.admin#channeladmin)**_
     - _**[MsgAdmin](evennia.comms.admin#msgadmin)**_
   - [TabularInline](django.contrib.admin.options#tabularinline)
     - [AttributeInline](evennia.typeclasses.admin#attributeinline)
       - _**[ChannelAttributeInline](evennia.comms.admin#channelattributeinline)**_
     - [TagInline](evennia.typeclasses.admin#taginline)
       - _**[ChannelTagInline](evennia.comms.admin#channeltaginline)**_
   - [TypedObject](evennia.typeclasses.models#typedobject)
     - [ChannelDB](evennia.comms.models#channeldb)




## ChannelAdmin

([evennia/comms/admin.py#L32](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L32))








### ChannelAdmin.subscriptions

```python
subscriptions(self, obj=None)
```

([evennia/comms/admin.py#L45](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L45))

Helper method to get subs from a channel



## ChannelAttributeInline

([evennia/comms/admin.py#L11](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L11))










## ChannelTagInline

([evennia/comms/admin.py#L15](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L15))










## MsgAdmin

([evennia/comms/admin.py#L19](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L19))











