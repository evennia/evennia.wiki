
**Source:** [evennia/server/evennia_launcher.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L0) | **[^up](evennia.server)**

-------------------

EVENNIA SERVER LAUNCHER SCRIPT

This is the start point for running Evennia.

Sets the appropriate environmental variables and launches the server
and portal through the evennia_runner. Run without arguments to get a
menu. Run the script with the -h flag to see usage information.

-------------------

**Module global variables**

- **NOTE_TEST_CUSTOM**
- **SIG**
- **PORTAL_PIDFILE**
- **CURRENT_DIR**
- **CMDLINE_HELP**
- **ENFORCED_SETTING**
- **ERROR_NOTWISTED**
- **CREATED_NEW_GAMEDIR**
- **NOTE_KEYBOARDINTERRUPT**
- **ERROR_INPUT**
- **ERROR_DJANGO_MIN**
- **EVENNIA_PROFILING**
- **HELP_ENTRY**
- **SERVER_LOGFILE**
- **VERSION_INFO**
- **MENU**
- **PORTAL_LOGFILE**
- **GAMEDIR**
- **ERROR_DATABASE**
- **TEST_MODE**
- **SERVERDIR**
- **EVENNIA_SERVER**
- **SERVER_RESTART**
- **SETTINGS_PATH**
- **PORTAL_PY_FILE**
- **ABOUT_INFO**
- **EVENNIA_LIB**
- **PORTAL_RESTART**
- **NOTE_TEST_DEFAULT**
- **CTRL_C_EVENT**
- **ERROR_NO_GAMEDIR**
- **HTTP_LOGFILE**
- **SERVER_PY_FILE**
- **ERROR_WINDOWS_WIN32API**
- **TWISTED_MIN**
- **EVENNIA_RUNNER**
- **ERROR_NODJANGO**
- **NOTE_DJANGO_MIN**
- **WARNING_MOVING_SUPERUSER**
- **CONFDIR**
- **ERROR_LOGDIR_MISSING**
- **NOTE_DJANGO_NEW**
- **EVENNIA_DUMMYRUNNER**
- **ERROR_INITSETTINGS**
- **EVENNIA_ROOT**
- **DJANGO_REC**
- **TWISTED_BINARY**
- **DJANGO_MIN**
- **ERROR_TWISTED_VERSION**
- **EVENNIA_VERSION**
- **STDOUT**
- **RECREATED_SETTINGS**
- **SERVER_PIDFILE**
- **SETTINGFILE**
- **SETTINGS_DOTPATH**
- **INFO_WINDOWS_BATFILE**
- **PYTHON_MIN**
- **ERROR_PYTHON_VERSION**
- **ERROR_SETTINGS**
- **EVENNIA_TEMPLATE**
- **WARNING_RUNSERVER**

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
- [run_dummyrunner](evennia.server.evennia_launcher#run_dummyrunner)
- [run_menu](evennia.server.evennia_launcher#run_menu)
- [server_operation](evennia.server.evennia_launcher#server_operation)
- [set_gamedir](evennia.server.evennia_launcher#set_gamedir)
- [show_version_info](evennia.server.evennia_launcher#show_version_info)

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

-------------------

### check_database
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L581)]

```python
check_database()
```


 > Check so the database exists.

#### Returns:
 - **exists** (bool):  `True` if the database exists, otherwise `False`.


### check_main_evennia_dependencies
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L421)]

```python
check_main_evennia_dependencies()
```


 > Checks and imports the Evennia dependencies. This must be done
 > already before the paths are set up.

#### Returns:
 - **not_error** (bool):  True if no dependency error was found.


### create_game_directory
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L549)]

```python
create_game_directory(dirname)
```


 > Initialize a new game directory named dirname
 > at the current path. This means copying the
 > template directory from evennia's root.

#### Args:
 - **dirname** (str):  The directory name to create.


### create_secret_key
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L493)]

```python
create_secret_key()
```


 > Randomly create the secret key for the settings file


### create_settings_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L508)]

```python
create_settings_file(init=True)
```


 > Uses the template settings file to build a working settings file.

#### Args:
 - **init** (bool):  This is part of the normal evennia --init
  operation.  If false, this function will copy a fresh
  template file in (asking if it already exists).


### create_superuser
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L570)]

```python
create_superuser()
```


 > Create the superuser player


### del_pid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L672)]

```python
del_pid(pidfile)
```


 > The pidfile should normally be removed after a process has
 > finished, but when sending certain signals they remain, so we need
 > to clean them manually.

#### Args:
 - **pidfile** (str):  The path of the pid file.


### error_check_python_modules
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L764)]

```python
error_check_python_modules()
```


 > Import settings modules in settings. This will raise exceptions on
 > pure python-syntax issues which are hard to catch gracefully with
 > exceptions in the engine (since they are formatting errors in the
 > python source files themselves). Best they fail already here
 > before we get any further.

#### Raises:
 - **DeprecationWarning**:  For trying to access various modules
(usually in `settings.py`) which are no longer supported.


### evennia_version
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L398)]

```python
evennia_version()
```


 > Get the Evennia version info from the main package.


### get_pid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L654)]

```python
get_pid(pidfile)
```


 > Get the PID (Process ID) by trying to access an PID file.

#### Args:
 - **pidfile** (str):  The path of the pid file.

#### Returns:
 - **pid** (str):  The process id.


### getenv
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L640)]

```python
getenv()
```


 > Get current environment and add PYTHONPATH.

#### Returns:
 - **env** (dict):  Environment global dict.


### init_game_directory
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L849)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L686)]

```python
kill(pidfile, signal=2, succmsg="", errmsg="", restart_file=None, \
    restart=False)
```


 > Send a kill signal to a process based on PID. A customized
 > success/error message will be returned. If clean=True, the system
 > will attempt to manually remove the pid file.

#### Args:
 - **pidfile** (str):  The path of the pidfile to get the PID from.
 - **signal** (int, optional):  Signal identifier.
 - **succmsg** (str, optional):  Message to log on success.
 - **errmsg** (str, optional):  Message to log on failure.
 - **restart_file** (str, optional):  Restart file location.
 - **restart** (bool, optional):  Are we in restart mode or not.


### list_settings
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L992)]

```python
list_settings(keys)
```


 > Display the server settings. We only display the Evennia specific
 > settings here. The result will be printed to the terminal.

#### Args:
 - **keys** (str or list):  Setting key or keys to inspect.


### main
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1207)]

```python
main()
```


 > Run the evennia launcher main program.


### run_dummyrunner
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L968)]

```python
run_dummyrunner(number_of_dummies)
```


 > Start an instance of the dummyrunner

#### Args:
 - **number_of_dummies** (int):  The number of dummy players to start.

#### Notes:
The dummy players' behavior can be customized by adding a
`dummyrunner_settings.py` config file in the game's conf/
directory.


### run_menu
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1023)]

```python
run_menu()
```


 > This launches an interactive menu.


### server_operation
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L1087)]

```python
server_operation(mode, service, interactive, profiler, logserver=False, \
    doexit=False)
```


 > Handle argument options given on the command line.

#### Args:
 - **mode** (str):  Start/stop/restart and so on.
 - **service** (str):  "server", "portal" or "all".
interactive (bool). Use interactive mode or daemon.
 - **profiler** (bool):  Run the service under the profiler.
 - **logserver** (bool, optional):  Log Server data to logfile
  specified by settings.SERVER_LOG_FILE.
 - **doexit** (bool, optional):  If True, immediately exit the runner after
  starting the relevant processes. If the runner exits, Evennia
  cannot be reloaded. This is meant to be used with an external
  process manager like Linux' start-stop-daemon.


### set_gamedir
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L472)]

```python
set_gamedir(path)
```


 > Set GAMEDIR based on path, by figuring out where the setting file
 > is inside the directory tree.


### show_version_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L741)]

```python
show_version_info(about=False)
```


 > Display version info.

#### Args:
 - **about** (bool):  Include ABOUT info as well as version numbers.

#### Returns:
 - **version_info** (str):  A complete version info string.



*No classes found*

