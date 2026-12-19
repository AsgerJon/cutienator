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
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.meta import MissingImplementation

from ..cute import CuteMixin, Signal
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional, Tuple


class PythonTypes:
  """
  PythonTypes holds what 'qmlRegisterType', 'qmlRegisterUncreatableType',
  'qmlRegisterSingletonType' and 'qmlRegisterSingletonInstance' were
  handed. You never use it: those functions do.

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
    if reason is None:
      placing = type_._findPlacing()
      if placing is None:
        cls._refuseBase(type_)
      missing = type.__getattribute__(type_, '__missing_implementations__')
      if missing:
        raise MissingImplementation(type_, *missing)
      partName, name = placing
      size = Rituals.callFrom(
          partName, 'ritual_cute_placed_size_%s' % name,
          ctypes.addressof(status))
      ritual = getattr(
          Rituals.getOpened(partName), 'ritual_cute_place_%s' % name)
      place = ctypes.cast(ritual, ctypes.c_void_p).value
    return cls._checkNumber(Rituals.callFrom(
        'QtQml', 'ritual_cute_register_python_type', meta,
        cls._hold(type_, None), place, size, status.value,
        CuteMixin._bytesOf(uri), versionMajor, versionMinor,
        None if qmlName is None else CuteMixin._bytesOf(qmlName),
        reason or ''), uri, qmlName)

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
    number = cls._checkNumber(Rituals.callFrom(
        'QtQml', 'ritual_cute_register_python_singleton', meta,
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
    return cls._checkNumber(Rituals.callFrom(
        'QtQml', 'ritual_cute_register_script_singleton',
        cls._hold(None, callback), CuteMixin._bytesOf(uri), versionMajor,
        versionMinor, CuteMixin._bytesOf(qmlName)), uri, qmlName)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _callClass(type_: type) -> Callable:
    """Gives the function making the one object of a class with no function
    of its own: the class, called with nothing."""
    return lambda _: type_()

  @staticmethod
  def _checkNumber(number: int, uri: str, qmlName: str) -> int:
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

  @staticmethod
  def _refuseBase(type_: type) -> None:
    """Says that a class is built on one QML can make no object of yet."""
    for holder in type_.__mro__:
      if '__qt_class__' in vars(holder):
        break
    infoSpec = """QML can make no object of '%s' yet, as it is built on %s.
    A class QML makes objects of is built on one of these: QObject, QTimer,
    QAbstractItemModel,
    QAbstractListModel, QAbstractTableModel, QSortFilterProxyModel,
    QIdentityProxyModel, QQuickItem, QQuickPaintedItem, QQuickRhiItem,
    QQuickFramebufferObject, QQuickWindow, QCanvasPainterItem."""
    info = infoSpec % (type_.__name__, holder.__name__)
    raise NotImplementedError(' '.join(info.split()))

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
