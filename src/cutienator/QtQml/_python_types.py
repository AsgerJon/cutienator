"""
PythonTypes holds the classes of a program that are types of QML.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import atexit
import ctypes
import inspect
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.meta import MissingImplementation

from ..cute import CuteMixin, Property, Signal, Slot
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple


class PythonTypes:
  """
  PythonTypes holds what 'qmlRegisterType', 'qmlRegisterUncreatableType',
  'qmlRegisterSingletonType' and 'qmlRegisterSingletonInstance' were
  handed. You never use it: those functions do.

  A class built on QObject, or on another class of Qt QML makes objects
  of, and beside it on QQmlParserStatus or QQmlPropertyValueSource, has QML
  call its 'classBegin' and 'componentComplete', or its 'setTarget'; see
  '_findPartCalls'. A class with a function 'qmlAttachedProperties' has
  attached properties, as 'Host.level: 5' in QML; see '_findAttached'.

  QML makes an object of a class of a program in memory of its own: C++
  comes here with the address, the class is called with no arguments, as
  'Page()' does, and the C++ object its '__init__' makes lies there. The
  object is QML's, which removes it; Python has its cute object for as long
  as the C++ object lives.

  A class registered, a function and an instance are kept for as long as
  the program runs, as QML keeps the type.
  """

  #  What C++ asks for by number: a class, or a class and the function
  #  making its one object, or None and the function making a value.
  __held_types__ = []  # type: List[Tuple[Any, Any]]
  #  What C++ calls, made as the first class is registered.
  __call_functions__ = None  # type: Any
  #  Each class of a program writing a function 'qmlAttachedProperties', by
  #  the number of the function, with the class of what it gives; how many
  #  there may be; and what C++ calls for them, made with the first.
  __attached_functions__ = []  # type: List[Tuple[type, type]]
  __attached_most__ = 0
  __attach_function__ = None  # type: Any
  #  The QJSValue last handed to C++, held until it is copied.
  __last_value__ = None  # type: Any

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def checkName(versionMajor: int, versionMinor: int, qmlName: str) -> None:
    """
    Looks at the version and the name a type is to have.

    Raises
    ------

    ValueError
      The name begins with no capital letter, so no QML text could use it,
      or Qt has no place for such a version, and would keep another one.
    """
    if not qmlName[:1].isupper():
      raise ValueError('A type of QML begins with a capital letter, not '
                       'as %r.' % qmlName)
    for number in (versionMajor, versionMinor):
      if not 0 <= number < 255:
        raise ValueError('The numbers of a version are 0 to 254, not %d.'
                         % number)

  @staticmethod
  def checkNumber(number: int, uri: str, qmlName: str) -> int:
    """
    Gives the number Qt gave a type.

    Raises
    ------

    ValueError
      It gave none.
    """
    if number < 0:
      raise ValueError('Qt takes no type %r of %r.' % (qmlName, uri))
    return number

  @classmethod
  def register(cls, type_: type, uri: str, versionMajor: int,
               versionMinor: int, qmlName: Optional[str],
               reason: Optional[str] = None) -> int:
    """
    Has a class be a type of QML, one QML makes objects of, or, with a
    reason, one it does not; with no name and no reason, one QML knows by
    no name, as 'qmlRegisterAnonymousType' (2026-12-19, the ledger's
    P130).

    Raises
    ------

    TypeException
      'type_' is not a class of a program built on QObject.

    NotImplementedError
      QML can make no object of a class built on that class of Qt yet.

    MissingImplementation
      An abstract method of the class is not written.

    ValueError
      Qt takes no type of that name there.
    """
    cls.checkName(versionMajor, versionMinor,
                  'Anonymous' if qmlName is None else qmlName)
    meta = cls._checkClass(type_)
    place, size, status = None, 0, ctypes.c_int(-1)
    parts = {}  # type: Dict[str, int]
    attached = cls._findAttached(type_)
    placing = type_._findPlacing()
    if reason is None:
      if placing is None:
        cls._refuseBase(type_)
      missing = type.__getattribute__(type_, '__missing_implementations__')
      if missing:
        raise MissingImplementation(type_, *missing)
      partName, name = placing
      ritual = getattr(
          Rituals.getOpened(partName), 'ritual_cute_place_%s' % name)
      place = ctypes.cast(ritual, ctypes.c_void_p).value
    if placing is not None:
      #  Where its parts lie is said of one QML makes no object of too: of a
      #  class registered twice, QML asks the type registered last.
      size = Rituals.callFrom(
          placing[0], 'ritual_cute_placed_size_%s' % placing[1],
          ctypes.addressof(status))
      parts = cls._findPartCalls(type_)
    cls._tellHeld(type_)
    return cls.checkNumber(Rituals.callFrom(
        'QtQml', 'ritual_cute_register_python_type', meta,
        Signal.findObjectType(type_)[0], cls._hold(type_, None), place, size,
        status.value,
        parts.get('classBegin', None),
        parts.get('componentComplete', None), parts.get('setTarget', None),
        *((-1, None) if attached is None else attached),
        CuteMixin._bytesOf(uri), versionMajor, versionMinor,
        None if qmlName is None else CuteMixin._bytesOf(qmlName),
        reason or ''), uri, qmlName)

  @staticmethod
  def findAttaching(type_: type) -> Optional[type]:
    """Gives the class of a program whose body writes the function
    'qmlAttachedProperties' of a class: the class itself, or the nearest it
    is built on; None where none does, as in a class built on
    QQmlComponent, whose own function is Qt's."""
    if not Signal._isQObjectClass(type_):
      return None
    for holder in type_._mainOrder():
      if '__qt_class__' in vars(holder):
        return None
      if CuteMixin._wroteItself(holder, 'qmlAttachedProperties'):
        return holder
    return None

  @classmethod
  def giveAttached(cls, type_: type, obj: Optional[Any],
                   create: bool) -> Optional[Any]:
    """
    Gives the attached object of a class of a program an object has, the
    one QML uses: what 'qmlAttachedPropertiesObject(Host, obj, create)'
    gives. None where 'obj' is None, and where there is none and 'create' is
    False, or its 'qmlAttachedProperties' gave None.

    Raises
    ------

    TypeError
      The 'qmlAttachedProperties' of the class says no class; see
      '_findAttached'.

    RuntimeError
      Qt has removed 'obj'.
    """
    from ..QtCore import QObject
    attached = cls._findAttached(type_)
    if obj is None:
      return None
    return QObject._cuteAt(Rituals.callFrom(
        'QtQml', 'ritual_cute_python_attached_of',
        obj._addressAs('QObject'), attached[0], create))

  @classmethod
  def registerSingleton(cls, type_: type, uri: str, versionMajor: int,
                        versionMinor: int, qmlName: str,
                        callback: Optional[Callable] = None,
                        instance: Optional[Any] = None) -> int:
    """
    Has a class be a type of QML with one object: the instance, or the one
    'callback' gives for an engine, or the class called.

    Raises
    ------

    TypeException
      'type_' is not a class of a program built on QObject, 'instance' is
      no object of it, or 'callback' can not be called.

    MissingImplementation
      An abstract method of the class is not written, and no function nor
      instance is there.

    ValueError
      Qt takes no type of that name there.
    """
    cls.checkName(versionMajor, versionMinor, qmlName)
    address = None
    if instance is not None:
      if not isinstance(type_, type) or not isinstance(instance, type_):
        raise TypeException('instance', instance, type_)
      address = instance._addressAs('QObject')
    meta = cls._checkClass(type_, address)
    if callback is None:
      callback = cls._callClass(type_)
      missing = type.__getattribute__(type_, '__missing_implementations__')
      if missing and instance is None:
        raise MissingImplementation(type_, *missing)
    elif not callable(callback):
      raise TypeException('callback', callback, type(len))
    cls._tellHeld(type_)
    number = cls.checkNumber(Rituals.callFrom(
        'QtQml', 'ritual_cute_register_python_singleton', meta,
        Signal.findObjectType(type_)[0],
        cls._hold(type_, instance or callback), address,
        CuteMixin._bytesOf(uri), versionMajor, versionMinor,
        CuteMixin._bytesOf(qmlName)), uri, qmlName)
    return number

  @classmethod
  def registerValue(cls, uri: str, versionMajor: int, versionMinor: int,
                    qmlName: str, callback: Callable) -> int:
    """
    Has a value of JavaScript be a singleton of QML, the one 'callback'
    gives for an engine.

    Raises
    ------

    TypeException
      'callback' can not be called.

    ValueError
      Qt takes no type of that name there.
    """
    cls.checkName(versionMajor, versionMinor, qmlName)
    if not callable(callback):
      raise TypeException('callback', callback, type(len))
    return cls.checkNumber(Rituals.callFrom(
        'QtQml', 'ritual_cute_register_script_singleton',
        cls._hold(None, callback), CuteMixin._bytesOf(uri), versionMajor,
        versionMinor, CuteMixin._bytesOf(qmlName)), uri, qmlName)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _tellHeld(type_: type) -> None:
    """
    Has QML know each class built on QObject a property of a class of a
    program holds, and what the properties of those hold in turn, where it
    does not yet: 'Host { shoe: Boot {} }' needs Shoe, on which Boot is
    built, though the program registers Boot alone. See
    'ritual_cute_qml_held_type' (by hand on 2026-12-23, the ledger's P254).
    """
    from ..QtCore import QObject
    waiting = [type_]
    for one in waiting:
      if '__qt_class__' in vars(one):
        continue
      for held in Property.findKnown(one).values():
        kind = held.getPropertyType(one)
        kind = getattr(kind, '__qml_list_of__', kind)
        if not isinstance(kind, type) or not issubclass(kind, QObject) or (
            kind in waiting):
          continue
        number, name = Signal.findObjectType(kind)
        if name == 'QObject*':
          continue
        waiting.append(kind)
        meta = Signal._findQtMethodList(kind) if (
            '__qt_class__' in vars(kind)) else Signal._findClassList(kind)[0]
        Rituals.callFrom('QtQml', 'ritual_cute_qml_held_type', meta, number)

  @staticmethod
  def _callClass(type_: type) -> Callable:
    """Gives the function making the one object of a class with no function
    of its own: the class, called with nothing."""
    return lambda _: type_()

  @staticmethod
  def _refuseBase(type_: type) -> None:
    """Says that a class is built on one QML can make no object of yet."""
    for holder in type_._mainOrder():
      if '__qt_class__' in vars(holder):
        break
    infoSpec = """QML can make no object of '%s' yet, as it is built on %s,
    which has no ritual for that. QObject has one, and so have the items and
    windows of QtQuick, the models, animations, validators and sockets of Qt,
    QThread, QProcess, QAction, QMediaPlayer, QWidget and others: a class
    built on QObject may hold an object of %s and hand on what QML needs."""
    info = infoSpec % (type_.__name__, holder.__name__, holder.__name__)
    raise NotImplementedError(' '.join(info.split()))

  @classmethod
  def _findAttached(cls, type_: type) -> Optional[Tuple[int, int]]:
    """
    Gives the number of the function 'qmlAttachedProperties' of a class of a
    program, written in it or in one it is built on, and the address of the
    method list of the class of what it gives; None for a class with no such
    function. A class built on another has the same attached objects, as in
    C++ (the ledger's P210).

      class Host(QObject):

        @staticmethod
        def qmlAttachedProperties(object: QObject) -> HostAttached:
          return HostAttached(object)

    Raises
    ------

    TypeError
      Its return hint names no class built on QObject, which QML has to know
      before there is an object.

    NotImplementedError
      That class is built on QQmlParserStatus or QQmlPropertyValueSource
      beside its class of Qt: QML would look for that in an object Python
      made, which has none.

    RuntimeError
      The program has more such functions than there are places for.
    """
    holder = cls.findAttaching(type_)
    if holder is None:
      return None
    given = cls._findAttachedClass(holder)
    if '__qt_class__' in vars(given):
      meta = Signal._findQtMethodList(given)
    else:
      if cls._findPartCalls(given):
        infoSpec = """'%s' is the class of attached objects, which the
        program makes, and is built on QQmlParserStatus or
        QQmlPropertyValueSource beside its class of Qt: only an object QML
        makes has such a part."""
        raise NotImplementedError(
            ' '.join((infoSpec % given.__name__).split()))
      meta = Signal._findClassList(given)[0]
    cls._tellHeld(given)
    for key, (known, _) in enumerate(cls.__attached_functions__):
      if known is holder:
        return key, meta
    if cls.__attach_function__ is None:
      cls._setAttach()
    key = len(cls.__attached_functions__)
    if key >= cls.__attached_most__:
      infoSpec = """A program has at most %d functions
      'qmlAttachedProperties', and '%s' brings one more."""
      info = infoSpec % (cls.__attached_most__, type_.__name__)
      raise RuntimeError(' '.join(info.split()))
    cls.__attached_functions__.append((holder, given))
    return key, meta

  @staticmethod
  def _findAttachedClass(holder: type) -> type:
    """
    Gives the class of attached objects the function
    'qmlAttachedProperties' a class writes says in its return hint, read
    where the function is written, a name the function finds around it
    included.

    Raises
    ------

    TypeError
      The hint is missing, cannot be read, or names no class built on
      QObject.
    """
    from ..QtCore import QObject
    function = vars(holder)['qmlAttachedProperties']
    forms = getattr(function, '_getSigFuncList', None)
    if forms is not None:
      #  Written under '@overload'.
      function = forms()[0][1]
    function = inspect.unwrap(getattr(function, '__func__', function))
    where = "what '%s.qmlAttachedProperties' gives" % holder.__name__
    space = dict(getattr(function, '__globals__', {}))
    code = getattr(function, '__code__', None)
    cells = getattr(function, '__closure__', None) or ()
    for name, cell in zip(getattr(code, 'co_freevars', ()), cells):
      try:
        space[name] = cell.cell_contents
      except ValueError:
        #  Not bound yet: the hint is not read by it then.
        continue
    space.setdefault(holder.__name__, holder)
    hint = Slot.readSignature(function).return_annotation
    hint = Slot._evalHint(hint, space, where)
    if isinstance(hint, type) and issubclass(hint, QObject):
      return hint
    infoSpec = """A return hint has to say %s, a class built on QObject, as
    'def qmlAttachedProperties(object: QObject) -> %sAttached': QML knows the
    properties by it."""
    info = infoSpec % (where, holder.__name__)
    raise TypeError(' '.join(info.split()))

  @classmethod
  def _setAttach(cls) -> None:
    """Hands C++ the function it asks for attached objects by."""
    function = ctypes.CFUNCTYPE(
        ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p)(cls._attach)
    cls.__attached_most__ = Rituals.callFrom(
        'QtQml', 'ritual_cute_set_python_attach',
        ctypes.cast(function, ctypes.c_void_p).value)
    cls.__attach_function__ = function
    atexit.register(
        Rituals.callFrom, 'QtQml', 'ritual_cute_set_python_attach', None)

  @staticmethod
  def _findPartCalls(type_: type) -> Dict[str, int]:
    """
    Gives the addresses of the functions of C by which QML calls what a
    class of a program writes of QQmlParserStatus and of
    QQmlPropertyValueSource, by name: for each of the two it is built on
    beside its class of Qt, as in 'class Dice(QObject,
    QQmlPropertyValueSource)' (the ledger's P210). A class built on
    QQuickItem has the QQmlParserStatus of that one, and none here.
    """
    from . import QQmlParserStatus, QQmlPropertyValueSource
    for holder in type_._mainOrder():
      if '__qt_class__' in vars(holder):
        break
    found = {}  # type: Dict[str, int]
    for part in (QQmlParserStatus, QQmlPropertyValueSource):
      if not issubclass(type_, part) or issubclass(holder, part):
        continue
      for name, variants in part.__virtual_functions__.items():
        for key, gives, takes in variants:
          call = type_._getTakenCall(key, name, gives, takes)
          found[name] = ctypes.cast(call, ctypes.c_void_p).value
    return found

  @classmethod
  def _checkClass(cls, type_: Any, address: Optional[int] = None) -> int:
    """
    Gives the method list of a class of a program: its extra one, made now
    where it declares nothing Qt is told of.

    Raises
    ------

    TypeException
      It is no class, or none built on QObject.

    TypeError
      It is Qt's own.
    """
    if not isinstance(type_, type) or not Signal._isQObjectClass(type_):
      raise TypeException('type_', type_, type)
    if '__qt_class__' in vars(type_):
      infoSpec = """'%s' is Qt's own class. Register a class of your own
      built on it: 'class Own(%s)'."""
      info = infoSpec % (type_.__name__, type_.__name__)
      raise TypeError(' '.join(info.split()))
    return Signal._findClassList(type_, address)[0]

  @classmethod
  def _hold(cls, type_: Any, made: Any) -> int:
    """Keeps what C++ asks for by number, and gives the number; the first
    time, hands C++ the functions it asks by."""
    if cls.__call_functions__ is None:
      functions = (
          ctypes.CFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_int)(
              cls._create),
          ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p)(
              cls._provide),
          ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p)(
              cls._makeValue))
      cls.__call_functions__ = functions
      atexit.register(cls._stop)
      Rituals.callFrom(
          'QtQml', 'ritual_cute_set_python_types',
          *(ctypes.cast(one, ctypes.c_void_p).value for one in functions))
    cls.__held_types__.append((type_, made))
    return len(cls.__held_types__) - 1

  @classmethod
  def _stop(cls) -> None:
    """Python ends: QML makes no object of a class of Python any more."""
    Rituals.callFrom(
        'QtQml', 'ritual_cute_set_python_types', None, None, None)

  @classmethod
  def _create(cls, memory: int, key: int) -> bool:
    """
    Makes an object of a class for QML, its C++ object at 'memory', and
    gives whether a C++ object is there. What '__init__' raises is kept for
    where Python next comes back from Qt; QML has the C++ object by then,
    or C++ makes one no class of Python stands for.
    """
    made = None
    try:
      if Rituals.hasKeptException():
        return False
      type_, _ = cls.__held_types__[key]
      made = type_.__new__(type_)
      made.__placed_at__ = (memory, Rituals.callFrom(
          'QtQml', 'ritual_cute_qml_element_end'))
      made.__init__()
      #  An '__init__' that calls that of no cute class leaves none.
      made._getUglySide()
      #  From here on QML writes what it declares into it.
      made.__made_by_qml__ = True
      return True
    except BaseException as exception:
      Rituals.keepException(exception)
      return made is not None and made.__placed_at__ is None

  @classmethod
  def _attach(cls, key: int, address: int) -> Optional[int]:
    """
    Gives the address of the attached object the function of the number
    'key' makes for an object; None, which QML says aloud, where the function
    gave None or raised. QML keeps the address for as long as the object
    lives, so the attached one has to be its child, which goes with it, or
    the object itself, and the program removes it no more; see
    '_checkAttached' and 'CuteMixin.__removed_with__'.
    """
    from ..QtCore import QObject
    try:
      if Rituals.hasKeptException():
        return None
      type_, given = cls.__attached_functions__[key]
      holder = QObject._cuteAt(address)
      made = type_.qmlAttachedProperties(holder)
      if made is None:
        return None
      if not isinstance(made, given):
        raise TypeException('qmlAttachedProperties', made, given)
      if made is not holder:
        cls._checkAttached(made, holder)
        made.uglySide.keepCuteSide()
        made.__removed_with__ = 'the object it is attached to'
      return made._addressAs('QObject')
    except BaseException as exception:
      Rituals.keepException(exception)
      return None

  @staticmethod
  def _checkAttached(made: Any, holder: Any) -> None:
    """
    Checks that an attached object stays for as long as the object it is
    for: QML keeps its address, and would read where it had been.

    Raises
    ------

    TypeError
      It is a widget or a window, which a layout or its own 'setParent'
      gives another parent.

    ValueError
      Its parent is not the object it is for, or its 'deleteLater' was
      called.
    """
    from ..QtCore import QObject
    infoSpec = """QML uses the attached object %r for as long as there is
    the object it is for, %r, """ % (made, holder)
    if QObject.isWidgetType(made) or QObject.isWindowType(made):
      info = infoSpec + """and a widget or a window may be given another
      parent, which removes it: give an object that is neither."""
      raise TypeError(' '.join(info.split()))
    if QObject.parent(made) is not holder:
      info = infoSpec + """which therefore has to be its parent: 'return
      %s(object)'.""" % type(made).__name__
      raise ValueError(' '.join(info.split()))
    if Rituals.callFrom('QtQml', 'ritual_cute_goes_later',
                        made._addressAs('QObject')):
      info = infoSpec + """and its 'deleteLater' was called."""
      raise ValueError(' '.join(info.split()))

  @classmethod
  def _provide(cls, key: int, engine: int) -> Optional[int]:
    """Gives the address of the one object of a singleton for an engine,
    which removes it as it goes; None, which QML says aloud, where the
    function raised or gave no object of the class."""
    from . import QQmlEngine
    try:
      if Rituals.hasKeptException():
        return None
      type_, callback = cls.__held_types__[key]
      made = callback(QQmlEngine._cuteAt(engine))
      if not isinstance(made, type_):
        raise TypeException('callback', made, type_)
      made.uglySide.keepCuteSide()
      return made._addressAs('QObject')
    except BaseException as exception:
      Rituals.keepException(exception)
      return None

  @classmethod
  def _makeValue(cls, key: int, engine: int) -> Optional[int]:
    """Gives the address of the QJSValue of a singleton for an engine, held
    until C++ has copied it."""
    from . import QJSValue, QQmlEngine
    try:
      if Rituals.hasKeptException():
        return None
      _, callback = cls.__held_types__[key]
      made = callback(QQmlEngine._cuteAt(engine))
      if not isinstance(made, QJSValue):
        raise TypeException('callback', made, QJSValue)
      cls.__last_value__ = made
      return made._addressAs('QJSValue')
    except BaseException as exception:
      Rituals.keepException(exception)
      return None
