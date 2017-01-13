*Page under development - not yet finished.*

Evennia allows users to connect to it via several different client types, all of which can connect and co-exist simultaneously. This page summarizes the various client APIs. 

## Websocket / JSON

Evennia's native client API is using [websockets](https://en.wikipedia.org/wiki/WebSocket) to transmit [JSON](https://en.wikipedia.org/wiki/JSON)-structured data from Evennia to the client. The port used for websocket communication is defined by `settings.WEBSOCKET_CLIENT_PORT` and defaults to `8001`. 

> Note: Evennia implements a client-side javascript library  [evennia/web/webclient/static/js/evennia.js][evenniajslib]. This has no game or gui-specific parts and just focuses on correctly handling all JSON communication with Evennia, making all messages available as named javascript events you can attach callbacks to. The [evennia_gui.js][evenniajsgui] in the same location is the default client gui. If you want to make your own webclient implementation you should usually not need to bother with JSON parsing and *only* replace the gui part, letting `evennia.js` handle the details. The information in this section is if you want to send/receive direct JSON data from some application, bypassing also the `evennia.js` library.

The JSON data Evennia sends and receives are always a JSON array on this form: 

     ["cmdname", [arg, arg2,...], {key:val, key: val}]

That is, the name string of the command instruction to send, followed by an array of arguments and a JSON object for its keyword arguments. All parts must be sent, even if they are empty. Ingoing data will be converted to a Python function call and handled by an Evennia [Input function](Inputfunc) while outgoing data is expected to be parsed and understood by the client receiver (usually `evennia.js`). All traditional telnet-command line text input/output is covered by the "text" input command.

Examples: 

    ["text", ["look here"], {}]        # - client in
    ["text", ["You see a ..."], {}]    # - server return
    # show an image in the client (if the client supports it)
    ["showimage", ["http://myimage/img.jpg"], {"caption": "My image."}]
    # Update a status bar (if the client supports it)
    ["statusbar", [], {"health": 19, "stamina": 14, "mana": 12}] 


## Telnet/TelnetSSL / GMCP

## Telnet/TelnetSSL / MSDP

## SSH 

The SSH port, available if `settings.SSH_ENABLED` is `True` and defaulting to port `8022`, offers encrypted communication from an SSH client. It also requires the setup of the correct SSH credentials. Since there are no known MUD-specific SSH clients, SSH communication is limited to text only



[evenniajslib]: https://github.com/evennia/evennia/blob/master/evennia/web/webclient/static/webclient/js/evennia.js
[evenniajsgui]: https://github.com/evennia/evennia/blob/master/evennia/web/webclient/static/webclient/js/evennia_gui.js