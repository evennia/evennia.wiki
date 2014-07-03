Portal Sessions and Protocols
=============================

*Note: This is considered an advanced topic and is mostly of interest to
users planning to implement their own custom client protocol.*

A *Portal Session* is the basic data object representing an external
connection to the Evennia `Portal`_ – usually a human player running a
mud client of some kind. The way they connect - the language the
player’s client and Evennia use to talk to each other - is called the
connection *Protocol*. The most common such protocol for MUD:s is the
*Telnet* protocol. All Portal Sessions are stored and managed by the
Portal’s *sessionhandler*.

It’s technically sometimes hard to separate the concept of *Session*
from the concept of *Protocol* since both depend heavily on the other.

Adding custom Protocols
-----------------------

Evennia has a plugin-system that allows you to add new custom Protocols
without editing any files in ``src/``. To do this you need to add the
protocol as a new “service” to the application.

Take a look at for example ``src/server/portal.py``, notably the
sections towards the end of that file. These are where the various
in-built services like telnet, ssh, webclient etc are added to the
Portal (there is an equivalent but shorter list in
``src/server.server.py``.

To add a new service of your own (for example your own custom client
protocol) to e.g. the Portal, create a new module in
``game/gamesrc/conf/``. Let’s call it ``myproc_plugin.py``. We need to
tell the Server or Portal that they need to import this module. In
``game/settings.py``, add one of the following:

.. code:: python

        # add to the Server
        SERVER_SERVICES_PLUGIN_MODULES.append('game.gamesrc.conf.myproc_plugin')
        # or, if you want to add to the Portal
        PORTAL_SERVICES_PLUGIN_MODULES.append('game.gamesrc.conf.myproc_plugin') 

This module can contain whatever you need to define your protocol, but
it *must* contain a function ``start_plugin_services(app)``. This is
called by the Portal as part of its upstart. The function
``start_plugin_services`` must contain all startup code the server need.
The ``app`` argument is a reference to the Portal application itself so
the custom service can be added to it. The function should not return
anything.

This is how it can look:

.. code:: python

        # game/gamesrc/conf/myproc_plugin.py
        
        # here the new Portal Twisted protocol is defined
        class MyOwnFactory( ... ):
           [...]
        
        # some configs
        MYPROC_ENABLED = True # convenient off-flag to avoid having to edit settings all the time
        MY_PORT = 6666
        
        def start_plugin_services(portal):
            "This is called by the Portal during startup"
             if not MYPROC_ENABLED:
                 return 
             # output to list this with the other services at startup
             print "  myproc: %s" % MY_PORT
        
             # some setup (simple example)
             factory = MyOwnFactory()
             my_service = internet.TCPServer(MY_PORT, factory)
             # all Evennia services must be uniquely named
             my_service.setName("MyService")
             # add to the main portal application
             portal.services.addService(my_service)

Once the module is defined and targeted in settings, just reload the
server and your new protocol/services should start with the others.

Writing your own Protocol
-------------------------

Writing a stable communication protocol from scratch is not something
we’ll cover here, it’s no trivial task. The good news is that Twisted
offers implementations of many common protocols, ready for adapting.

Writing a protocol implementation in Twisted usually involves creating a
class inheriting from a suitable Twisted parent, then overloading the
methods that particular protocol requires so that it talks to Evennia.
Whenever a new connection is made via this protocol, an instance of this
class will be called. As various states change, specific-named methods
on the class will be called (what they are named depends on the Twisted
implementation).

A straight-forward protocol (like Telnet) is assumed to at least have
the following components (although the actual method names might vary):

-  ``connectionMade`` - called when a new connection is made. This must
   call ``self.init_session()`` with three arguments: an *identifier*
   for the protocol type (e.g. the string ‘telnet’ or ‘ssh’), the *IP
   address* of the client connecting, and a reference to the
   *sessionhandler*. The sessionhandler is by convention made available
   by storing it on the protocol’s *Factory* in
   ``src/server/portal.py``, see that file for examples. Doing it this
   way avoids many possible recursive import issues.
-  ``connectionLost`` - called when connection is dropped for whatever
   reason. This must call ``self.sessionhandler.disconnect(self)`` so
   the handler can make sure the disconnect is reported to the rest of
   the system.
-  ``getData`` - data arriving from the player to Evennia. This should
   apply whatever custom formatting this protocol needs, then relay the
   data to ``self.sessionhandler.data_in(self, msg, data)``.
-  ``sendLine`` - data from Server to Player. This is called by hook
   ``data_out()`` below.

See an example of this in `server/telnet.py`_.

These might not be as clear-cut in all protocols, but the principle is
there. These four basic components - however they are accessed - links
to the *Portal Session*, which is the actual common interface between
the different low-level protocols and Evennia.

Portal Sessions
---------------

A *Portal Session* is an Evennia-specific thing. It must be a class
inheriting from ``src.server.session.Session``. If you read the Telnet
example above, the Protocol and Session are infact sometimes
conveniently implemented in the same class through multiple inheritance.
At startup the Portal creates and adds the Portal Session to its
*sessionhandler*. While doing so, the session also gets assigned a
property ``sessionhandler`` that refers to that very handler. This is
important since the handler holds all methods relevant for sending and
receiving data to and from the Server.

Whereas we don’t know the method names of a Twisted Protocol (this can
vary from protocol to protocol), the Session has a strict naming scheme
that may not change; it is the glue that connects the Protocol to
Evennia (along with some other convenient features).

The Session class must implement the following method hooks (which must
be named exactly like this):

-  ``disconnect()`` - called when manually disconnecting. Must call the
   protocol-specific disconnect method (e.g. ``connectionLost`` above)
-  ``data_in(text=None **kwargs)`` - data from player to Evennia. This
   is usually just a wrapper for whatever input method the protocol
   actually uses but keeps the protocol consistent. It usually sends its
   data on to ``self.sessionhandler.data_in``.
-  ``data_out(text=None, **kwargs)`` - data from Evennia to player. This
   method should handle any protocol-specific processing before relaying
   data on to a send-method like ``self.sendLine()`` mentioned above.
   The optional keyword arguments can be used to relay options etc to
   the protocol. In the example of telnet the keywords are flags for how
   the text should be parsed for ANSI sequences. From inside Evennia,
   ``data_out`` is often called with the alias ``msg`` instead.

Assorted notes
==============

To take two examples, Evennia supports the *telnet* protocol as well as
*webclient*, a custom ajax protocol. You’ll find that whereas telnet is
a textbook example of a Twisted protocol as seen above, the ajax client
protocol looks quite different due to how it interacts with the
webserver through long-polling (comet) style requests. All the necessary
parts mentioned above are still there, but implemented in very different
ways.

.. _Portal: Portal-And-Server.html
.. _server/telnet.py: http://code.google.com/p/evennia/source/browse/trunk/src/server/telnet.py
