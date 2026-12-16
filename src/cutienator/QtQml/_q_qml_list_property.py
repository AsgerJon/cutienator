"""
QQmlListProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-07, whole, from QtQml/qqmllist.h, Qt 6.12.0:
#  Qt's QQmlListProperty is a pattern for classes, which no class run
#  writes a file of. Its rituals are in the ritual file written by hand
#  the same day, QtQmlRituals/q_qml_list_property.cpp. Kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import operator
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals, Ugly
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterator, Optional


class QQmlListProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlListProperty: a plain Python object standing
  in front of one C++ QQmlListProperty, the list of objects a QObject
  offers QML, as 'QQuickItem.transform()' gives.

    transforms = item.transform()
    len(transforms), transforms[0]
    for transform in transforms: ...
    transforms.append(Tilt())

  'Tilt' stands for a class of the program built on QQuickTransform: Qt
  keeps its own transforms, as QQuickRotation, out of its public API.

  Qt's 'QQmlListProperty<T>' is one struct for every T: the object the
  list belongs to, a data pointer, and six function pointers the object
  fills in, 'append', 'count', 'at', 'clear', 'replace' and
  'removeLast'. So one cute class serves every T: each QQmlListProperty
  knows the cute class of its T, as 'QQuickTransform', and takes objects
  of that class alone.

  Qt's own words: https://doc.qt.io/qt-6/qqmllistproperty.html

  This file is written by hand, whole: no class run writes it.

  What exists
  -----------

  Every function the struct holds, called through the struct's own
  function pointer, 6 names: 'append', 'count', 'at', 'clear', 'replace',
  'removeLast'; and 'object', which gives the object the list belongs
  to. Qt's 'operator==' is '__eq__'. In Python it reads as a sequence of
  Python: 'len', '[index]', '[index] = object', 'for' and 'in'.

  What has no ritual
  ------------------

  - Qt's constructors: Python makes no QQmlListProperty. Each is given
    by the function of the class it belongs to, as
    'QQuickItem.transform()'.
  - Qt's 'void *data', the address the object keeps its list at, which
    only the object's own functions read.
  - Qt's template 'toList<List>()': 'list(prop)' gives a list of Python
    of the objects.

  What to expect
  --------------

  - 'QQmlListProperty(...)' raises 'TypeError'.
  - The QQmlListProperty keeps the cute object it belongs to alive as
    long as it lives itself. Once Qt has removed that object, every call
    raises 'RuntimeError', and nothing reaches C++.
  - A function the object does not offer, a null function pointer of
    the struct, as 'append' of a list QML may only read, raises
    'TypeError', saying the property does not take it, and nothing
    reaches C++.
  - A place is checked against 'count' before 'at' and 'replace' reach
    C++, which do not check it: one outside the list raises
    'IndexError', and so does 'removeLast' of an empty list. A negative
    place counts from the end for '[index]' alone, as in Python; 'at'
    and 'replace' take Qt's places, 0 up. A slice raises 'TypeError'; a
    place that is no whole number, or is a bool, raises 'TypeException'.
  - Where Qt's own 'append', 'clear', 'replace' or 'removeLast' of a list
    would crash on a call, the function giving the list refuses that
    call before it reaches C++, and its docstring says which; see
    'QGraphsTheme.baseColorsQML' and 'QGraphsTheme.baseGradientsQML'.
  - An object of another class than the list holds raises
    'TypeException'; None is taken, as C++ takes a null pointer. An
    object handed to the list is Qt's from then on, as every object Qt
    takes by its address.
  - Each QQmlListProperty is a copy of Qt's struct that Python owns: it
    is removed, by the drop ritual of the function that gave it, when
    the cute object goes. The list itself is the object's, which it
    reads and changes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlListProperty'
  #  The bit 'ritual_cute_qml_list_property_offers' sets for each function
  #  pointer the struct holds.
  __list_offer_bits__ = {
      'append': 1, 'count': 2, 'at': 4, 'clear': 8, 'replace': 16,
      'removeLast': 32,
  }

  #  Fallback Variables

  #  Private Variables
  #  The cute object the list belongs to, held so that it lives as long as
  #  this QQmlListProperty.
  __list_owner__ = None  # type: Any
  #  The cute class of the objects the list holds, the T of
  #  'QQmlListProperty<T>'.
  __list_element__ = None  # type: Optional[type]
  #  What 'ritual_cute_qml_list_property_offers' gave, read once.
  __list_offers__ = None  # type: Optional[int]
  #  What the function of the owner that gave the list asks to be called
  #  before Qt's 'append', 'clear', 'replace' and 'removeLast', to refuse
  #  a call Qt's own function would crash on; see '_cuteListOf'.
  __list_guard__ = None  # type: Optional[Callable]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def object(self) -> QObject:
    """
    Gives the object the list belongs to, Qt's member 'QObject
    *QQmlListProperty<T>::object': the cute object whose function gave
    this QQmlListProperty.
    """
    address = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_object',
        self._listAddress())
    return QObject._cuteAt(address)

  def count(self) -> int:
    """
    Gives how many objects the list holds, by the struct's 'count',
    'qsizetype (*)(QQmlListProperty<T> *)'.

    Raises
    ------

    TypeError
      The property offers no 'count'.
    """
    address = self._listOffering('count')
    return Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_count', address)

  def at(self, index: int) -> Any:
    """
    Gives the object at a place, by the struct's 'at', 'T
    *(*)(QQmlListProperty<T> *, qsizetype)'.

    Parameters
    ----------

    index : int
      The place, from 0 to one less than 'count()'.

    Returns
    -------

    Any
      The cute object of the class the list holds, or of a class built
      on it, or None where the list holds a null pointer.

    Raises
    ------

    TypeError
      The property offers no 'at', or no 'count' to check the place by.

    IndexError
      The place is outside the list.
    """
    address = self._listOffering('at')
    place = self._listPlace('at', index)
    found = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_at', address, place)
    return self.__list_element__._cuteAt(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def append(self, value: Optional[QObject]) -> None:
    """
    Adds an object at the end of the list, by the struct's 'append', 'void
    (*)(QQmlListProperty<T> *, T *)'.

    Parameters
    ----------

    value : Optional[QObject]
      An object of the class the list holds, which is Qt's from then on,
      or None for a null pointer.

    Raises
    ------

    TypeError
      The property offers no 'append'.

    TypeException
      'value' is not of the class the list holds.
    """
    address = self._listOffering('append')
    taken = self._listObject('append', value)
    Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_append', address, taken)

  def clear(self) -> None:
    """
    Takes every object out of the list, by the struct's 'clear', 'void
    (*)(QQmlListProperty<T> *)'.

    Raises
    ------

    TypeError
      The property offers no 'clear'.
    """
    address = self._listOffering('clear')
    self._listGuarded('clear', None)
    Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_clear', address)

  def replace(self, index: int, value: Optional[QObject]) -> None:
    """
    Puts an object in the place of the one at a place, by the struct's
    'replace', 'void (*)(QQmlListProperty<T> *, qsizetype, T *)'.

    Parameters
    ----------

    index : int
      The place, from 0 to one less than 'count()'.

    value : Optional[QObject]
      An object of the class the list holds, which is Qt's from then on,
      or None for a null pointer.

    Raises
    ------

    TypeError
      The property offers no 'replace', or no 'count' to check the place
      by.

    IndexError
      The place is outside the list.

    TypeException
      'value' is not of the class the list holds.
    """
    address = self._listOffering('replace')
    place = self._listPlace('replace', index)
    taken = self._listObject('replace', value)
    Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_replace',
        address, place, taken)

  def removeLast(self) -> None:
    """
    Takes the last object out of the list, by the struct's 'removeLast',
    'void (*)(QQmlListProperty<T> *)'.

    Raises
    ------

    TypeError
      The property offers no 'removeLast', or no 'count' to check by
      that the list holds an object.

    IndexError
      The list is empty: Qt's own 'removeLast' functions do not check.
    """
    address = self._listOffering('removeLast')
    if not self._listCount('removeLast'):
      infoSpec = """'removeLast' of a QQmlListProperty that holds no
      object: Qt's function would take from an empty list."""
      raise IndexError(' '.join(infoSpec.split()))
    self._listGuarded('removeLast', None)
    Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_remove_last', address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __len__(self) -> int:
    """Gives how many objects the list holds; see 'count'."""
    return self.count()

  def __getitem__(self, index: int) -> Any:
    """Gives the object at a place, counted from the end for a negative
    one; see 'at'. A slice raises 'TypeError'."""
    return self.at(self._listFromEnd('at', index))

  def __setitem__(self, index: int, value: Optional[QObject]) -> None:
    """Puts an object in the place of the one at a place, counted from
    the end for a negative one; see 'replace'. A slice raises
    'TypeError'."""
    self.replace(self._listFromEnd('replace', index), value)

  def __iter__(self) -> Iterator:
    """Gives the objects, the first first; see 'at'."""
    for index in range(self.count()):
      yield self.at(index)

  def __eq__(self, other: object) -> object:
    """
    Calls Qt's 'bool QQmlListProperty<T>::operator==(const
    QQmlListProperty &o) const': true where both are of the same object,
    with the same data pointer and the same six function pointers.
    'NotImplemented' for anything but a QQmlListProperty.
    """
    if not isinstance(other, QQmlListProperty):
      return NotImplemented
    return Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_list_property_equals',
        self._listAddress(), other._listAddress())

  def __ne__(self, other: object) -> object:
    """The opposite of '__eq__'."""
    same = self.__eq__(other)
    if same is NotImplemented:
      return NotImplemented
    return not same

  __hash__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, *args: Any, **kwargs: Any) -> None:
    """
    Refuses to make a QQmlListProperty: each is given by the function of
    the object it belongs to, as 'QQuickItem.transform()', which knows
    the class of the objects it holds.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """A QQmlListProperty cannot be made from Python: one is
    given by the function of the object it belongs to, as
    'QQuickItem.transform()'."""
    raise TypeError(' '.join(infoSpec.split()))

  @classmethod
  def _cuteListOf(
      cls,
      address: int,
      owner: Any,
      element: type,
      partName: str,
      dropRitual: str,
      guard: Optional[Callable] = None,
  ) -> QQmlListProperty:
    """
    Gives a new QQmlListProperty around the copy of Qt's struct a ritual
    of another class has just made, as 'ritual_ZN10QQuickItem9transformEv'.
    A cute function giving a QQmlListProperty ends with this. Written by
    hand on 2026-12-07.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    owner : Any
      The cute object whose function gave the copy. It is held as long
      as the QQmlListProperty lives.

    element : type
      The cute class of the objects the list holds, the T of
      'QQmlListProperty<T>', as 'QQuickTransform'.

    partName : str
      The part of the ritual file holding 'dropRitual', as 'QtQuick'.

    dropRitual : str
      The ritual removing the copy, which the ritual file of the class
      of 'owner' has for its 'QQmlListProperty<T>'.

    guard : Optional[Callable]
      None, or a function of the owner, 'guard(name, value)', called
      before Qt's 'append', 'clear', 'replace' or 'removeLast' runs,
      with the name of that function and the object it is given (None
      for 'clear' and 'removeLast'), once the place and the class of the
      object are checked. It raises where Qt's own function would crash
      on the call, as 'QGraphsTheme.baseGradientsQML' does for a null
      pointer, and nothing reaches C++. Written by hand on 2026-12-07.

    Raises
    ------

    TypeException
      'element' is no cute class of QObject.

    TypeError
      'guard' is neither None nor a function.
    """
    if not (isinstance(element, type) and issubclass(element, QObject)):
      raise TypeException('element', element, type)
    if guard is not None and not callable(guard):
      infoSpec = """The guard of a QQmlListProperty is None or a
      function, but received '%s'."""
      info = infoSpec % type(guard).__name__
      raise TypeError(' '.join(info.split()))
    cuteSide = cls.__new__(cls)
    ugly = cls._createUgly()
    ugly.setAddress(address)
    ugly.setCuteSide(cuteSide)
    cuteSide.__ugly_side__ = ugly
    cuteSide.__list_owner__ = owner
    cuteSide.__list_element__ = element
    cuteSide.__list_guard__ = guard
    #  The copy is removed by the ritual of the file that made it, which
    #  knows its T, when the cute object goes, and not as the program
    #  ends, as every copy Python owns; see 'Ugly.setDeleteRitual'.
    dropping = weakref.finalize(
        cuteSide, Rituals.callFrom, partName, dropRitual, address)
    dropping.atexit = False
    return cuteSide

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _listAddress(self) -> int:
    """Gives the address of the struct, after making sure Qt has not
    removed the object the list belongs to, whose list the struct's
    functions read. Written by hand on 2026-12-07.

    Raises
    ------

    RuntimeError
      Qt has removed the object the list belongs to.
    """
    owner = self.__list_owner__
    if owner is not None:
      owner.uglySide.getAddress()
    return self.uglySide.getAddress()

  def _listOffers(self) -> int:
    """Gives which function pointers the struct holds, one bit each as
    '__list_offer_bits__' names them, asked of C++ once: a copy of the
    struct never changes them. Written by hand on 2026-12-07."""
    if self.__list_offers__ is None:
      self.__list_offers__ = Rituals.callFrom(
          'QtQml', 'ritual_cute_qml_list_property_offers',
          self._listAddress())
    return self.__list_offers__

  def _listOffering(self, name: str) -> int:
    """Gives the address of the struct where it holds the function
    pointer 'name', as 'append'. Written by hand on 2026-12-07.

    Raises
    ------

    TypeError
      The struct holds a null pointer for 'name': the object offers no
      such function for this list.
    """
    address = self._listAddress()
    if self._listOffers() & self.__list_offer_bits__[name]:
      return address
    infoSpec = """This QQmlListProperty of '%s' does not take '%s': the
    %s it belongs to offers no '%s' function for it."""
    owner = type(self.__list_owner__).__name__
    info = infoSpec % (self.__list_element__.__name__, name, owner, name)
    raise TypeError(' '.join(info.split()))

  def _listCount(self, name: str) -> int:
    """Gives 'count()' for a check made before the function 'name',
    refusing where the property offers no 'count'. Written by hand on
    2026-12-07.

    Raises
    ------

    TypeError
      The property offers no 'count', so the check cannot be made.
    """
    if self._listOffers() & self.__list_offer_bits__['count']:
      return self.count()
    infoSpec = """This QQmlListProperty offers no 'count', so Python
    cannot check the place '%s' is given before Qt's function reads
    it."""
    raise TypeError(' '.join((infoSpec % name).split()))

  def _listPlace(self, name: str, index: int) -> int:
    """Gives 'index' as the whole number the function 'name' takes,
    where it is a place in the list, 0 up. Written by hand on
    2026-12-07.

    Raises
    ------

    TypeException
      'index' is no whole number, or a bool, refused as 'QList.at'
      refuses it.

    IndexError
      'index' is outside the list.
    """
    if isinstance(index, bool):
      raise TypeException('index', index, int)
    try:
      place = operator.index(index)
    except TypeError:
      raise TypeException('index', index, int) from None
    size = self._listCount(name)
    if not 0 <= place < size:
      infoSpec = """QQmlListProperty index %d out of range: the list
      holds %d objects."""
      raise IndexError(' '.join((infoSpec % (place, size)).split()))
    return place

  def _listFromEnd(self, name: str, index: int) -> int:
    """Gives a place counted from the end for a negative 'index', as
    Python's sequences do, for the function 'name' ('at' or 'replace').
    Written by hand on 2026-12-07.

    Raises
    ------

    TypeError
      'index' is a slice: a QQmlListProperty gives one object at a time.

    TypeException
      'index' is no whole number, or a bool.

    IndexError
      'index' is negative and counts back past the first object.
    """
    if isinstance(index, slice):
      infoSpec = """A QQmlListProperty takes one place, not a slice:
      'list(prop)[a:b]' gives the objects of a slice."""
      raise TypeError(' '.join(infoSpec.split()))
    if isinstance(index, bool):
      raise TypeException('index', index, int)
    try:
      place = operator.index(index)
    except TypeError:
      raise TypeException('index', index, int) from None
    if place < 0:
      size = self._listCount(name)
      if place + size < 0:
        infoSpec = """QQmlListProperty index %d out of range: the list
        holds %d objects."""
        raise IndexError(' '.join((infoSpec % (place, size)).split()))
      place += size
    return place

  def _listObject(self, name: str, value: Any) -> Optional[int]:
    """Gives the address the function 'name' takes for 'value', an
    object of the class the list holds, or None, once the guard of the
    list has taken the call; see '_listGuarded'. The object is Qt's
    from then on; see 'CuteMixin._addressOf'. The cute sides of those Qt
    has removed since are let go of; see 'Ugly.releaseGone'. Written by
    hand on 2026-12-07, the last on 2026-12-16.

    Raises
    ------

    TypeException
      'value' is not of the class the list holds.
    """
    element = self.__list_element__
    if value is not None and not isinstance(value, element):
      raise TypeException('value', value, element, type(None))
    self._listGuarded(name, value)
    if value is None:
      return None
    Ugly.releaseGone()
    return CuteMixin._addressOf(value, element.__qt_class__)

  def _listGuarded(self, name: str, value: Any) -> None:
    """Calls the guard the function giving the list named, if any,
    before Qt's function 'name' runs with 'value'; it raises where Qt's
    own function would crash on the call. Written by hand on
    2026-12-07; see '_cuteListOf'."""
    guard = self.__list_guard__
    if guard is not None:
      guard(name, value)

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
