
**Source:** [evennia/server/evennia_launcher.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L0) | **[^up](evennia.server)**

-------------------

> EVENNIA SERVER LAUNCHER SCRIPT
> 
> This is the start point for running Evennia.
> 
> Sets the appropriate environmental variables and launches the server
> and portal through the evennia_runner. Run without arguments to get a
> menu. Run the script with the -h flag to see usage information.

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

```python
check_database()
```
**Source:** [evennia/server/evennia_launcher.py#L451](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L451)

> Check database exists


### check_main_evennia_dependencies

```python
check_main_evennia_dependencies()
```
**Source:** [evennia/server/evennia_launcher.py#L329](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L329)

> Checks and imports the Evennia dependencies. This must be done
> already before the paths are set up.


### create_game_directory

```python
create_game_directory(dirname=None)
```
**Source:** [evennia/server/evennia_launcher.py#L428](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L428)

> Initialize a new game directory named dirname
> at the current path. This means copying the
> template directory from evennia's root.


### create_secret_key

```python
create_secret_key()
```
**Source:** [evennia/server/evennia_launcher.py#L394](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L394)

> Randomly create the secret key for the settings file


### create_settings_file

```python
create_settings_file()
```
**Source:** [evennia/server/evennia_launcher.py#L407](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L407)

> Uses the template settings file to build a working
> settings file.


### create_superuser

```python
create_superuser()
```
**Source:** [evennia/server/evennia_launcher.py#L445](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L445)

> Create the superuser player


### del_pid

```python
del_pid(pidfile=None)
```
**Source:** [evennia/server/evennia_launcher.py#L527](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L527)

> The pidfile should normally be removed after a process has
> finished, but when sending certain signals they remain, so we need
> to clean them manually.


### error_check_python_modules

```python
error_check_python_modules()
```
**Source:** [evennia/server/evennia_launcher.py#L582](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L582)

> Import settings modules in settings. This will raise exceptions on
> pure python-syntax issues which are hard to catch gracefully
> with exceptions in the engine (since they are formatting errors in
> the python source files themselves). Best they fail already here
> before we get any further.


### evennia_version

```python
evennia_version()
```
**Source:** [evennia/server/evennia_launcher.py#L310](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L310)

> Get the Evennia version info from the main package.


### get_pid

```python
get_pid(pidfile=None)
```
**Source:** [evennia/server/evennia_launcher.py#L515](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L515)

> Get the PID (Process ID) by trying to access
> an PID file.


### getenv

```python
getenv()
```
**Source:** [evennia/server/evennia_launcher.py#L505](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L505)

> Get current environment and add PYTHONPATH


### init_game_directory

```python
init_game_directory(path, check_db=True)
```
**Source:** [evennia/server/evennia_launcher.py#L636](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L636)

> Try to analyze the given path to find settings.py - this defines
> the game directory and also sets PYTHONPATH as well as the
> django path.


### kill

```python
kill(pidfile, signal=2, succmsg="", errmsg="", restart_file=None, restart=False)
```
**Source:** [evennia/server/evennia_launcher.py#L537](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L537)

> Send a kill signal to a process based on PID. A customized
> success/error message will be returned. If clean=True, the system
> will attempt to manually remove the pid file.


### main

```python
main()
```
**Source:** [evennia/server/evennia_launcher.py#L886](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L886)

> Run the evennia main program.


### run_dummyrunner

```python
run_dummyrunner(number_of_dummies=None)
```
**Source:** [evennia/server/evennia_launcher.py#L732](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L732)

> Start an instance of the dummyrunner
> 
> The dummy players' behavior can be customized by adding a
> dummyrunner_settings.py config file in the game's conf directory.


### run_menu

```python
run_menu()
```
**Source:** [evennia/server/evennia_launcher.py#L749](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L749)

> This launches an interactive menu.


### server_operation

```python
server_operation(mode, service, interactive, profiler=None)
```
**Source:** [evennia/server/evennia_launcher.py#L812](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L812)

> Handle argument options given on the command line.
> 
> mode - str; start/stop etc
> service - str; server, portal or all
> interactive - bool; use interactive mode or daemon
> profiler - run the service under the profiler


### set_gamedir

```python
set_gamedir(path=None)
```
**Source:** [evennia/server/evennia_launcher.py#L369](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L369)

> Set GAMEDIR based on path, by figuring out where the setting file
> is inside the directory tree.


### show_version_info

```python
show_version_info(about=False)
```
**Source:** [evennia/server/evennia_launcher.py#L567](https://github.com/evennia/evennia/blob/master/evennia/server/evennia_launcher.py#L567)

> Display version info





