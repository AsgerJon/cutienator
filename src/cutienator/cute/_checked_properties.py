"""
CheckedProperties has a cute class read and write some properties of Qt where
they are named.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import Dispatcher

from ..occult import Rituals
from . import CuteValue, Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set

#  What Qt asks for, as 'cuteCheckedProperty' of 'cute_slot_object' says it.
READ, WRITE, RESET = 1, 2, 3


class CheckedProperties:
  """
  Has a cute class read and write some properties of Qt where a program or Qt
  names them.

  Some functions of a cute class look first, as Qt does not: 'setRings' of a
  QSphereMesh refuses 0, where Qt would write past the end of its memory. The
  same property has other ways to it, which go past that function:

    mesh.setProperty('rings', 0)
    mesh.metaObject().property(index).write(mesh, 0)
    QPropertyAnimation(mesh, b'rings')
    mesh.rings = 0    // in QML, for a mesh the program hands to it

  All of them end in the 'qt_metacall' of the object, where its Cute++ class
  hands them to this. A cute class names such properties, '*' for every one
  it declares:

    class QSphereMesh(QGeometryRenderer):
      __checked_reads__ = ('*',)
      __checked_writes__ = ('rings', 'slices')

  - Where the function has another name, that is said too, as in
    'depth=extrusionLength'.
  - One in '__checked_writes__' is written by 'setRings' of the cute class,
    never by a 'setRings' a class of the program wrote: Qt does not call that
    one either.
  - One in '__checked_reads__' is read by 'rings' of the cute class, and what
    that gives is handed to Qt.
  - What is raised is raised where the program called: from 'setProperty', or
    from 'app.exec()' for an animation, as for a slot; see
    'Rituals.keepException'. The property is left as it was.
  - An object Qt made itself is of no Cute++ class, and asks nobody: there
    'property', 'setProperty' and a QMetaProperty come here themselves, by
    'readFrom' and 'writeTo'. An animation of such a one is Qt's own.
  - Of what QML itself makes, as 'MyMesh { rings: 0 }' of a class of the
    program, QML writes the first values past 'qt_metacall', and it reads
    every property of Qt so.

  Written by hand on 2026-12-23 (the ledger's P250).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The function C++ calls, once it was handed over.
  __checked_function__ = None  # type: Any
  #  For each cute class the address of its list in C++.
  __checked_lists__ = dict()  # type: Dict[type, int]
  #  For each list, by the number of a property: the function that reads it,
  #  the one that writes it, None where that is not asked for, the class and
  #  the name of the latter, the number QMetaType gives the type, and what
  #  reads a value Qt hands over, once one was.
  __checked_entries__ = dict()  # type: Dict[int, Dict[int, List[Any]]]
  #  The cute classes whose Cute++ class takes no list.
  __listless_classes__ = set()  # type: Set[type]
  #  Those whose C++ objects begin with their QObject, found with the first
  #  of each: to ask for its address takes three times as long as the rest.
  __plain_classes__ = set()  # type: Set[type]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _nameOf(cuteClass: type, name: str, *heads: str) -> str:
    """
    Gives the name of the function of a cute class for a property: its own
    with one of the words before it, whatever letters are large, as
    'setYZMeshResolution' for 'yzMeshResolution'.

    Raises
    ------

    AttributeError
      The class has none.
    """
    words = {word.lower(): word for word in dir(cuteClass)}
    for head in heads:
      word = words.get('%s%s' % (head, name.lower()), None)
      if word is not None:
        return word
    infoSpec = """'%s' names '%s' as a property to be looked at, and has no
    function for it."""
    info = infoSpec % (cuteClass.__name__, name)
    raise AttributeError(' '.join(info.split()))

  @staticmethod
  def _typeTaken(cuteClass: type, word: str) -> Any:
    """Gives what the function of a cute class that writes a property takes:
    the first type a form of it with one argument has, brought in where no
    program asked for it yet."""
    from . import CuteSpace
    CuteSpace.makeLateClasses(cuteClass, word)
    for holder in cuteClass.__mro__:
      held = vars(holder).get(word, None)
      if not isinstance(held, Dispatcher):
        continue
      for sig, _ in held._getSigFuncList():
        types = sig.getRawTypes()
        if len(types) == 1 and types[0] is not type(None):
          return types[0]
    return object

  @classmethod
  def _planOf(cls, cuteObject: Any) -> Dict[int, List[Any]]:
    """
    Gives the entries of the cute class of an object, by the number of the
    property; see '__checked_entries__'. A class of the program may have a
    property by the same name, which is another: a class of Qt stands above
    it, and so is met later.

    Raises
    ------

    AttributeError
      The class names what is no property of it, or has no function for one.
    """
    from ..QtCore import QObject
    cuteClass = cuteObject._mainClass()
    levels, plan = {}, {}  # type: Dict[str, Any], Dict[int, List[Any]]
    meta = QObject.metaObject(cuteObject)
    while meta is not None:
      levels[meta.className()] = meta
      meta = meta.superClass()
    for holder in cuteClass.__mro__:
      asked = [vars(holder).get(word, ()) for word in
               ('__checked_reads__', '__checked_writes__')]
      if not any(asked):
        continue
      level = levels[holder.__qt_class__]
      for place, heads in enumerate((('', 'is', 'has'), ('set',))):
        names = {}  # type: Dict[str, str]
        for said in asked[place]:
          name, _, word = said.partition('=')
          names[name] = word
        if names.pop('*', None) is not None:
          for index in range(level.propertyOffset(), level.propertyCount()):
            if not place or level.property(index).isWritable():
              names.setdefault(level.property(index).name(), '')
        for name, word in names.items():
          index = level.indexOfProperty(name)
          if index < 0:
            infoSpec = "'%s' names '%s', which is no property of it."
            raise AttributeError(infoSpec % (holder.__name__, name))
          typeId = level.property(index).userType()
          entry = plan.setdefault(index, [None, None, None, typeId, None])
          if entry[place] is not None:
            continue
          word = word or cls._nameOf(cuteClass, name, *heads)
          entry[place] = getattr(cuteClass, word)
          if place:
            entry[2] = (cuteClass, word)
    return plan

  @classmethod
  def _findList(cls, cuteObject: Any) -> int:
    """Gives the address of the list of the cute class of an object, made as
    the first object of the class asks for it."""
    cuteClass = cuteObject._mainClass()
    held = cls.__checked_lists__.get(cuteClass, None)
    if held is not None:
      return held
    if cls.__checked_function__ is None:
      callType = ctypes.CFUNCTYPE(
          ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int,
          ctypes.c_int, ctypes.c_void_p)
      function = callType(cls._call)
      type.__setattr__(cls, '__checked_function__', function)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_set_checked_call',
          ctypes.cast(function, ctypes.c_void_p).value)
    plan = cls._planOf(cuteObject)
    words = bytearray(max(plan) + 1)
    for index, entry in plan.items():
      words[index] = (READ if entry[0] else 0) | (WRITE if entry[1] else 0)
    held = Rituals.callFrom(
        'QtCore', 'ritual_cute_checked_list', bytes(words), len(words))
    cls.__checked_entries__[held] = plan
    cls.__checked_lists__[cuteClass] = held
    return held

  @classmethod
  def _call(cls, address: int, held: int, index: int, asked: int,
            args: int) -> int:
    """
    Reads or writes a property in the place of Qt, by the function of the
    cute class. Gives 1 where Qt is to do nothing more, and 0 where it goes
    on, as it resets one. While an exception is kept nothing is asked and
    nothing done, as for a slot.

    Raises
    ------

    TypeError
      What the function gave is no value of the type of the property. As all
      it raises, it is kept, and raised where Python was.
    """
    from ..QtCore import QObject
    try:
      if Rituals.hasKeptException():
        return 1
      entry = cls.__checked_entries__[held][index]
      cuteObject = QObject._cuteAt(address)
      if cuteObject is None or asked == RESET:
        return 0
      if asked == READ:
        given = entry[0](cuteObject)
        if given is not None:
          carried = CuteValue.toVariant(given)
          if not Rituals.callFrom(
              'QtCore', 'ritual_cute_checked_give', args, entry[3],
              carried._addressAs('QVariant')):
            infoSpec = "%r is no value of the type of that property of '%s'."
            raise TypeError(infoSpec % (given, type(cuteObject).__name__))
        return 1
      if entry[4] is None:
        given = cls._typeTaken(*entry[2])
        entry[4] = Signal._makeReader(given, entry[3], False, True)
      entry[1](cuteObject, entry[4](args, 0))
    except BaseException as exception:
      Rituals.keepException(exception)
    return 1

  @classmethod
  def _entryOf(cls, cuteObject: Any, name: str) -> Optional[List[Any]]:
    """Gives the entry of a property by its name, for an object that Qt made
    itself, and None where nothing is asked."""
    from ..QtCore import QObject
    held = cls._findList(cuteObject)
    index = QObject.metaObject(cuteObject).indexOfProperty(name)
    return cls.__checked_entries__[held].get(index, None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def settleObject(cls, cuteObject: Any, ugly: Any) -> None:
    """Has the C++ object of a QObject Python made ask here, and notes that
    it does. The Cute++ classes of most nodes of Qt3D, which all have the
    'parent' of QNode, take no list: such an object is as one Qt made.
    'ugly' stands for the C++ object, just made."""
    cuteClass = cuteObject._mainClass()
    if cuteClass in cls.__listless_classes__:
      return
    held = cls._findList(cuteObject)
    if cuteClass in cls.__plain_classes__ and not (
        cuteObject.__half_classes__):
      address = ugly.__cpp_address__
    else:
      address = cuteObject._addressAs('QObject')
      if address == ugly.getAddress():
        cls.__plain_classes__.add(cuteClass)
    if not Rituals.callFrom(
        'QtCore', 'ritual_cute_check_properties', address, held):
      cls.__listless_classes__.add(cuteClass)
      return
    object.__setattr__(cuteObject, '__asks_itself__', True)

  @classmethod
  def readFrom(cls, cuteObject: Any, name: Optional[str]) -> Any:
    """
    Reads a property of an object that Qt made itself, by its name, with the
    function of the cute class, and gives it as Qt's 'property' does, in a
    QVariant. None where Qt is to do it: the property is not asked for, or
    Python made the object, which asks as Qt gets there.
    """
    if not cuteObject.__checked_reads__ or name is None or (
        cuteObject.__asks_itself__):
      return None
    entry = cls._entryOf(cuteObject, name)
    if entry is None or entry[0] is None:
      return None
    from ..QtCore import QMetaType, QVariant
    given = entry[0](cuteObject)
    if given is None:
      return QVariant(QMetaType(entry[3]))
    held = QVariant(CuteValue.toVariant(given))
    held.convert(QMetaType(entry[3]))
    return held

  @classmethod
  def writeTo(cls, cuteObject: Any, name: Optional[str],
              value: Any) -> Optional[bool]:
    """
    Writes a property of an object that Qt made itself, by its name, with
    the function of the cute class, and says whether it could, as Qt's
    'setProperty' does. None where Qt is to do it: the property is not looked
    at, or Python made the object, which asks as Qt gets there.
    """
    if not cuteObject.__checked_writes__ or name is None or (
        cuteObject.__asks_itself__):
      return None
    entry = cls._entryOf(cuteObject, name)
    if entry is None or entry[1] is None:
      return None
    from ..QtCore import QMetaType, QVariant
    given = QVariant(value)
    if not given.convert(QMetaType(entry[3])):
      return False
    entry[1](cuteObject, given.value())
    return True
