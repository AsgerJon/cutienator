"""
MetaCute provides the general 'metaclass' for the 'cutienator' library.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import threading
from types import FunctionType
from typing import TYPE_CHECKING

from worktoy.dispatch import Dispatcher
from worktoy.mcls import ABCMeta
from worktoy.waitaminute import MissingVariable, TypeException

from . import CuteSpace, EldritchError
from ._signal import Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Mapping, Optional, Tuple

  #  A placeholder, and where it is bound: a class or a module, and the
  #  name.
  WaitingField = Tuple[type, Any, str]


class MetaCute(ABCMeta):
  """
  MetaCute provides the general 'metaclass' for the 'cutienator' library.
  It makes every cute class, and so it is the one place that sees each
  of them the moment it exists.

  Qt has classes that name each other. 'QObject::moveToThread' takes a
  'QThread', and 'QThread' is built on 'QObject'. In C++ the line
  'class QThread;' says that a class of that name is coming. In Python
  '@overload(QThread)' needs a class, and 'QThread' cannot be made before
  'QObject'. worktoy's 'WAIT' is our 'class QThread;': read through this
  metaclass, 'MetaCute.WAIT['QThread']' gives the class 'QThread' once it
  is made, and until then a placeholder, a class standing for it that
  '@overload' takes. The package 'cutienator.cute' has it as 'WAIT':

    if TYPE_CHECKING:
      from . import QThread
    else:
      QThread = WAIT['QThread']       # the class files bind theirs so

    class QObject(CuteMixin, metaclass=MetaCute):

      @overload(QThread)
      def moveToThread(self, thread: QThread) -> bool:
        ...

    class QThread(QObject):            # later, in a file of its own
      ...

    QObject().moveToThread(QThread())  # works from here on

  Terms
  -----

  - The late class is the class a 'WAIT' names: 'QThread' above. The
    waiting class is the class whose signature names it: 'QObject'.
  - The late name of a class is the name it goes by, which a 'WAIT'
    names: the name Qt has for it, with dots for '::', as
    'Qt3DCore.QEntity'; where two parts of Qt have a class of the name,
    its part before a colon, as 'QtCharts:QBarSeries'. A class of a
    program goes by the name of its class statement.
  - A waiting field is a name bound to a placeholder: at the top of the
    file of a cute class, as 'QThread' above, or in the body of a cute
    class.
  - A dispatcher is the one object worktoy puts at an overloaded name,
    which picks the function for each call.

  You provide
  -----------

  Nothing here. You write 'metaclass=MetaCute' on a cute class that is
  built on no other cute class. The dev tooling writes the late-class
  lines of the class files, and the table of late names of each part
  of Qt into the package of the part, as '__late_names__'.

  What happens, step by step
  --------------------------

  1. 'WAIT['QThread']' gives the placeholder of the name, the same one
     each time, since no class going by 'QThread' is made yet.
  2. 'QObject' is made. worktoy puts the signature naming the
     placeholder on record, and holds the class to an '@abstract'
     overload at it as to any other. As 'QObject' is made, this
     metaclass notes the waiting fields of its body and of its file.
  3. 'QThread' is made. worktoy asks 'getLateName' which name it goes
     by, and puts it in the place of every placeholder of that name in
     the signatures of 'QObject' and of every class built on it; each
     dispatcher is compiled again at its next call. Then this metaclass
     binds 'QThread' at every waiting field of that placeholder, so a
     function or a class body reading the name 'QThread' there reads
     the class itself from now on.

  All of it runs as the class statement of the late class ends, before
  the class can have a single object. So the first object of the late
  class there ever is already finds every signature that waited for it.
  That holds however the object comes to be: a cute function that gives
  an object of a class its file did not bring in brings in the file of
  that class itself, before it makes the object. A call that reaches a
  signature still waiting, as a cursor shape given to 'setCursor', which
  takes a 'QCursor' C++ would make of it, has the late class made by the
  door of 'CuteSpace' and is tried again.

  What to expect
  --------------

  - '__prepare__' gives the body of every cute class a 'CuteSpace' to
    run in.
  - Before the late class is made, a signature naming it takes no call:
    nothing is an object of the placeholder. A name whose every
    signature waits refuses every call with 'DispatchException'. A
    class that inherits an '@abstract' overload at a placeholder and
    does not write it is refused with 'MissingImplementation', before
    and after the late class is made.
  - A waiting field holds the placeholder until the late class is made,
    and the class from then on. A placeholder bound anywhere else, as
    in a module with no cute class, stays the placeholder: read it
    through 'findLateClass'.
  - 'getWaiting' names what is waited for and is not made. After every
    cute class of a program is imported it should be empty.
  - A class goes by the late name 'getLateName' gives. A class
    statement in the package of a part of Qt whose body says otherwise,
    in its own '__qt_class__' and '__qt_part__', is refused: the table
    of the package is out of date.
  - A late name belongs to one class. A second class of a late name
    some 'WAIT' names is refused with 'DuplicateLateClass', on the line
    of its class statement. A class of a program that is built on a
    cute class must not go by the name of a class of Qt.
  - A stand-in, which 'UnsupportedMeta' makes, is no cute class: a
    'WAIT' for its class waits on.
  - A class of a program that writes anything but a 'Signal' of its own
    at the name of a signal of Qt it inherits, as 'def finished(self)'
    or a 'property' in a class built on 'QThread', is refused with
    'TypeError', on the line of its class statement: it would stand in
    the place of the signal.
  - One record of waiting fields serves every cute class in the
    program, also the classes of a metaclass based on this one. It is
    read and changed under one lock, so a waiting field noted in one
    thread while its late class is made in another is bound all the
    same.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPlaceholderName(value: Any) -> Optional[str]:
    """
    Gives the name a placeholder of 'WAIT' stands for, as its 'WAIT'
    wrote it, as 'QThread'; None for anything else, a class made
    included.

    worktoy has no word of its own for telling a placeholder, so it is
    told here by what the placeholder holds itself, as worktoy's
    '_WaitingMeta' says of it: '__late_name__' and '__late_scope__'.
    """
    if not isinstance(value, type):
      return None
    held = type.__getattribute__(value, '__dict__')
    lateName = held.get('__late_name__', None)
    if not isinstance(lateName, str) or '__late_scope__' not in held:
      return None
    return lateName

  @staticmethod
  def findLateClass(value: Any) -> Any:
    """
    Gives the class a placeholder of 'WAIT' stands for once it is made,
    and the placeholder until then; anything else as it is.

    A placeholder read before its class was made and kept, as one bound
    in a module with no cute class, is still the placeholder after. This
    gives what it stands for.
    """
    if MetaCute.findPlaceholderName(value) is None:
      return value
    held = type.__getattribute__(value, '__dict__')
    late = held.get('__late_class__', None)
    return value if late is None else late

  @staticmethod
  def _findPartPackage(module: str) -> Any:
    """Gives the package a module of a part of Qt is a file of, once it
    is brought in: the package of the part, as 'cutienator.QtCore' for
    'cutienator.QtCore._q_object', or the package of a namespace inside
    it, as 'cutienator.QtQmlCompiler.QQmlSA' for
    'cutienator.QtQmlCompiler.QQmlSA._binding'. None for a module of no
    part."""
    package = module.rpartition('.')[0]
    words = package.split('.')
    if len(words) < 2 or words[0] != 'cutienator' or (
        not words[1].startswith('Qt')):
      return None
    return sys.modules.get(package, None)

  @staticmethod
  def _lastOf(lateName: str) -> str:
    """Gives the last part of a late name, after the last dot, which a
    'WAIT' names a class by however much of its name it writes:
    'QEntity' of 'Qt3DCore.QEntity'."""
    return lateName.rpartition('.')[2]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  'MetaCute.__call__' hands on to worktoy's, which calls the
  #  '__class_call__' of a class that has one.
  __chained_hooks__: tuple = ('__class_call__',)

  #  The classes of Qt a class of a program may be built on beside another
  #  class of Qt: Python answers for them, or hands Qt an object made for
  #  the purpose, so they need no part in the C++ object; see
  #  '_checkHalves'.
  __beside_classes__: tuple = (
      'QDBusContext', 'QGrpcCancelInterceptor', 'QGrpcFinishedInterceptor',
      'QGrpcInitialMetadataInterceptor', 'QGrpcMessageReceivedInterceptor',
      'QGrpcStartInterceptor', 'QGrpcTrailingMetadataInterceptor',
      'QGrpcWriteMessageInterceptor', 'QGrpcWritesDoneInterceptor',
  )

  #  Fallback Variables

  #  Private Variables
  #  Kept on 'MetaCute' itself and read off it by name, so a metaclass
  #  based on this one shares them. The waiting fields, by the last part
  #  of the name of their placeholder; see '_lastOf'.
  __waiting_fields__: Optional[Dict[str, List[WaitingField]]] = None
  #  Every cute class made so far, by its late name; see
  #  '_getMadeClasses'.
  __made_classes__: Optional[Dict[str, type]] = None
  #  Held while the record of waiting fields, or the table of the
  #  classes made, is made, read or changed. A field noted after its
  #  late class settled its fields would wait for good; see
  #  '_noteFields' and '_settleFields'.
  __fields_lock__ = threading.RLock()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getWaitingFields(mcls) -> Dict[str, List[WaitingField]]:
    """Gives the one record of waiting fields, making it if need be."""
    with MetaCute.__fields_lock__:
      if MetaCute.__waiting_fields__ is None:
        MetaCute.__waiting_fields__ = dict()
      return MetaCute.__waiting_fields__

  @classmethod
  def _getMadeClasses(mcls) -> Dict[str, type]:
    """
    Gives every cute class made so far, by its late name, the one made
    last where two go by one name: for code that looks a class up by the
    name C++ gives it without waiting for it, as QHttpServerRouterRule
    reads the annotations of a handler of Python. A 'WAIT' would give a
    placeholder for a name no class has, and wait for it from then on,
    and worktoy gives no lookup that does not wait.
    """
    with MetaCute.__fields_lock__:
      if MetaCute.__made_classes__ is None:
        MetaCute.__made_classes__ = dict()
      return MetaCute.__made_classes__

  @classmethod
  def getLateName(
      mcls,
      name: str,
      module: str,
      qualname: str,
      **kwargs,
  ) -> str:
    """
    Gives the name a class goes by, its late name, which a 'WAIT'
    names it by: for a class of the package of a part of Qt, as
    'cutienator.Qt3DCore', what the table of that package,
    '__late_names__', says for its file and its qualified name, as
    'Qt3DCore.QEntity' for 'QEntity' of '_q_entity'; for a class of the
    package of a namespace inside a part, as
    'cutienator.QtQmlCompiler.QQmlSA', what the table of that package
    says, as 'QQmlSA.Binding' for 'Binding' of '_binding'; for
    any other class, and a class the table does not name, the name of
    its class statement.

    worktoy asks this as the body of a class binds '__qualname__',
    before any line of the body runs, and again once the class is made;
    see 'BaseMeta.getLateName'. The package of a part is brought in
    before any file in it, so its table is there by then. PackageGenerator
    of the dev tooling writes the table, from the names the class files
    write into each body, '__qt_class__' and '__qt_part__'; '__new__'
    checks the two agree.

    Parameters
    ----------

    name : str
      The name of the class statement, as 'QEntity'.

    module : str
      The module of the class, as
      'cutienator.Qt3DCore._q_entity'.

    qualname : str
      The qualified name of the class, as 'QEntity', or 'QFont.Tag' for a
      class written inside another.

    **kwargs
      The keywords of the class statement, which say nothing here.

    Returns
    -------

    str
      The late name.

    Raises
    ------

    MissingVariable
      The class is of the package of a part of Qt, and the package has
      no table: it was written before there were any, and PackageGenerator
      writes it again.
    """
    holder = mcls._findPartPackage(module)
    if holder is None:
      return name
    table = vars(holder).get('__late_names__', None)
    if table is None:
      raise MissingVariable(holder, '__late_names__', dict)
    return table.get((module.rpartition('.')[2], qualname), name)

  def isEldritch(cls) -> bool:
    """
    Says whether the class is an eldritch class: a class of Qt's public
    API that a program may use and may not make, since Qt alone makes
    its objects and hands them out, as 'QPaintEngineState' and
    'QTextItem', which QPainter makes for a paint engine. Calling such
    a class raises 'EldritchError'; see '__call__'.

    Provided by the class, as '__eldritch_class__ = True' in its body. A
    class built on an eldritch class is one too, unless its own body
    says '__eldritch_class__ = False'.

    Raises
    ------

    TypeException
      '__eldritch_class__' is no 'bool'.
    """
    eldritch = False
    for holder in cls.__mro__:
      if '__eldritch_class__' in holder.__dict__:
        eldritch = holder.__dict__['__eldritch_class__']
        break
    if not isinstance(eldritch, bool):
      raise TypeException('__eldritch_class__', eldritch, bool)
    return eldritch

  def getClassInfo(cls) -> Dict[str, str]:
    """
    Gives the class infos of a class, by name, as Qt's 'Q_CLASSINFO'
    gives a class of C++: those of the classes it is built on, then its
    own, so its own win. Its own are kept in its '__class_info__'; see
    'setClassInfo'.

      Notes.getClassInfo()   # {'D-Bus Interface': 'org.example.Notes'}
    """
    found = {}  # type: Dict[str, str]
    for holder in reversed(cls.__mro__):
      found.update(vars(holder).get('__class_info__', None) or {})
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setClassInfo(cls, info: Mapping[str, str]) -> None:
    """
    Gives a class class infos, by name, joined to those it has, as Qt's
    'Q_CLASSINFO' gives a class of C++. The class statement gives them
    as its keywords, before the method list is made; see
    '_findClassInfo'. Given here after the class is made, as
    '@ClassInfo' over the class statement gives them, the method list of
    the class is made again with them. Qt reads them from the method
    list: QtDBus reads 'D-Bus Interface' as the name of the interface an
    object of the class offers on the bus.

    A call that raises leaves the class as it was: its class infos and
    its method list.

    Raises
    ------

    TypeException
      A name or value is not text.

    TypeError
      The class is one of Qt.

    ValueError
      A class info its line of the method list cannot hold; see
      'Signal.writeInfoLines'.
    """
    if '__qt_class__' in vars(cls):
      infoSpec = """'%s' is a class of Qt, whose class infos moc
      wrote."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    for key, value in info.items():
      if not isinstance(key, str):
        raise TypeException('name', key, str)
      if not isinstance(value, str):
        raise TypeException(key, value, str)
    had = '__class_info__' in vars(cls)
    old = vars(cls).get('__class_info__', None)
    own = dict(old or {})
    own.update(info)
    Signal.writeInfoLines(cls.__name__, own)
    held = Signal.__class_lists__.pop(cls, None)
    #  The lists built on what objects tell Qt are made anew too.
    Signal.__based_lists__.pop(cls, None)
    type.__setattr__(cls, '__class_info__', own)
    try:
      Signal.settleClass(cls)
    except BaseException:
      #  Refused: the class infos and the method list it had, back.
      if had:
        type.__setattr__(cls, '__class_info__', old)
      else:
        type.__delattr__(cls, '__class_info__')
      Signal.__class_lists__.pop(cls, None)
      if held is not None:
        Signal.__class_lists__[cls] = held
      raise

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def __prepare__(mcls, name: str, bases: tuple, **kwargs) -> CuteSpace:
    """
    Gives the namespace the body of a cute class runs in: a new
    'CuteSpace'.

    Python calls this at every class statement of a cute class, before
    the body runs. You never call it.
    """
    return CuteSpace(mcls, name, bases, **kwargs)

  def __call__(cls, *args, **kwargs) -> Any:
    """
    Makes an object of a cute class, as calling any class does, and
    refuses for an eldritch class; see 'isEldritch'. No keyword of the
    call overrides the refusal.

    An object Qt hands to a program is given its cute object by
    'CuteMixin._cuteAt', which makes it by 'cls.__new__(cls)' and calls
    no class, so it is never refused.

    Raises
    ------

    EldritchError
      The class is eldritch.
    """
    if cls.isEldritch():
      raise EldritchError(cls)
    return super().__call__(*args, **kwargs)

  def __new__(mcls, name: str, bases: tuple, space: Any, **kwargs) -> Any:
    """
    Makes a cute class, after checking that a class statement of the
    package of a part of Qt goes by the name its body says.

    Python calls this at the end of every class statement of a cute
    class. You never call it.

    Raises
    ------

    TypeError
      The body says, in its own '__qt_class__' and '__qt_part__', that
      the class goes by another late name than the table of its package
      gives; see 'getLateName'.
    """
    if isinstance(space, CuteSpace):
      mcls._checkLateName(name, space, **kwargs)
    return super().__new__(mcls, name, bases, space, **kwargs)

  def __init__(cls, name: str, bases: tuple, space: Any, **kwargs) -> None:
    """
    Runs when a cute class has just been made: puts its signals in
    place, notes its waiting fields, binds the class at every waiting
    field that waited for it, and notes it by its late name; see
    '_getMadeClasses'.

    Python calls this at the end of every class statement of a cute
    class. You never call it. worktoy has done all it does for any
    class by then, and has put the class in the place of each
    placeholder of its name in the signatures that named one.

    Parameters
    ----------

    name : str
      The name of the class just made.

    bases : tuple
      The classes it is built on, as the class statement names them.

    space : Any
      The 'CuteSpace' its body ran in.
    """
    super().__init__(name, bases, space, **kwargs)
    mcls = type(cls)
    mcls._checkHalves(cls)
    mcls._placeSignals(cls)
    mcls._noteFields(cls)
    lateName = mcls.getLateName(name, cls.__module__, cls.__qualname__,
                                **kwargs)
    mcls._settleFields(lateName)
    mcls._getMadeClasses()[lateName] = cls
    #  The class infos the class statement gives, before the method
    #  list is made, which holds them.
    info = mcls._findClassInfo(kwargs)
    if info:
      type.__setattr__(cls, '__class_info__', info)
    #  The extra method list of a class of a program with signals of
    #  its own, as moc writes the method list of a class of C++.
    Signal.settleClass(cls)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findClassInfo(kwargs: Dict[str, Any]) -> Dict[str, str]:
    """
    Gives the class infos a class statement gives as its keywords, as
    Qt's 'Q_CLASSINFO' gives them a class of C++:

      class HelloDesktop(QObject, **{'D-Bus Interface': 'org.example.Hi'}):
        ...

    Every keyword but those of worktoy, whose names begin with '_', as
    '_strictMRO', and 'trustMeBro'. A name with a space is given through
    '**', as Python allows. See 'setClassInfo'.

    Raises
    ------

    TypeException
      The value of such a keyword is not text.
    """
    info = {}  # type: Dict[str, str]
    for key, value in kwargs.items():
      if key.startswith('_') or key == 'trustMeBro':
        continue
      if not isinstance(value, str):
        raise TypeException(key, value, str)
      info[key] = value
    return info

  @staticmethod
  def _checkHalves(cls: type) -> None:
    """
    Refuses a class of a program built on two classes of Qt of which
    neither is built on the other, as 'class Worker(QObject, QRunnable)'.

    C++ gives an object of such a class a part for each. cutienator makes
    one C++ object, that of the first, and every function of the second
    would be run on its address: Qt then reads a QObject as a QRunnable.
    '__beside_classes__' names the classes of Qt that may stand second, as
    their cute functions need no C++ object of their own.

    Raises
    ------

    TypeError
      The class is built on two such classes.
    """
    if '__qt_class__' in cls.__dict__:
      return
    first = None
    for base in cls.__mro__[1:]:
      if '__qt_class__' not in base.__dict__:
        continue
      if first is None:
        first = base
      elif not issubclass(first, base) and (
          base.__name__ not in MetaCute.__beside_classes__):
        infoSpec = """'%s' is built on %s and on %s, two classes of Qt of
        which neither is built on the other. An object of it would be a C++
        %s alone, and what %s has would find none there. Build it on one of
        them, and give it an object of the other as an attribute."""
        info = infoSpec % (
            cls.__name__, first.__name__, base.__name__, first.__name__,
            base.__name__)
        raise TypeError(' '.join(info.split()))

  @staticmethod
  def _placeSignals(cls: type) -> None:
    """
    Puts a 'Signal' at each name a '__qt_signals__' of the class or of a
    class it is built on names, around the function emitting that signal
    of Qt that stands at the name in the class itself: worktoy gives
    each class a function of overloads of its own at every name it
    inherits one, so each class gets its own 'Signal' too. An eldritch
    signal, which Qt alone can emit in C++, gets one as well, around a
    function that emits through Qt's meta-object; see
    'Signal.emitThroughMeta'. A name the
    class only inherits a plain function or a 'Signal' at is left as it
    is.

    Raises
    ------

    TypeError
      A class of a program writes anything but a 'Signal' at the name of
      a signal of Qt it inherits; see '_checkSignalName'.
    """
    declaring = {}  # type: Dict[str, type]
    for holder in cls.__mro__:
      for name in type.__getattribute__(holder, '__dict__').get(
          '__qt_signals__', ()):
        declaring.setdefault(name, holder)
    for name, holder in declaring.items():
      emitting = type.__getattribute__(cls, '__dict__').get(name, None)
      MetaCute._checkSignalName(cls, name, holder)
      if not isinstance(emitting, (Dispatcher, staticmethod,
                                   FunctionType)):
        continue
      signal = Signal()
      signal.setEmitFunction(emitting)
      type.__setattr__(cls, name, signal)
      signal.__set_name__(cls, name)

  @staticmethod
  def _checkSignalName(cls: type, name: str, declaring: type) -> None:
    """
    Refuses a class of a program whose body writes anything but a
    'Signal' at the name of a signal of Qt it inherits, as 'finished' in
    a class built on 'QThread'. A function or overloads there, 'Signal'
    would emit through in the place of Qt's own, and the class could
    neither call it nor emit Qt's signal by it; anything else there, as
    a 'property', a 'functools.partial' or a value, stands in the place
    of the signal: both without a word.

    Passed are: a class of Qt, which names its class of Qt in its own
    '__qt_class__'; a class naming the signal in its own
    '__qt_signals__', which declares it as a class of Qt does; a class
    whose body holds nothing at the name; a function of overloads
    worktoy built for the class of what it inherits, its body declaring
    none at the name; and a 'Signal' of the class's own.

    Parameters
    ----------

    cls : type
      The class just made.

    name : str
      The name of the signal, as 'finished'.

    declaring : type
      The class whose own '__qt_signals__' names the signal first along
      the classes 'cls' is built on, as 'QThread'.

    Raises
    ------

    TypeError
      The class writes anything but a 'Signal' at the name.
    """
    held = type.__getattribute__(cls, '__dict__')
    if '__qt_class__' in held or name in held.get('__qt_signals__', ()):
      return
    if name not in held:
      return
    value = held[name]
    if isinstance(value, Signal):
      return
    if isinstance(value, Dispatcher):
      if not cls.getNamespace().hasOverloads(name):
        return
    infoSpec = """The class '%s' writes %s at '%s', the name of a signal
    of Qt it inherits from '%s'. A signal of Qt is connected to and
    emitted, never written: give it another name."""
    if isinstance(value, (Dispatcher, staticmethod, classmethod,
                          FunctionType)):
      what = 'a function'
    else:
      what = "a '%s'" % type(value).__name__
    qtName = type.__getattribute__(declaring, '__dict__').get(
        '__qt_class__', declaring.__qualname__)
    info = infoSpec % (cls.__qualname__, what, name, qtName)
    raise TypeError(' '.join(info.split()))

  @staticmethod
  def _getKnownName(name: str, space: Any) -> str:
    """
    Gives the late name the body of a class says it goes by: the dotted
    name of its own '__qt_class__', as 'Qt3DCore.QEntity', and before
    it its own '__qt_part__', which only a class whose name another part
    of Qt has as well says, as 'QtCharts:QBarSeries'. A class without
    its own '__qt_class__', as one a program builds on a cute class,
    which inherits that and is not the class of Qt, goes by its name.
    """
    qtName = dict.get(space, '__qt_class__', None)
    known = qtName.replace('::', '.') if isinstance(qtName, str) else name
    qtPart = dict.get(space, '__qt_part__', None)
    if isinstance(qtPart, str):
      known = '%s:%s' % (qtPart, known)
    return known

  @classmethod
  def _checkLateName(mcls, name: str, space: Any, **kwargs) -> None:
    """
    Refuses a class statement of the package of a part of Qt whose body
    says it goes by another late name than 'getLateName' gives, from
    the table of the package. Such a class would wait for nothing and
    settle nothing it should, without a word. A class without its own
    '__qt_class__', and a class of no package of a part, go by the
    name of their statement and are not checked.

    Raises
    ------

    TypeError
      The two names differ.
    """
    if not isinstance(dict.get(space, '__qt_class__', None), str):
      return
    module = dict.get(space, '__module__', None)
    qualname = dict.get(space, '__qualname__', None)
    if not isinstance(module, str) or not isinstance(qualname, str):
      return
    if mcls._findPartPackage(module) is None:
      return
    lateName = mcls.getLateName(name, module, qualname, **kwargs)
    known = mcls._getKnownName(name, space)
    if lateName == known:
      return
    infoSpec = """The class '%s' of '%s' says in its body that it goes by
    '%s', and the table of late names of its package gives '%s'. The
    table, '__late_names__', is out of date: PackageGenerator writes the
    package again."""
    info = infoSpec % (qualname, module, known, lateName)
    raise TypeError(' '.join(info.split()))

  @classmethod
  def _noteFields(mcls, cls: type) -> None:
    """
    Notes the waiting fields of a class just made: each name of its
    body and of its module bound to a placeholder. A placeholder whose
    class is made by now is replaced at its name at once.

    The look at whether the late class is made, and the noting of the
    field, happen under the lock '_settleFields' holds. worktoy settles
    a placeholder before the thread making its late class comes to
    '_settleFields', so the field is either bound here or found there.
    """
    holders = [cls]
    module = sys.modules.get(cls.__module__, None)
    if module is not None:
      holders.append(module)
    for holder in holders:
      for fieldName, value in [*vars(holder).items()]:
        if mcls.findPlaceholderName(value) is None:
          continue
        with MetaCute.__fields_lock__:
          late = mcls.findLateClass(value)
          if late is not value:
            mcls._bindField((value, holder, fieldName), late)
            continue
          mcls._addField((value, holder, fieldName))

  @classmethod
  def _addField(mcls, waitingField: WaitingField) -> None:
    """Adds a waiting field to the record, once."""
    placeholder, holder, fieldName = waitingField
    lastName = mcls._lastOf(mcls.findPlaceholderName(placeholder))
    with MetaCute.__fields_lock__:
      held = mcls._getWaitingFields().setdefault(lastName, [])
      for one, other, name in held:
        if one is placeholder and other is holder and name == fieldName:
          return
      held.append(waitingField)

  @classmethod
  def _settleFields(mcls, lateName: str) -> None:
    """
    Binds each late class made by now at every waiting field of a
    placeholder whose name ends as a late name does, and takes those
    fields off the record. worktoy has put the class in the place of
    the placeholder in the signatures by then.

    The record is read and changed under one lock, which '_noteFields'
    holds as well; see there.
    """
    lastName = mcls._lastOf(lateName)
    with MetaCute.__fields_lock__:
      waitingFields = mcls._getWaitingFields()
      held = waitingFields.get(lastName, None)
      if not held:
        return
      waiting = []  # type: List[WaitingField]
      for waitingField in held:
        late = mcls.findLateClass(waitingField[0])
        if late is waitingField[0]:
          waiting.append(waitingField)
          continue
        mcls._bindField(waitingField, late)
      if waiting:
        waitingFields[lastName] = waiting
      else:
        waitingFields.pop(lastName, None)

  @staticmethod
  def _bindField(waitingField: WaitingField, late: type) -> None:
    """
    Puts a late class in the place of its placeholder at one waiting
    field, unless the name was bound to something else since.
    """
    placeholder, holder, fieldName = waitingField
    if vars(holder).get(fieldName, None) is not placeholder:
      return
    if isinstance(holder, type):
      type.__setattr__(holder, fieldName, late)
    else:
      setattr(holder, fieldName, late)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
