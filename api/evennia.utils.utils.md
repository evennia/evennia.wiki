
**Source:** [evennia/utils/utils.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L0) | **[^up](evennia.utils)**

-------------------

> General helper functions that don't fit neatly under any given category.
> 
> They provide some useful string and conversion methods that might
> be of use when designing your own game.

-------------------

**Module functions**

- [all_from_module](evennia.utils.utils#all_from_module)
- [calledby](evennia.utils.utils#calledby)
- [check_evennia_dependencies](evennia.utils.utils#check_evennia_dependencies)
- [class_from_module](evennia.utils.utils#class_from_module)
- [clean_object_caches](evennia.utils.utils#clean_object_caches)
- [crop](evennia.utils.utils#crop)
- [datetime_format](evennia.utils.utils#datetime_format)
- [dbid_to_obj](evennia.utils.utils#dbid_to_obj)
- [dbref](evennia.utils.utils#dbref)
- [dedent](evennia.utils.utils#dedent)
- [deepsize](evennia.utils.utils#deepsize)
- [delay](evennia.utils.utils#delay)
- [fill](evennia.utils.utils#fill)
- [format_table](evennia.utils.utils#format_table)
- [fuzzy_import_from_module](evennia.utils.utils#fuzzy_import_from_module)
- [get_evennia_pids](evennia.utils.utils#get_evennia_pids)
- [get_evennia_version](evennia.utils.utils#get_evennia_version)
- [has_parent](evennia.utils.utils#has_parent)
- [host_os_is](evennia.utils.utils#host_os_is)
- [inherits_from](evennia.utils.utils#inherits_from)
- [init_new_player](evennia.utils.utils#init_new_player)
- [is_iter](evennia.utils.utils#is_iter)
- [list_to_string](evennia.utils.utils#list_to_string)
- [make_iter](evennia.utils.utils#make_iter)
- [mod_import](evennia.utils.utils#mod_import)
- [object_from_module](evennia.utils.utils#object_from_module)
- [pad](evennia.utils.utils#pad)
- [pypath_to_realpath](evennia.utils.utils#pypath_to_realpath)
- [random_string_from_module](evennia.utils.utils#random_string_from_module)
- [run_async](evennia.utils.utils#run_async)
- [server_services](evennia.utils.utils#server_services)
- [string_from_module](evennia.utils.utils#string_from_module)
- [string_partial_matching](evennia.utils.utils#string_partial_matching)
- [string_similarity](evennia.utils.utils#string_similarity)
- [string_suggestions](evennia.utils.utils#string_suggestions)
- [strip_control_sequences](evennia.utils.utils#strip_control_sequences)
- [time_format](evennia.utils.utils#time_format)
- [to_str](evennia.utils.utils#to_str)
- [to_unicode](evennia.utils.utils#to_unicode)
- [uses_database](evennia.utils.utils#uses_database)
- [validate_email_address](evennia.utils.utils#validate_email_address)
- [variable_from_module](evennia.utils.utils#variable_from_module)
- [wildcard_to_regexp](evennia.utils.utils#wildcard_to_regexp)
- [wrap](evennia.utils.utils#wrap)

-------------------

 **Module classes**

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - _**[lazy_property](evennia.utils.utils#lazy_property)**_

_(classes found in this module are **bold**)_

-------------------

### all_from_module

```python
all_from_module(module=None)
```
**Source:** [evennia/utils/utils.py#L823](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L823)

> Return all global-level variables from a module as a dict.
> Ignores modules and variable names starting with an underscore.


### calledby

```python
calledby(callerdepth=1)
```
**Source:** [evennia/utils/utils.py#L1216](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1216)

> Only to be used for debug purposes.
> Insert this debug function in another function; it will print
> which function called it. With callerdepth > 1, it will print the
> caller of the caller etc.


### check_evennia_dependencies

```python
check_evennia_dependencies()
```
**Source:** [evennia/utils/utils.py#L669](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L669)

> Checks the versions of Evennia's dependencies.
> 
> Returns False if a show-stopping version mismatch is found.


### class_from_module

```python
class_from_module(path, defaultpaths=None)
```
**Source:** [evennia/utils/utils.py#L923](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L923)

> Return a class from a module, given the module's path. This is
> primarily used to convert db_typeclass_path:s to classes.
> 
> if a list of defaultpaths is given, try subsequent runs by
> prepending those paths to the given path.


### clean_object_caches

```python
clean_object_caches(obj=None)
```
**Source:** [evennia/utils/utils.py#L572](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L572)

> Clean all object caches on the given object


### crop

```python
crop(text, width=78, suffix="[...]")
```
**Source:** [evennia/utils/utils.py#L88](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L88)

> Crop text to a certain width, adding suffix to show the line
> continues. Cropping will be done so that the suffix will also fit
> within the given width. If width is too small to fit both crop
> and suffix, crop without the suffix.


### datetime_format

```python
datetime_format(dtobj=None)
```
**Source:** [evennia/utils/utils.py#L269](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L269)

> Takes a datetime object instance (e.g. from django's DateTimeField)
> and returns a string describing how long ago that date was.


### dbid_to_obj

```python
dbid_to_obj(inp, objclass, raise_errors=True)
```
**Source:** [evennia/utils/utils.py#L360](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L360)

> Convert a #dbid to a valid object of objclass. objclass
> should be a valid object class to filter against (objclass.filter ...)
> If not raise_errors is set, this will swallow errors of non-existing
> objects.


### dbref

```python
dbref(dbref, reqhash=True)
```
**Source:** [evennia/utils/utils.py#L339](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L339)

> Converts/checks if input is a valid dbref.  If reqhash is set,
> only input strings on the form '#N', where N is an integer is
> accepted. Otherwise strings '#N', 'N' and integers N are all
> accepted.
> Output is the integer part.


### dedent

```python
dedent(text=None)
```
**Source:** [evennia/utils/utils.py#L106](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L106)

> Safely clean all whitespace at the left
> of a paragraph. This is useful for preserving
> triple-quoted string indentation while still
> shifting it all to be next to the left edge of
> the display.


### deepsize

```python
deepsize(obj, max_depth=4)
```
**Source:** [evennia/utils/utils.py#L1142](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1142)

> Get not only size of the given object, but also the
> size of objects referenced by the object, down to
> max_depth distance from the object.
> 
> Note that this measure is necessarily approximate
> since some memory is shared between objects. The
> max_depth of 4 is roughly tested to give reasonable
> size information about database models and their handlers.
> 
> Returns size in Bytes


### delay

```python
delay(delay=2, callback=None, retval=None)
```
**Source:** [evennia/utils/utils.py#L548](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L548)

> Delay the return of a value.
> Inputs:
>   delay (int) - the delay in seconds
>   callback (func() or func(retval)) - if given, will be called without
>   arguments or with retval after delay seconds
>   retval (any) - this will be returned by this function after a delay,
>   or as input to callback
> #### Returns:
>   deferred that will fire with callback after delay seconds. Note that
>   if delay() is used in the commandhandler callback chain, the callback
>   chain can be defined directly in the command body and don't need to be
>   specified here.


### wrap

```python
wrap(text, width=78, indent=0)
```
**Source:** [evennia/utils/utils.py#L57](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L57)

> Safely wrap text to a certain number of characters.
> 
> text: (str) The text to wrap.
> width: (int) The number of characters to wrap to.
> indent: (int) How much to indent new lines (the first line
>   will not be indented)


### format_table

```python
format_table(table, extra_space=1)
```
**Source:** [evennia/utils/utils.py#L1076](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1076)

>   Note: evennia.utils.prettytable is more powerful than this, but this
>   function can be useful when the number of columns and rows are
>   unknown and must be calculated on the fly.
> 
>   Takes a table of collumns: [[val,val,val,...], [val,val,val,...], ...]
>   where each val will be placed on a separate row in the column. All
>   collumns must have the same number of rows (some positions may be
>   empty though).
> 
>   The function formats the columns to be as wide as the widest member
>   of each column.
> 
>   extra_space defines how much extra padding should minimum be left between
>   collumns.
> 
>   print the resulting list e.g. with
> 
>   for ir, row in enumarate(ftable):
>   if ir == 0:
>   # make first row white
>   string += "
> {w" + ""join(row) + "{n"
>   else:
>   string += "
> " + "".join(row)
>   print string
> 
>   


### fuzzy_import_from_module

```python
fuzzy_import_from_module(path, variable, default=None, defaultpaths=None)
```
**Source:** [evennia/utils/utils.py#L899](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L899)

> Import a variable based on a fuzzy path. First the literal
> path will be tried, then all given defaultdirs will be
> prepended to see a match is found.
> 
> path - full or partial python path
> variable - name of variable to import from module
> defaultpaths - an iterable of python paths to attempt
>   in order if importing directly from
>   path does not work.


### get_evennia_pids

```python
get_evennia_pids()
```
**Source:** [evennia/utils/utils.py#L1114](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1114)

> Get the currently valids PIDs (Process IDs) of the Portal and Server
> by trying to access an PID file. This can be used to determine if we
> are in a subprocess by something like
> 
> self_pid = os.getpid()
> server_pid, portal_pid = get_evennia_pids()
> is_subprocess = self_pid not in (server_pid, portal_pid)


### get_evennia_version

```python
get_evennia_version()
```
**Source:** [evennia/utils/utils.py#L307](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L307)

> 


### has_parent

```python
has_parent(basepath, obj=None)
```
**Source:** [evennia/utils/utils.py#L735](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L735)

> Checks if basepath is somewhere in objs parent tree.


### host_os_is

```python
host_os_is(osname=None)
```
**Source:** [evennia/utils/utils.py#L295](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L295)

> Check to see if the host OS matches the query.
> Common osnames are
>   posix
>   nt


### inherits_from

```python
inherits_from(obj, parent=None)
```
**Source:** [evennia/utils/utils.py#L492](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L492)

> Takes an object and tries to determine if it inherits at any distance
> from parent. What differs this function from e.g. isinstance()
> is that obj may be both an instance and a class, and parent
> may be an instance, a class, or the python path to a class (counting
> from the evennia root directory).


### init_new_player

```python
init_new_player(player=None)
```
**Source:** [evennia/utils/utils.py#L972](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L972)

> Helper method to call all hooks, set flags etc on a newly created
> player (and potentially their character, if it exists already)


### is_iter

```python
is_iter(iterable=None)
```
**Source:** [evennia/utils/utils.py#L36](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L36)

> Checks if an object behaves iterably. However,
> strings are not accepted as iterable (although
> they are actually iterable), since string iterations
> are usually not what we want to do with a string.


### list_to_string

```python
list_to_string(inlist, endsep="and", addquote=False)
```
**Source:** [evennia/utils/utils.py#L119](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L119)

> This pretty-formats a list as string output, adding
> an optional alternative separator to the second to last entry.
> If addquote is True, the outgoing strings will be surrounded by quotes.
> 
> #### Examples:
> no endsep:
>   [1,2,3] -> '1, 2, 3'
> with endsep=='and':
>   [1,2,3] -> '1, 2 and 3'
> with addquote and endsep
>   [1,2,3] -> '"1", "2" and "3"'


### make_iter

```python
make_iter(obj=None)
```
**Source:** [evennia/utils/utils.py#L52](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L52)

> Makes sure that the object is always iterable.


### mod_import

```python
mod_import(module=None)
```
**Source:** [evennia/utils/utils.py#L746](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L746)

> A generic Python module loader.
> 
> #### Args:
>   module - this can be either a Python path (dot-notation like
>   evennia.objects.models), an absolute path
>   (e.g. /home/eve/evennia/evennia/objects.models.py)
>   or an already imported module object (e.g. models)
> #### Returns:
>   an imported module. If the input argument was already a model,
>   this is returned as-is, otherwise the path is parsed and imported.
> Error:
>   returns None. The error is also logged.


### class_from_module

```python
class_from_module(path, defaultpaths=None)
```
**Source:** [evennia/utils/utils.py#L923](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L923)

> Return a class from a module, given the module's path. This is
> primarily used to convert db_typeclass_path:s to classes.
> 
> if a list of defaultpaths is given, try subsequent runs by
> prepending those paths to the given path.


### pad

```python
pad(text, width=78, align="c", fillchar=" ")
```
**Source:** [evennia/utils/utils.py#L74](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L74)

> Pads to a given width, align is one of c,l,r
> and fillchar defaults to the empty string


### pypath_to_realpath

```python
pypath_to_realpath(python_path, file_ending=".py")
```
**Source:** [evennia/utils/utils.py#L312](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L312)

> Converts a dotted Python path to an absolute path under the
> Evennia library directory or under the current game directory.
> 
> #### Args:
>  - **python_path** (str):  a dot-python path
>  - **file_ending** (str):  a file ending, including the period.
> 
> #### Returns:
>  - **abspaths** (list of str):  The two absolute paths created by prepending
>   EVENNIA_DIR and GAME_DIR respectively. These are checked for
>   existence before being returned, so this may be an empty list.


### random_string_from_module

```python
random_string_from_module(module=None)
```
**Source:** [evennia/utils/utils.py#L893](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L893)

> Returns a random global string from a module


### run_async

```python
run_async(to_execute=None, *args, **kwargs)
```
**Source:** [evennia/utils/utils.py#L604](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L604)

> Runs a function or executes a code snippet asynchronously.
> 
> Inputs:
> to_execute (callable) - if this is a callable, it will
>   be executed with *args and non-reserver *kwargs as
>   arguments.
>   The callable will be executed using ProcPool, or in
>   a thread if ProcPool is not available.
> 
> reserved kwargs:
>   'at_return' -should point to a callable with one argument.
>   It will be called with the return value from
>   to_execute.
>   'at_return_kwargs' - this dictionary which be used as keyword
>   arguments to the at_return callback.
>   'at_err' - this will be called with a Failure instance if
>   there is an error in to_execute.
>   'at_err_kwargs' - this dictionary will be used as keyword
>   arguments to the at_err errback.
> 
> *args   - these args will be used
>   as arguments for that function. If to_execute is a string
>   *args are not used.
> *kwargs - these kwargs will be used
>   as keyword arguments in that function. If a string, they
>   instead are used to define the executable environment
>   that should be available to execute the code in to_execute.
> 
> run_async will relay executed code to a thread or procpool.
> 
> Use this function with restrain and only for features/commands
> that you know has no influence on the cause-and-effect order of your
> game (commands given after the async function might be executed before
> it has finished). Accessing the same property from different threads
> can lead to unpredicted behaviour if you are not careful (this is called a
> "race condition").
> 
> Also note that some databases, notably sqlite3, don't support access from
> multiple threads simultaneously, so if you do heavy database access from
> your to_execute under sqlite3 you will probably run very slow or even get
> tracebacks.


### server_services

```python
server_services()
```
**Source:** [evennia/utils/utils.py#L518](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L518)

> Lists all services active on the Server. Observe that
> since services are launced in memory, this function will
> only return any results if called from inside the game.


### string_from_module

```python
string_from_module(module, variable=None, default=None)
```
**Source:** [evennia/utils/utils.py#L877](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L877)

> This is a wrapper for variable_from_module that requires return
> value to be a string to pass. It's primarily used by login screen.
> if variable is not set, returns a list of all string variables in
> module


### string_partial_matching

```python
string_partial_matching(alternatives, inp, ret_index=True)
```
**Source:** [evennia/utils/utils.py#L1028](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1028)

> Partially matches a string based on a list of alternatives. Matching
> is made from the start of each subword in each alternative. Case is not
> important. So e.g. "bi sh sw" or just "big" or "shiny" or "sw" will match
> "Big shiny sword". Scoring is done to allow to separate by most common
> demoninator. You will get multiple matches returned if appropriate.
> 
> Input:
>   alternatives (list of str) - list of possible strings to match
>   inp (str) - search criterion
>   ret_index (bool) - return list of indices (from alternatives
>   array) or strings
> #### Returns:
>   list of matching indices or strings, or an empty list


### string_similarity

```python
string_similarity(string1, string2=None)
```
**Source:** [evennia/utils/utils.py#L984](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L984)

> This implements a "cosine-similarity" algorithm as described for example in
>   Proceedings of the 22nd International Conference on Computation
>   Linguistics (Coling 2008), pages 593-600, Manchester, August 2008
> The measure-vectors used is simply a "bag of words" type histogram
> (but for letters).
> 
> The function returns a value 0...1 rating how similar the two strings
> are. The strings can contain multiple words.


### string_suggestions

```python
string_suggestions(string, vocabulary, cutoff=0.6, maxnum=3)
```
**Source:** [evennia/utils/utils.py#L1007](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1007)

> Given a string and a vocabulary, return a match or a list of suggestsion
> based on string similarity.
> 
> #### Args:
>   string (str)- a string to search for
>   vocabulary (iterable) - a list of available strings
>   cutoff (int, 0-1) - limit the similarity matches (higher, the more
>   exact is required)
>   maxnum (int) - maximum number of suggestions to return
> #### Returns:
>   list of suggestions from vocabulary (could be empty if there are
>   no matches)


### strip_control_sequences

```python
strip_control_sequences(string=None)
```
**Source:** [evennia/utils/utils.py#L1207](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1207)

> remove non-print text sequences from string.


### time_format

```python
time_format(seconds, style=0)
```
**Source:** [evennia/utils/utils.py#L174](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L174)

> Function to return a 'prettified' version of a value in seconds.
> 
> Style 0: 1d 08:30
> Style 1: 1d
> Style 2: 1 day, 8 hours, 30 minutes
> Style 3: 1 day, 8 hours, 30 minutes, 10 seconds


### to_str

```python
to_str(obj, encoding="utf-8", force_string=False)
```
**Source:** [evennia/utils/utils.py#L420](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L420)

> This encodes a unicode string back to byte-representation,
> for printing, writing to disk etc. Note that non-string
> objects are let through without modification - this is
> required e.g. for Attributes. Use force_string to force
> conversion of objects to strings.


### to_unicode

```python
to_unicode(obj, encoding="utf-8", force_string=False)
```
**Source:** [evennia/utils/utils.py#L385](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L385)

> This decodes a suitable object to the unicode format. Note that
> one needs to encode it back to utf-8 before writing to disk or
> printing. Note that non-string objects are let through without
> conversion - this is important for e.g. Attributes. Use
> force_string to enforce conversion of objects to string. .


### uses_database

```python
uses_database(name="sqlite3")
```
**Source:** [evennia/utils/utils.py#L534](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L534)

> Checks if the game is currently using a given database. This is a
> shortcut to having to use the full backend name
> 
> name - one of 'sqlite3', 'mysql', 'postgresql_psycopg2' or 'oracle'


### validate_email_address

```python
validate_email_address(emailaddress=None)
```
**Source:** [evennia/utils/utils.py#L452](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L452)

> Checks if an email address is syntactically correct.
> 
> (This snippet was adapted from
> http://commandline.org.uk/python/email-syntax-check.)


### variable_from_module

```python
variable_from_module(module, variable=None, default=None)
```
**Source:** [evennia/utils/utils.py#L835](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L835)

> Retrieve a variable or list of variables from a module. The variable(s)
> must be defined globally in the module. If no variable is given (or a
> list entry is None), all global variables are extracted from the module.
> 
> If module cannot be imported or given variable not found, default
> is returned.
> 
> #### Args:
>   module (string or module)- python path, absolute path or a module
>   variable (string or iterable) - single variable name or iterable of
>   variable names to extract
>   default (string) - default value to use if a variable fails
>   to be extracted. Ignored if variable is not given
> #### Returns:
>   a single value or a list of values depending on the type of
>   'variable' argument. Errors in lists are replaced by the
>   'default' argument.


### wildcard_to_regexp

```python
wildcard_to_regexp(instring=None)
```
**Source:** [evennia/utils/utils.py#L149](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L149)

> Converts a player-supplied string that may have wildcards in it to regular
> expressions. This is useful for name matching.
> 
> instring: (string) A string that may potentially contain wildcards (* or ?).


### wrap

```python
wrap(text, width=78, indent=0)
```
**Source:** [evennia/utils/utils.py#L57](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L57)

> Safely wrap text to a certain number of characters.
> 
> text: (str) The text to wrap.
> width: (int) The number of characters to wrap to.
> indent: (int) How much to indent new lines (the first line
>   will not be indented)



-------------------

## lazy_property

**Source:** [evennia/utils/utils.py#L1171](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1171)

> Delays loading of property until first access. Credit goes to
> the Implementation in the werkzeug suite:
> http://werkzeug.pocoo.org/docs/utils/#werkzeug.utils.cached_property
> 
> This should be used as a decorator in a class and is in Evennia
> mainly used to lazy-load handlers:
> 
>   @lazy_property
>   def attributes(self):
>   return AttributeHandler(self)
> 
> Once initialized, the AttributeHandler will be available
> as a property "attributes" on the object.

### `__init__`

```python
__init__(self, func, name=None, doc=None)
```
**Source:** [evennia/utils/utils.py#L1188](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1188)

> Store all properties for now









