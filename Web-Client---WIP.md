# *THIS IS A WORK IN PROGRESS*

## Web client
Evennia comes with a MUD client accessible from a normal web browser. During development you can try it at `http://localhost:4001/webclient`. The client consists of several parts, all under `evennia/web/webclient/`:

`templates/webclient/webclient.html` and `templates/base.html` are the very simplistic django html templates describing the webclient layout. --The base.html acts as a header that sets up all the basic stuff the client needs, so one only needs to modify the much cleaner webclient.html--.

static/webclient/evennia.js is the main evennia javascript library. This handles all communication between Evennia and the client over websockets and via AJAX/COMET if the browser can't handle websockets. It will make the Evennia object available to the javascript namespace, which offers methods for sending and receiving data to/from the server transparently. This is intended to be used also if swapping out the gui front end.

static/webclient/js/evennia.js is the default GUI of the webclient. This handles the input line, the send button and sends text to the right DOM elements in the html file. It makes use of the evennia.js library for all in/out and implements a "telnet-like" interface.

static/webclient/css/webclient.css is the CSS file for the client; it also defines things like how to display ANSI/Xterm256 colors etc.

The server-side webclient protocols are found in evennia/server/portal/webclient.py and webclient_ajax.py for the two types of connections. You can't (and should not need to) modify these.

## Customizing the web client
Like was the case for the website, you override the webclient from your game directory. You need to add/modify a file in the matching directory location within one of the _overrides directories.

Example: To replace/modify evennia/web/webclient/static/webclient/js/webclient_gui.js you need copy and modify the file at mygame/web/static_overrides/webclient/js/webclient_gui.js.

## See the Web Tutorial for more on how to customize the webclient.

# Evennia Web Client API (evennia.js)

# Plugin Manager (webclient_gui.js)

# Default Plugins (plugins/*)

# Writing your own Plugins