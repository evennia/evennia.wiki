
**Source:** [evennia/server/evennia_launcher.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L0) | **[^up](evennia.server)**

-------------------

Evennia launcher program

This is the start point for running Evennia.

Sets the appropriate environmental variables for managing an Evennia game. It will start and connect
to the Portal, through which the Server is also controlled. This pprogram

Run the script with the -h flag to see usage information.

-------------------

**Module global variables**

- **NOTE_TEST_CUSTOM**
- **SIG**
- **PORTAL_PIDFILE**
- **CURRENT_DIR**
- **PROCESS_ERROR**
- **SRELOAD**
- **SPROFILER_LOGFILE**
- **CMDLINE_HELP**
- **ENFORCED_SETTING**
- **ERROR_NOTWISTED**
- **ERROR_NO_ALT_GAMEDIR**
- **CREATED_NEW_GAMEDIR**
- **NOTE_KEYBOARDINTERRUPT**
- **ERROR_INPUT**
- **ERROR_DJANGO_MIN**
- **EVENNIA_PROFILING**
- **HELP_ENTRY**
- **SERVER_LOGFILE**
- **VERSION_INFO**
- **MENU**
- **SERVER_INFO**
- **PORTAL_LOGFILE**
- **GAMEDIR**
- **PPROFILER_LOGFILE**
- **ARG_OPTIONS**
- **SSHUTD**
- **ERROR_DATABASE**
- **PORTAL_INFO**
- **ERROR_AMP_UNCONFIGURED**
- **TEST_MODE**
- **SERVERDIR**
- **EVENNIA_SERVER**
- **AMP_PORT**
- **SETTINGS_PATH**
- **PORTAL_PY_FILE**
- **ABOUT_INFO**
- **EVENNIA_LIB**
- **AMP_HOST**
- **CTRL_C_EVENT**
- **ERROR_NO_GAMEDIR**
- **HTTP_LOGFILE**
- **PSHUTD**
- **SERVER_PY_FILE**
- **ERROR_WINDOWS_WIN32API**
- **TWISTED_MIN**
- **ERROR_NODJANGO**
- **NOTE_DJANGO_MIN**
- **REACTOR_RUN**
- **WARNING_MOVING_SUPERUSER**
- **CONFDIR**
- **ERROR_LOGDIR_MISSING**
- **NOTE_DJANGO_NEW**
- **EVENNIA_DUMMYRUNNER**
- **SSTART**
- **ERROR_INITSETTINGS**
- **EVENNIA_ROOT**
- **DJANGO_REC**
- **TWISTED_BINARY**
- **DJANGO_MIN**
- **ERROR_TWISTED_VERSION**
- **NO_REACTOR_STOP**
- **EVENNIA_VERSION**
- **STDOUT**
- **RECREATED_SETTINGS**
- **SERVER_PIDFILE**
- **SETTINGFILE**
- **SETTINGS_DOTPATH**
- **INFO_WINDOWS_BATFILE**
- **PYTHON_MIN**
- **AMP_INTERFACE**
- **ERROR_PYTHON_VERSION**
- **ERROR_SETTINGS**
- **SRESET**
- **EVENNIA_TEMPLATE**
- **NOTE_TEST_DEFAULT**
- **WARNING_RUNSERVER**
- **PSTATUS**
- **AMP_CONNECTION**

-------------------

**Module functions**

- [check_database](evennia.server.evennia_launcher#check_database)
- [check_main_evennia_dependencies](evennia.server.evennia_launcher#check_main_evennia_dependencies)
- [create_game_directory](evennia.server.evennia_launcher#create_game_directory)
- [create_secret_key](evennia.server.evennia_launcher#create_secret_key)
- [create_settings_file](evennia.server.evennia_launcher#create_settings_file)
- [create_superuser](evennia.server.evennia_launcher#create_superuser)
- [del_pid](evennia.server.evennia_launcher#del_pid)
- [error_check_python_modules](evennia.server.evennia_launcher#error_check_python_modules)
- [evennia_version](evennia.server.evennia_launcher#evennia_version)
- [get_pid](evennia.server.evennia_launcher#get_pid)
- [getenv](evennia.server.evennia_launcher#getenv)
- [init_game_directory](evennia.server.evennia_launcher#init_game_directory)
- [kill](evennia.server.evennia_launcher#kill)
- [list_settings](evennia.server.evennia_launcher#list_settings)
- [main](evennia.server.evennia_launcher#main)
- [query_info](evennia.server.evennia_launcher#query_info)
- [query_status](evennia.server.evennia_launcher#query_status)
- [reboot_evennia](evennia.server.evennia_launcher#reboot_evennia)
- [reload_evennia](evennia.server.evennia_launcher#reload_evennia)
- [run_dummyrunner](evennia.server.evennia_launcher#run_dummyrunner)
- [run_menu](evennia.server.evennia_launcher#run_menu)
- [send_instruction](evennia.server.evennia_launcher#send_instruction)
- [set_gamedir](evennia.server.evennia_launcher#set_gamedir)
- [show_version_info](evennia.server.evennia_launcher#show_version_info)
- [start_evennia](evennia.server.evennia_launcher#start_evennia)
- [start_portal_interactive](evennia.server.evennia_launcher#start_portal_interactive)
- [start_server_interactive](evennia.server.evennia_launcher#start_server_interactive)
- [stop_evennia](evennia.server.evennia_launcher#stop_evennia)
- [stop_server_only](evennia.server.evennia_launcher#stop_server_only)
- [tail_log_files](evennia.server.evennia_launcher#tail_log_files)
- [wait_for_status](evennia.server.evennia_launcher#wait_for_status)
- [wait_for_status_reply](evennia.server.evennia_launcher#wait_for_status_reply)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - Popen
- Sequence
  - newrange
- _ActionsContainer
  - ArgumentParser
- _AttributeHolder
  - ArgumentParser
- Version
  - LooseVersion
- Exception
  - CalledProcessError
- AMP
  - _**[AMPLauncherProtocol](evennia.server.evennia_launcher#amplauncherprotocol)**_
- Command
  - _**[MsgLauncher2Portal](evennia.server.evennia_launcher#msglauncher2portal)**_
  - _**[MsgStatus](evennia.server.evennia_launcher#msgstatus)**_

-------------------

### check_database
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1383)]

```python
check_database()
```


 > Check so the database exists.

#### Returns:
 - **exists** (bool):  `True` if the database exists, otherwise `False`.


### check_main_evennia_dependencies
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1213)]

```python
check_main_evennia_dependencies()
```


 > Checks and imports the Evennia dependencies. This must be done
 > already before the paths are set up.

#### Returns:
 - **not_error** (bool):  True if no dependency error was found.


### create_game_directory
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1346)]

```python
create_game_directory(dirname)
```


 > Initialize a new game directory named dirname
 > at the current path. This means copying the
 > template directory from evennia's root.

#### Args:
 - **dirname** (str):  The directory name to create.


### create_secret_key
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1287)]

```python
create_secret_key()
```


 > Randomly create the secret key for the settings file


### create_settings_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1302)]

```python
create_settings_file(init=True, secret_settings=False)
```


 > Uses the template settings file to build a working settings file.

#### Args:
 - **init** (bool):  This is part of the normal evennia --init
  operation.  If false, this function will copy a fresh
  template file in (asking if it already exists).
 - **secret_settings** (bool, optional):  If False, create settings.py, otherwise
  create the secret_settings.py file.


### create_superuser
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1372)]

```python
create_superuser()
```


 > Create the superuser account


### del_pid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1474)]

```python
del_pid(pidfile)
```


 > The pidfile should normally be removed after a process has
 > finished, but when sending certain signals they remain, so we need
 > to clean them manually.

#### Args:
 - **pidfile** (str):  The path of the pid file.


### error_check_python_modules
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1570)]

```python
error_check_python_modules()
```


 > Import settings modules in settings. This will raise exceptions on
 > pure python-syntax issues which are hard to catch gracefully with
 > exceptions in the engine (since they are formatting errors in the
 > python source files themselves). Best they fail already here
 > before we get any further.


### evennia_version
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1188)]

```python
evennia_version()
```


 > Get the Evennia version info from the main package.


### get_pid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1455)]

```python
get_pid(pidfile, default=None)
```


 > Get the PID (Process ID) by trying to access an PID file.

#### Args:
 - **pidfile** (str):  The path of the pid file.
 - **default** (int, optional):  What to return if file does not exist.

#### Returns:
 - **pid** (str):  The process id or `default`.


### getenv
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1441)]

```python
getenv()
```


 > Get current environment and add PYTHONPATH.

#### Returns:
 - **env** (dict):  Environment global dict.


### init_game_directory
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1628)]

```python
init_game_directory(path, check_db=True)
```


 > Try to analyze the given path to find settings.py - this defines
 > the game directory and also sets PYTHONPATH as well as the django
 > path.

#### Args:
 - **path** (str):  Path to new game directory, including its name.
 - **check_db** (bool, optional):  Check if the databae exists.


### kill
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1488)]

```python
kill(pidfile, component="Server", callback=None, errback=None, \
    killsignal=2)
```


 > Send a kill signal to a process based on PID. A customized
 > success/error message will be returned. If clean=True, the system
 > will attempt to manually remove the pid file. On Windows, no arguments
 > are useful since Windows has no ability to direct signals except to all
 > children of a console.

#### Args:
 - **pidfile** (str):  The path of the pidfile to get the PID from. This is ignored
  on Windows.
 - **component** (str, optional):  Usually one of 'Server' or 'Portal'. This is
  ignored on Windows.
 - **errback** (callable, optional):  Called if signal failed to send. This
  is ignored on Windows.
 - **callback** (callable, optional):  Called if kill signal was sent successfully.
  This is ignored on Windows.
 - **killsignal** (int, optional):  Signal identifier for signal to send. This is
  Ignored on Windows.


### list_settings
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1778)]

```python
list_settings(keys)
```


 > Display the server settings. We only display the Evennia specific
 > settings here. The result will be printed to the terminal.

#### Args:
 - **keys** (str or list):  Setting key or keys to inspect.


### main
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1887)]

```python
main()
```


 > Run the evennia launcher main program.


### query_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1061)]

```python
query_info()
```


 > Display the info strings from the running Evennia


### query_status
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L688)]

```python
query_status(callback=None)
```


 > Send status ping to portal


### reboot_evennia
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L920)]

```python
reboot_evennia(pprofiler=False, sprofiler=False)
```


 > This is essentially an evennia stop && evennia start except we make sure
 > the system has successfully shut down before starting it again.

 > If evennia was not running, start it.


### reload_evennia
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L848)]

```python
reload_evennia(sprofiler=False, reset=False)
```


 > This will instruct the Portal to reboot the Server component. We
 > do this manually by telling the server to shutdown (in reload mode)
 > and wait for the portal to report back, at which point we start the
 > server again. This way we control the process exactly.


### run_dummyrunner
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1752)]

```python
run_dummyrunner(number_of_dummies)
```


 > Start an instance of the dummyrunner

#### Args:
 - **number_of_dummies** (int):  The number of dummy accounts to start.

#### Notes:
The dummy accounts' behavior can be customized by adding a
`dummyrunner_settings.py` config file in the game's conf/
directory.


### run_menu
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1809)]

```python
run_menu()
```


 > This launches an interactive menu.


### send_instruction
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L634)]

```python
send_instruction(operation, arguments, callback=None, errback=None)
```


 > Send instruction and handle the response.


### set_gamedir
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1264)]

```python
set_gamedir(path)
```


 > Set GAMEDIR based on path, by figuring out where the setting file
 > is inside the directory tree. This allows for running the launcher
 > from elsewhere than the top of the gamedir folder.


### show_version_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1549)]

```python
show_version_info(about=False)
```


 > Display version info.

#### Args:
 - **about** (bool):  Include ABOUT info as well as version numbers.

#### Returns:
 - **version_info** (str):  A complete version info string.


### start_evennia
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L795)]

```python
start_evennia(pprofiler=False, sprofiler=False)
```


 > This will start Evennia anew by launching the Evennia Portal (which in turn
 > will start the Server)


### start_portal_interactive
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L977)]

```python
start_portal_interactive()
```


 > Start the Portal under control of the launcher process (foreground)

#### Notes:
  In a normal start, the launcher waits for the Portal to start, then
  tells it to start the Server. Since we can't do this here, we instead
  start the Server first and then starts the Portal - the Server will
  auto-reconnect to the Portal. To allow the Server to be reloaded, this
  relies on a fixed server server-cmdline stored as a fallback on the
  portal application in evennia/server/portal/portal.py.


### start_server_interactive
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L959)]

```python
start_server_interactive()
```


 > Start the Server under control of the launcher process (foreground)


### stop_evennia
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L888)]

```python
stop_evennia()
```


 > This instructs the Portal to stop the Server and then itself.


### stop_server_only
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1018)]

```python
stop_server_only(when_stopped=None, interactive=False)
```


 > Only stop the Server-component of Evennia (this is not useful except for debug)

#### Args:
 - **when_stopped** (callable):  This will be called with no arguments when Server has stopped (or
  if it had already stopped when this is called).
 - **interactive** (bool, optional):  Set if this is called as part of the interactive reload
  mechanism.


### tail_log_files
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1080)]

```python
tail_log_files(filename1, filename2, start_lines1=20, start_lines2=20, \
    rate=1)
```


 > Tail two logfiles interactively, combining their output to stdout

 > When first starting, this will display the tail of the log files. After
 > that it will poll the log files repeatedly and display changes.

#### Args:
 - **filename1** (str):  Path to first log file.
 - **filename2** (str):  Path to second log file.
 - **start_lines1** (int):  How many lines to show from existing first log.
 - **start_lines2** (int):  How many lines to show from existing second log.
 - **rate** (int, optional):  How often to poll the log file.


### wait_for_status
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L726)]

```python
wait_for_status(portal_running=True, server_running=True, \
    callback=None, errback=None, rate=0.5, retries=20)
```


 > Repeat the status ping until the desired state combination is achieved.

#### Args:
 - **portal_running** (bool or None):  Desired portal run-state. If None, any state
  is accepted.
 - **server_running** (bool or None):  Desired server run-state. If None, any state
  is accepted. The portal must be running.
 - **callback** (callable):  Will be called with portal_state, server_state when
  condition is fulfilled.
 - **errback** (callable):  Will be called with portal_state, server_state if the
  request is timed out.
 - **rate** (float):  How often to retry.
 - **retries** (int):  How many times to retry before timing out and calling `errback`.


### wait_for_status_reply
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L716)]

```python
wait_for_status_reply(callback)
```


 > Wait for an explicit STATUS signal to be sent back from Evennia.



-------------------

## AMPLauncherProtocol
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L602)]


 > Defines callbacks to the launcher


#### AMPLauncherProtocol.peerCertificate
 



### AMPLauncherProtocol.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L607)]

```python
__init__(self)
```








### AMPLauncherProtocol.receive_status_from_portal
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L617)]

```python
receive_status_from_portal(self, status)
```


 > Get a status signal from portal - fire next queued
 > callback

### AMPLauncherProtocol.wait_for_status
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L610)]

```python
wait_for_status(self, callback)
```


 > Register a waiter for a status return.



-------------------

## MsgLauncher2Portal
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L590)]


 > Message Launcher -> Portal



### MsgLauncher2Portal.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2/local/lib/python2.7/site-packages/twisted/protocols/amp.py#L1836)]

```python
__init__(self, **kw)
```


 > Create an instance of this command with specified values for its
 > parameters.

 > In Python 3, keyword arguments MUST be Unicode/native strings whereas
 > in Python 2 they could be either byte strings or Unicode strings.

 > A L{Command}'s arguments are defined in its schema using C{bytes}
 > names. The values for those arguments are plucked from the keyword
 > arguments using the name returned from L{_wireNameToPythonIdentifier}.
 > In other words, keyword arguments should be named using the
 > Python-side equivalent of the on-wire (C{bytes}) name.

 > @param kw: a dict containing an appropriate value for each name
 > specified in the L{arguments} attribute of my class.

 > @raise InvalidSignature: if you forgot any required arguments.







-------------------

## MsgStatus
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L579)]


 > Ping between AMP services



### MsgStatus.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2/local/lib/python2.7/site-packages/twisted/protocols/amp.py#L1836)]

```python
__init__(self, **kw)
```


 > Create an instance of this command with specified values for its
 > parameters.

 > In Python 3, keyword arguments MUST be Unicode/native strings whereas
 > in Python 2 they could be either byte strings or Unicode strings.

 > A L{Command}'s arguments are defined in its schema using C{bytes}
 > names. The values for those arguments are plucked from the keyword
 > arguments using the name returned from L{_wireNameToPythonIdentifier}.
 > In other words, keyword arguments should be named using the
 > Python-side equivalent of the on-wire (C{bytes}) name.

 > @param kw: a dict containing an appropriate value for each name
 > specified in the L{arguments} attribute of my class.

 > @raise InvalidSignature: if you forgot any required arguments.









