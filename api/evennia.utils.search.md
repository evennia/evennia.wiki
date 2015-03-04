
([evennia/utils/search.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - [AbstractUser](django.contrib.auth.models#abstractuser)
     - [PlayerDB](evennia.players.models#playerdb)
   - [Model](django.db.models.base#model)
     - [ContentType](django.contrib.contenttypes.models#contenttype)
     - [Tag](evennia.typeclasses.tags#tag)
   - [TypedObject](evennia.typeclasses.models#typedobject)
     - [ChannelDB](evennia.comms.models#channeldb)
     - [ObjectDB](evennia.objects.models#objectdb)
     - [PlayerDB](evennia.players.models#playerdb)
     - [ScriptDB](evennia.scripts.models#scriptdb)
   - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
     - [Msg](evennia.comms.models#msg)
     - [HelpEntry](evennia.help.models#helpentry)

This is a convenient container gathering all the main
search methods for the various database tables.

It is intended to be used e.g. as

> from evennia.utils import search
> match = search.objects(...)

Note that this is not intended to be a complete listing of all search
methods! You need to refer to the respective manager to get all
possible search methods. To get to the managers from your code, import
the database model and call its 'objects' property.

Also remember that all commands in this file return lists (also if
there is only one match) unless noted otherwise.

Example: To reach the search method 'get_object_with_player'
  in evennia/objects/managers.py:

> from evennia.objects.models import ObjectDB
> match = Object.objects.get_object_with_player(...)



