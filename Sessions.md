[](Summarizes the use of Sessions.)

an evennia *session* represents one single connection a person
establishes to the server. it is possible for a person to connect
multiple times, for example using different clients in multiple
windows. each such connection is represented by a session object. 

a session object has its own [cmdset](command sets), usually the
"unloggedin" cmdset. this is what is used to show the login screen and
to handle commands to create a new account (or [player](players) in
evennia lingo) read initial help and to log into the game with an
existing account. 

a session object can either be "logged in" or not. logged in means
that the user has authenticated. when this happens the session is
associated with a player object (which is what holds account-centric
stuff). the player can then in turn puppet any number of
objects/characters. 

## multisession mode

the number of sessions possible to connect to a given player at the
same time and how it works is given by the `multisession_mode`
setting:

* `multisession_mode=0`: one session per player. when connecting with a new session the old one is disconneted. this is the default mode and emulates many classic mud code bases.
* `multisession_mode=1`: many sessions per player, input from each session is treated identically. this means that you could use any number of different clients to input something and all would see the same result back.
* `multisession_mode=2`: many sessions per player, one character per session. this is the multi-playing mode where each session may, through one player account, individually puppet its own object/character without affecting what happens in other sessions. 
* `multisession_mode=3`: many sessions per player *and* character. this is the full multi-puppeting mode, where multiple sessions may not only connect to the player account but multiple sessions may also puppet a single character at the same time. it is a multi-session version of `multisession_mode=1`. this allows multiplaying of many characters from any number of clients at once. 

## returning data to the session

when you use `msg()` to return data to a user, the object on which you
call the `msg()` matters. also the `multisession_mode` matters,
especially if `multisession_mode` is greater than 1. 

for example, if you use `player.msg("hello")` there is no way for
evennia to know which session it should send the greeting to. so it
will send it to all sessions. if you want a specific session you need
to supply its session id (`sessid`) to the `msg` call. 

on the other hand, if you call the `msg()` message on a puppeted
object, like `character.msg("hello")`, the character already knows the
sessid of the session that controls it - it will cleverly auto-add
this for you (you can specify a different sessid if you specifically
want to send stuff to another session). 

finally, there is a wrapper for `msg()` on all command classes:
`command.msg()`. this will transparently detect which session was
triggering the command (if any) and redirects to that session (this is
most often what you want). if you are having trouble redirecting to a
given session, `command.msg()` is often the safest bet.

you can get the `sessid` in many ways. 
* a session stores the sessid in a property `sessid`.
* the player's `sessions` property holds all sessions connected to
    this player.
* puppeted objects (normally characters) has the persistent `sessid`
    property of the session puppeting them.
* commands store the `sessid` pointing back to the session that
    triggered them (will be `none` if no session is involved, like
    when a mob or script triggers the command). 
 
## customizing the session object

when would one want to customize the session object? consider the
following example: a character creation system. you might decide to
keep this on the out-of-character level which would mean that you
create the character at the end of some sort of menu choice. the
actual char-create cmdset would then normally be put on the player.
this works fine as long as you are not `multisession_mode=2`. if you
are, replacing the player cmdset will affect all your connected
sessions. in this case you want to instead put the char-create cmdset
on the session level - then all other sessions will keep working
normally despite you creating a new character in one of them.

by default, the session object gets the cmdset defined by
`settings.cmdset_unloggedin` when the user first connects. once the
session is authenticated it has *no* default sets. to add a
"logged-in" cmdset to the session, give the path to the cmdset class
with `settings.cmdset_session`. this set will always be present as
soon as the player logs in. 

to customize further you can completely override the session with your
own subclass. such objects are not normal typeclassed entities and it
is usually not something you would need to do. if you do you need to
change `settings.server_session_class` to point to your custom
session. if you overload the session, make sure to take heed of the
[original](https://github.com/evennia/evennia/blob/master/src/server/serversession.py)
and make your changes carefully.

## Portal and Server Sessions

*Note: This is considered an advanced topic. You don't need to know this on a first read-through.*

Evennia is split into two parts, the [Portal and the Server](Portal-And-Server). Each
side tracks its own Sessions, syncing them to each other. 

The "Session" we normally refer to is actually the `ServerSession`. Its
counter-part on the Portal side is the `PortalSession`. Whereas the
server sessions deal with game states, the portal session deals with
details of the connection-protocol itself. The two are also acting as
backups of critical data such as when the server reboots. 

New Player connections are listened for and handled by the Portal
using the [protocols](Session Protocols) it understands (such as
telnet, ssh, webclient etc). When a new connection is established, a
`PortalSession` is created on the Portal side. This session object
looks different depending on which protocol is used to connect, but
all still have a minimum set of attributes that are generic to all
sessions. 

These common properties are piped from the Portal, through the AMP
connection, to the Server, which is now informed a new connection
has been established.  On the Server side, a `ServerSession` object
is created to represent this. There is only one type of `ServerSession`;
It looks the same regardless of how the Player connects.

From now on, there is a one-to-one match between the `ServerSession` on
one side of the AMP connection and the `PortalSession` on the other.
Data arriving to the Portal Session is sent on to its mirror Server
session and vice versa.

During certain situations, the portal- and server-side sessions are
"synced" with each other:
- The Player closes their client, killing the Portal Session. The
    Portal syncs with the Server to make sure the corresponding Server
    Session is also deleted.
- The Player quits from inside the game, killing the Server Session.
    The Server then syncs with the Portal to make sure to close the
    Portal connection cleanly.
- The Server is rebooted/reset/shutdown - The Server Sessions are
    copied over ("saved") to the Portal side. When the Server comes
    back up, this data is returned by the Portal so the two are again
    in sync. This way a Player's login status and other
    connection-critical things can survive a server reboot (assuming
    the Portal is not stopped at the same time, obviously).

## Sessionhandlers

Both the Portal and Server each have a *sessionhandler* to manage the
connections. These handlers contain all methods for relaying data
across the AMP bridge. All types of Sessions hold a reference to their
respective Sessionhandler (the property is called `sessionhandler`) so
they can relay data. See [protocols](Session Protocols) for more info
on building new protocols.
