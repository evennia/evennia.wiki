Custom Protocols
================

*Note: This is considered an advanced topic and is mostly of interest to
users planning to implement
their own custom client protocol.*

| A `PortalSession`_ is the basic data object representing an external
| connection to the Evennia `Portal`_ – usually a human player running a
  mud client
| of some kind. The way they connect (the language the player’s client
  and Evennia use to talk to
| each other) is called the connection *Protocol*. The most common such
  protocol for MUD:s is the
| *Telnet* protocol. All Portal Sessions are stored and managed by the
  Portal’s *sessionhandler*.

| It’s technically sometimes hard to separate the concept of
  *PortalSession* from the concept of
| *Protocol* since both depend heavily on the other.

Adding custom Protocols
-----------------------

Evennia has a plugin-system that add the protocol as a new “service” to
the application.

| Take a look at ``evennia/server/portal/portal.py``, notably the
  sections towards the end of that file.
| These are where the various in-built services like telnet, ssh,
  webclient etc are added to the
| Portal (there is an equivalent but shorter list in
  ``evennia/server/server.py``).

| To add a new service of your own (for example your own custom client
  protocol) to the Portal or
| Server, look at ``mygame/server/conf/server_services_plugins`` and
  ``portal_services_plugins``. By
| default Evennia will look into these modules to find plugins. If you
  wanted to have it look for more
| modules, you could do the following:

.. code:: python

        # add to the Server
        SERVER_SERVICES_PLUGIN_MODULES.append('server.conf.my_server_plugins')
        # or, if you want to add to the Portal
        PORTAL_SERVICES_PLUGIN_MODULES.append('server.conf.my_portal_plugins') 

| This module can contain whatever you need to define your protocol, but
  it *must* contain a function
| ``start_plugin_services(app)``. This is called by the Portal as part
  of its upstart. The function
| ``start_plugin_services`` must contain all startup code the server
  need. The ``app`` argument is a
| reference to the Portal/Server application itself so the custom
  service can be added to it. The
| function should not return anything.

This is how it looks:

.. code:: python

        # mygame/server/conf/portal_services_plugins.py
        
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

| Once the module is defined and targeted in settings, just reload the
  server and your new
| protocol/services should start with the others.

Writing your own Protocol
-------------------------

| Writing a stable communication protocol from scratch is not something
  we’ll cover here, it’s no
| trivial task. The good news is that Twisted offers implementations of
  many common protocols, ready
| for adapting.

| Writing a protocol implementation in Twisted usually involves creating
  a class inheriting from a
| suitable Twisted parent, then overloading the methods that particular
  protocol requires so that it
| talks to Evennia. Whenever a new connection is made via this protocol,
  an instance of this class
| will be called. As various states change, specific-named methods on
  the class will be called (what
| they are named depends on the Twisted implementation).

| A straight-forward protocol (like Telnet) is assumed to at least have
  the following components
| (although the actual method names might vary):

-  ``connectionMade`` - called when a new connection is made. This must
   call ``self.init_session()`` with three arguments: an *identifier*
   for the protocol type (e.g. the string ‘telnet’ or ‘ssh’), the *IP
   address* of the client connecting, and a reference to the
   *sessionhandler*. The sessionhandler is by convention made available
   by storing it on the protocol’s *Factory* in
   ``evennia/server/portal/portal.py``, see that file for examples.
   Doing it this way avoids many possible recursive import issues.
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

| These might not be as clear-cut in all protocols, but the principle is
  there. These four basic
| components - however they are accessed - links to the *Portal
  Session*, which is the actual common
| interface between the different low-level protocols and Evennia.

Writing your own PortalSessions
-------------------------------

| A *PortalSession* is an Evennia-specific thing. It must be a class
  inheriting from
| ``evennia.server.session.Session``. If you read the Telnet example
  above, the Protocol and Session are
| infact sometimes conveniently implemented in the same class through
  multiple inheritance. At startup
| the Portal creates and adds the Portal Session to its
  *sessionhandler*. While doing so, the session
| also gets assigned a property ``sessionhandler`` that refers to that
  very handler. This is important
| since the handler holds all methods relevant for sending and receiving
  data to and from the Server.

| Whereas we don’t know the method names of a Twisted Protocol (this can
  vary from protocol to
| protocol), the Session has a strict naming scheme that may not change;
  it is the glue that connects
| the Protocol to Evennia (along with some other convenient features).

The Session class must implement the following method hooks (which must
be named exactly like this):

-  ``disconnect()`` - called when manually disconnecting. Must call the
   protocol-specific disconnect
   method (e.g. ``connectionLost`` above)
-  ``data_in(text=None **kwargs)`` - data from player to Evennia. This
   is usually just a wrapper for
   whatever input method the protocol actually uses but keeps the
   protocol consistent. It usually
   sends its data on to ``self.sessionhandler.data_in``.
-  ``send_<outcommandname>(*args, **kwargs)`` - these function represent
   the last server-side part of
   the `outgoing message path`_. The sessionhandler will match
   the outputcommand to a method named ``send_<outcommandname>`` and
   pass in its arguments and keywords.
   A special keyword is ``options`` which is reserved for passing along
   special instructions to this
   method, like “raw” or “noparse”. The methods are expected to convert
   this command into something
   that makes sense for the connected client. To take the example of the
   telnet session, its
   ``send_text`` method will parse the single string argument for ANSI
   codes etc, then use
   ``self.sendLine`` to pass the text to the client.
-  ``send_default(cmdname, *args, **kwargs)`` - this function will be
   called when no specific ``send_*``
   method was found for a given outcommand. It can often be used to pass
   on instructions the client
   is expected to handle without the server needing to know or pre-parse
   the details.

Assorted notes
--------------

| To take two examples, Evennia supports the *telnet* protocol as well
  as *webclient*, via ajax or
| websockets. You’ll find that whereas telnet is a textbook example of a
  Twisted protocol as seen
| above, the ajax protocol looks quite different due to how it interacts
  with the webserver through
| long-polling (comet) style requests. All the necessary parts mentioned
  above are still there, but
| implemented in very different ways.

.. _PortalSession: Portal-and-Server-Sessions
.. _Portal: Portal-And-Server.html
.. _server/telnet.py: https://github.com/evennia/evennia/blob/master/evennia/server/portal/telnet.py
.. _outgoing message path: Messagepath#the-outgoing-message-path
