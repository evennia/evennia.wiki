[](Summarizes the use of Sessions.)

An Evennia *Session* represents one single connection a person establishes to the server. It is possible for a person to connect multiple times, for example using different clients in multiple windows. Each such connection is represented by a Session object. 

A Session object has its own [cmdset](Command Sets), usually the "Unloggedin" cmdset. This is what is used to show the login screen and to handle commands to create a new account (or [Player](Players) in Evennia lingo) read initial help and to log into the game with an existing account. 

A Session object can either be "logged in" or not. Logged in means that the user has authenticated. When this happens the Session is associated with a Player object (which is what holds account-centric stuff). The Player can then in turn puppet any number of Objects/Characters. The number of Sessions possible to connect to a given Player at the same time and how it works is given by the `MULTISESSION_MODE` setting:

* `MULTISESSION_MODE=0`: One Session per Player. When connecting with a new Session the old one is disconneted. This is the default mode and emulates many classic mud code bases.
* `MULTISESSION_MODE=1`: Many Sessions per Player, input from each Session is treated identically. This means that you could use any number of different clients to input something and all would see the same result back.
* `MULTISESSION_MODE=2`: Many Sessions per Player, one Character per Session. This is the multi-playing mode where each Session may, through one Player account, individually puppet its own Object/Character without affecting what happens in other Sessions. 
* `MULTISESSION_MODE=3`: Many Sessions per Player *and* Character. This is the full multi-puppeting mode, where multiple sessions may not only connect to the Player account but multiple sessions may also puppet a single Character at the same time. It is a multi-session version of `MULTISESSION_MODE=1`. This allows multiplaying of many Characters from any number of clients at once. 

## Returning data to the Session

When you use `msg()` to return data to a user, the object on which you call the `msg()` matters. Also the `MULTISESSION_MODE` matters, especially `MULTISESSION_MODE=2`. 

For example, if you use `Player.msg("Hello")` there is no way for Evennia to know which Session it should send the greeting to. So it will send it to all Sessions. If you want a specific Session you need to supply its session id (`sessid`) to the `msg` call. 

On the other hand, if you call the `msg()` message on a puppeted Object, like `Character.msg("Hello"), the Character already knows the sessid of the Session that controls it - it will cleverly auto-add this for you (you can specify a different sessid if you specifically want to send stuff to another Session). 

Finally, there is a wrapper for `msg()` on all Command classes: `Command.msg()`. This will transparently detect which Session was triggering the Command (if any) and redirects to that Session (this is most often what you want). If you are having trouble redirecting to a given Session, `Command.msg()` is often the safest bet.

You can get the `sessid` in many ways. 
* A Session stores the sessid in a property `sessid`.
* The Player's `sessions` property holds all Sessions connected to this Player.
* Puppeted Objects (normally Characters) has the persistent `sessid` property of the Session puppeting them.
* Commands store the `sessid` pointing back to the Session that triggered them (will be `None` if no Session is involved, like when a mob or Script triggers the command). 
 
## Customizing the Session object

When would one want to customize the Session object? Consider the following example: A Character creation system. You might decide to keep this on the out-of-character level which would mean that you create the Character at the end of some sort of menu choice. The actual char-create cmdset would then normally be put on the Player. This works fine as long as you are not `MULTISESSION_MODE=2`. If you are, replacing the Player cmdset will affect all your connected Sessions. In this case you want to instead put the Char-create cmdset on the Session level - then all other Sessions will keep working normally despite you creating a new character in one of them.

By default, the Session object gets the cmdset defined by `settings.CMDSET_UNLOGGEDIN` when the user first connects. Once the Session is authenticated it has *no* default sets. To add a "logged-in" cmdset to the Session, give the path to the cmdset class with `settings.CMDSET_SESSION`. This set will always be present as soon as the player logs in. 

To customize further you can completely override the Session with your own subclass. Such objects are not normal Typeclassed entities and it is usually not something you would need to do. If you do you need to change `settings.SERVER_SESSION_CLASS` to point to your custom Session. If you overload the Session, make sure to take heed of the [original](https://github.com/evennia/evennia/blob/master/src/server/serversession.py) and make your changes carefully.

## Server- and Portal Sessions

The "Sessions" we normally deal with are Server-level Sessions. In code they are of the class `ServerSession`. All ServerSession instances have a `PortalSession` to go with it. Whereas the ServerSession deals with game states, the PortalSession deal with details of the connection-protocol itself. The two are also acting as backups of critical data such as when the Server reboots. See [Portal and Server](Portal And Server) for more information.