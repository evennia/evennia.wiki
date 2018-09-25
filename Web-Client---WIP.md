# **THIS IS A WORK IN PROGRESS**

# **Web client**

Evennia comes with a MUD client accessible from a normal web browser. During development you can try it at `http://localhost:4001/webclient`. The client consists of several parts, all under `evennia/web/webclient/`:

`templates/webclient/webclient.html` and `templates/webclient/base.html` are the very simplistic django html templates describing the webclient layout.

`static/webclient/js/evennia.js` is the main evennia javascript library. This handles all communication between Evennia and the client over websockets and via AJAX/COMET if the browser can't handle websockets. It will make the Evennia object available to the javascript namespace, which offers methods for sending and receiving data to/from the server transparently. This is intended to be used also if swapping out the gui front end.

`static/webclient/js/webclient_gui.js` is the default plugin manager. It adds the `plugins` and `plugin_manager` objects to the javascript namespace, coordinates the GUI operations between the various plugins, and uses the Evennia object library for all in/out.

`static/webclient/js/plugins` provides a default set of plugins that implement a "telnet-like" interface.

`static/webclient/css/webclient.css` is the CSS file for the client; it also defines things like how to display ANSI/Xterm256 colors etc.

The server-side webclient protocols are found in `evennia/server/portal/webclient.py` and `webclient_ajax.py` for the two types of connections. You can't (and should not need to) modify these.

## Customizing the web client

Like was the case for the website, you override the webclient from your game directory. You need to add/modify a file in the matching directory location within one of the _overrides directories.

Example: To change the utilized plugin list, you need to override base.html by copying
`evennia/web/webclient/templates/webclient/base.html` to `mygame/web/template_overrides/webclient/base.html` and  editing it to add your new plugin.

# Evennia Web Client API (from evennia.js)
* `Evennia.init( opts )`
* `Evennia.connect()`
* `Evennia.isConnected()`
* `Evennia.msg( cmdname, args, kwargs, callback )`
* `Evennia.emit( cmdname, args, kwargs )`
* `log()`

# Plugin Manager API (from webclient_gui.js)
* `options` Object
* `plugins` Object
* `plugin_handler` Object
  * `plugin_handler.add("name", plugin)`
  * `plugin_handler.onSend(string)`
  * `plugin_handler.onSilence()`

# Plugin callbacks API
* `init()`
* `onKeydown(event)`
* `onBeforeUnload()`
* `onLoggedIn(args, kwargs)`
* `onGotOptions(args, kwargs)`
* `onText(args, kwargs)`
* `onPrompt(args, kwargs)`
* `onDefault(cmdname, args, kwargs)`
* `onConnectionClose(args, kwargs)`

# Default Plugins (plugins/*.js)
* default_in.js
* default_out.js
* default_unload.js
* history.js
* notifications.js
* oob.js
* options.js
* popups.js
* splithandler.js


# Writing your own Plugins