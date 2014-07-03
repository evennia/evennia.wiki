OOB
===

*This page describes out-of-band communication. It is not complete yet.*

*Out-of-band communication* (OOB) is data being sent to and fro the
player’s client and the server on the protocol level, often due to the
request of the player’s client software rather than any sort of active
input by the player.

OOB can be used for many different things. A classic example is the
client being informed by the server that a health value has dropped and
can thus make sure to update a graphical health bar. The server can also
send different texts via different OOB calls to allow the client to
display things in different windows. The server could also tell the
client to play music or display an image. Conversely the client could
also request special information from the server via some other means
than entering a game command (like when pressing a button). With OOB the
game experience can be expanded considerably beyond the normal text
terminal input.

There are two main types of OOB calls:

-  Data requested by the client to which the server responds
   immediately. This could for example be data that should go into a
   window that the client just opened up.
-  Data the server sends to the client to keep it up-to-date. A common
   example of this is something like a graphical health bar - *whenever*
   the character’s health status changes the server sends this data to
   the client so it can update the bar graphic. This sending could also
   be done on a timer, for example updating a weather map regularly.

To communicate to the client, there are a range of protocols available
for MUDs, supported by different clients, such as MSDP and GMCP. They
basically implements custom telnet negotiation sequences and goes into a
custom Evennia Portal protocol so Evennia can understand it.

*To be continued …*
