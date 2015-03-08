
**Source:** [evennia/server/evennia_launcher.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L0) | **[^up](evennia.server)**

-------------------

EVENNIA SERVER LAUNCHER SCRIPT

This is the start point for running Evennia.

Sets the appropriate environmental variables and launches the server
and portal through the evennia_runner. Run without arguments to get a
menu. Run the script with the -h flag to see usage information.

-------------------

**Module global variables**

- **PORTAL_PIDFILE**
- **CURRENT_DIR**
- **CMDLINE_HELP**
- **ERROR_NOTWISTED**
- **CREATED_NEW_GAMEDIR**
- **ERROR_INPUT**
- **EVENNIA_PROFILING**
- **HELP_ENTRY**
- **SERVER_LOGFILE**
- **VERSION_INFO**
- **MENU**
- **SIG**
- **GAMEDIR**
- **ERROR_DATABASE**
- **SERVERDIR**
- **EVENNIA_SERVER**
- **SERVER_RESTART**
- **PORTAL_LOGFILE**
- **SETTINGS_PATH**
- **PORTAL_PY_FILE**
- **ABOUT_INFO**
- **EVENNIA_LIB**
- **PORTAL_RESTART**
- **ERROR_NO_GAMEDIR**
- **HTTP_LOGFILE**
- **SERVER_PY_FILE**
- **ERROR_WINDOWS_WIN32API**
- **TWISTED_MIN**
- **WARNING_TWISTED_VERSION**
- **EVENNIA_RUNNER**
- **ERROR_NODJANGO**
- **NOTE_DJANGO_MIN**
- **WARNING_MOVING_SUPERUSER**
- **CONFDIR**
- **NOTE_DJANGO_NEW**
- **EVENNIA_DUMMYRUNNER**
- **EVENNIA_ROOT**
- **DJANGO_REC**
- **TWISTED_BINARY**
- **DJANGO_MIN**
- **EVENNIA_VERSION**
- **STDOUT**
- **SERVER_PIDFILE**
- **SETTINGFILE**
- **SETTINGS_DOTPATH**
- **INFO_WINDOWS_BATFILE**
- **ERROR_DJANGO_MIN**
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

 **Module classes**

- object (_builtin_)
  - Popen
- _ActionsContainer
  - ArgumentParser
- _AttributeHolder
  - ArgumentParser
- Exception
  - CalledProcessError

_(classes found in this module are **bold**)_

-------------------

### check_database
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L450)]

```python
check_database()
```


 > Check database exists


### check_main_evennia_dependencies
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L328)]

```python
check_main_evennia_dependencies()
```


 > Checks and imports the Evennia dependencies. This must be done
 > already before the paths are set up.


### create_game_directory
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L427)]

```python
create_game_directory(dirname=None)
```


 > Initialize a new game directory named dirname
 > at the current path. This means copying the
 > template directory from evennia's root.


### create_secret_key
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L393)]

```python
create_secret_key()
```


 > Randomly create the secret key for the settings file


### create_settings_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L406)]

```python
create_settings_file()
```


 > Uses the template settings file to build a working
 > settings file.


### create_superuser
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L444)]

```python
create_superuser()
```


 > Create the superuser player


### del_pid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L526)]

```python
del_pid(pidfile=None)
```


 > The pidfile should normally be removed after a process has
 > finished, but when sending certain signals they remain, so we need
 > to clean them manually.


### error_check_python_modules
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L581)]

```python
error_check_python_modules()
```


 > Import settings modules in settings. This will raise exceptions on
 > pure python-syntax issues which are hard to catch gracefully
 > with exceptions in the engine (since they are formatting errors in
 > the python source files themselves). Best they fail already here
 > before we get any further.


### evennia_version
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L309)]

```python
evennia_version()
```


 > Get the Evennia version info from the main package.


### get_pid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L514)]

```python
get_pid(pidfile=None)
```


 > Get the PID (Process ID) by trying to access
 > an PID file.


### getenv
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L504)]

```python
getenv()
```


 > Get current environment and add PYTHONPATH


### init_game_directory
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L635)]

```python
init_game_directory(path, check_db=True)
```


 > Try to analyze the given path to find settings.py - this defines
 > the game directory and also sets PYTHONPATH as well as the
 > django path.


### kill
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L536)]

```python
kill(pidfile, signal=2, succmsg="", errmsg="", restart_file=None, \
    restart=False)
```


 > Send a kill signal to a process based on PID. A customized
 > success/error message will be returned. If clean=True, the system
 > will attempt to manually remove the pid file.


### list_settings
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L748)]

```python
list_settings(keys=None)
```


 > Display the server settings. We only display
 > the Evennia specific settings here.


### main
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L911)]

```python
main()
```


 > Run the evennia main program.


### run_dummyrunner
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L731)]

```python
run_dummyrunner(number_of_dummies=None)
```


 > Start an instance of the dummyrunner

 > The dummy players' behavior can be customized by adding a
 > dummyrunner_settings.py config file in the game's conf directory.


### run_menu
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L774)]

```python
run_menu()
```


 > This launches an interactive menu.


### server_operation
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L837)]

```python
server_operation(mode, service, interactive, profiler=None)
```


 > Handle argument options given on the command line.

 > mode - str; start/stop etc
 > service - str; server, portal or all
 > interactive - bool; use interactive mode or daemon
 > profiler - run the service under the profiler


### set_gamedir
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L368)]

```python
set_gamedir(path=None)
```


 > Set GAMEDIR based on path, by figuring out where the setting file
 > is inside the directory tree.


### show_version_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L566)]

```python
show_version_info(about=False)
```


 > Display version info





