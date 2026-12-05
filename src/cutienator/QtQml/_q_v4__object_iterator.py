"""
QV4::ObjectIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4objectiterator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::ObjectIterator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ObjectIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ObjectIterator: a plain Python object standing
  in front of one C++ QV4::ObjectIterator.

  C++ hands a QV4::ObjectIterator around as a copy, so every C++
  QV4::ObjectIterator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::ObjectIterator that has a ritual and that
  Python can call so far, 3 names in all: 'next', 'nextPropertyName',
  'nextPropertyNameAsString'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QV4::ObjectIterator that Python can
  read are attributes, 4 in all: 'engine', 'object', 'iterator', 'flags'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ObjectIterator::~ObjectIterator()': the destructor: Python
    removes its C++ QV4::ObjectIterator by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::ObjectIterator is created at the first use, not by
    'QV4::ObjectIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ObjectIterator back gives a copy the ritual made
    for Python, in a new cute QV4::ObjectIterator.
  """

  #  The enums Qt writes inside QV4::ObjectIterator, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Flags(CuteNum):
    """
    The enum 'QV4::ObjectIterator::Flags' of Qt, with the 3 names Qt gives in
    it.
    """

    NoFlags = Kee[int](0)
    EnumerableOnly = Kee[int](1)
    WithSymbols = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ObjectIterator'

  #  Qt's '~QV4::ObjectIterator()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::ObjectIterator behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV414ObjectIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ObjectIterator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  object = Field()
  iterator = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::ObjectIterator::engine'.
    """
    #  reads the data member ExecutionEngine * QV4::ObjectIterator::engine
    address = self.uglySide.call('ritual_get_3QV414ObjectIterator6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  @object.GET
  def _getObject(self) -> Optional[QV4.Object]:
    """
    Reads Qt's data member 'QV4::Object * QV4::ObjectIterator::object'.
    """
    #  reads the data member Object * QV4::ObjectIterator::object
    address = self.uglySide.call('ritual_get_3QV414ObjectIterator6object')
    return QV4.Object._cuteAt(address)

  @iterator.GET
  def _getIterator(self) -> Optional[QV4.OwnPropertyKeyIterator]:
    """
    Reads Qt's data member 'QV4::OwnPropertyKeyIterator *
    QV4::ObjectIterator::iterator'.
    """
    #  reads the data member OwnPropertyKeyIterator *
    #      QV4::ObjectIterator::iterator
    address = self.uglySide.call('ritual_get_3QV414ObjectIterator8iterator')
    return QV4.OwnPropertyKeyIterator._cuteAt(address)

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'uint QV4::ObjectIterator::flags'.
    """
    #  reads the data member uint QV4::ObjectIterator::flags
    return self.uglySide.call('ritual_get_3QV414ObjectIterator5flags')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::ObjectIterator::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine * QV4::ObjectIterator::engine
    self.uglySide.call(
        'ritual_set_3QV414ObjectIterator6engine', self._addressOf(value),
    )

  @object.SET
  def _setObject(self, value: QV4.Object) -> None:
    """
    Writes Qt's data member 'QV4::Object * QV4::ObjectIterator::object'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Object, NoneType)):
      raise TypeException('object', value, QV4.Object, NoneType)
    #  writes the data member Object * QV4::ObjectIterator::object
    self.uglySide.call(
        'ritual_set_3QV414ObjectIterator6object', self._addressOf(value),
    )

  @iterator.SET
  def _setIterator(self, value: QV4.OwnPropertyKeyIterator) -> None:
    """
    Writes Qt's data member 'QV4::OwnPropertyKeyIterator *
    QV4::ObjectIterator::iterator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.OwnPropertyKeyIterator, NoneType)):
      raise TypeException(
          'iterator', value, QV4.OwnPropertyKeyIterator, NoneType)
    #  writes the data member OwnPropertyKeyIterator *
    #      QV4::ObjectIterator::iterator
    self.uglySide.call(
        'ritual_set_3QV414ObjectIterator8iterator', self._addressOf(value),
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::ObjectIterator::flags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member uint QV4::ObjectIterator::flags
    self.uglySide.call('ritual_set_3QV414ObjectIterator5flags', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ObjectIterator:
    """
    Gives a new QV4::ObjectIterator made by Qt's copy constructor: a C++
    QV4::ObjectIterator of its own, which Python owns, holding what this one
    holds.
    """
    return ObjectIterator(self)

  def __deepcopy__(self, memo: dict) -> ObjectIterator:
    """As '__copy__': C++ copies a QV4::ObjectIterator whole."""
    return ObjectIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Scope'], WAIT['QV4.Object'], int)
  @overload(WAIT['QV4.Scope'], NoneType, int)
  def __init__(
      self,
      scope: QV4.Scope,
      o: Optional[QV4.Object],
      flags: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QV4::ObjectIterator::ObjectIterator(Scope
    &scope, const Object *o, uint flags)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-objectiterator.html#ObjectIterator

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    o : Optional[QV4.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : int
      Passed on as it is.
    """
    #  QV4::ObjectIterator::ObjectIterator(Scope &scope, const Object *o,
    #      uint flags)
    self._noteCreation(ObjectIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV414ObjectIteratorC1ERNS_5ScopeEPKNS_6ObjectEj',
        self._addressOf(scope), self._addressOf(o), flags,
    ))

  @overload(THIS)
  def __init__(self, other: ObjectIterator) -> None:
    """
    Notes what was given, for Qt's 'QV4::ObjectIterator::ObjectIterator(const
    QV4::ObjectIterator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-objectiterator.html#ObjectIterator

    Parameters
    ----------

    other : ObjectIterator
      Passed on as a value: Qt reads the C++ QV4::ObjectIterator, which stays
      Python's own.
    """
    #  QV4::ObjectIterator::ObjectIterator(const QV4::ObjectIterator &other)
    self._noteCreation(ObjectIterator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV414ObjectIteratorC1ERKS0_',
        self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload()
  @overload(WAIT['QV4.Property'])
  @overload(NoneType)
  @overload(WAIT['QV4.Property'], WAIT['QV4.PropertyAttributes'])
  @overload(WAIT['QV4.Property'], NoneType)
  @overload(NoneType, WAIT['QV4.PropertyAttributes'])
  @overload(NoneType, NoneType)
  def next(
      self,
      pd: Optional[QV4.Property] = None,
      attributes: Optional[QV4.PropertyAttributes] = None,
  ) -> QV4.PropertyKey:
    """
    Calls Qt's 'PropertyKey QV4::ObjectIterator::next(Property *pd,
    PropertyAttributes *attributes)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-objectiterator.html#next

    Parameters
    ----------

    pd : Optional[QV4.Property]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    attributes : Optional[QV4.PropertyAttributes]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QV4.PropertyKey
      A new cute QV4::PropertyKey around the copy Qt gave back. Python owns
      it.
    """
    #  PropertyKey QV4::ObjectIterator::next(Property *pd, PropertyAttributes
    #      *attributes)
    address = self.uglySide.call(
        'ritual_ZN3QV414ObjectIterator4nextEPNS_8PropertyEPNS_18PropertyAtt'
        'ributesE',
        self._addressOf(pd), self._addressOf(attributes),
    )
    return QV4.PropertyKey._cuteOwning(address)

  @overload(WAIT['QV4.Value'])
  @overload(NoneType)
  def nextPropertyName(self, value: Optional[QV4.Value]) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::ObjectIterator::nextPropertyName(Value
    *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-objectiterator.html#nextPropertyName

    Parameters
    ----------

    value : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ReturnedValue QV4::ObjectIterator::nextPropertyName(Value *value)
    return self.uglySide.call(
        'ritual_ZN3QV414ObjectIterator16nextPropertyNameEPNS_5ValueE',
        self._addressOf(value),
    )

  @overload(WAIT['QV4.Value'])
  @overload(NoneType)
  def nextPropertyNameAsString(self, value: Optional[QV4.Value]) -> int:
    """
    Calls Qt's 'ReturnedValue
    QV4::ObjectIterator::nextPropertyNameAsString(Value *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-objectiterator.html#nextPropertyNameAsString

    Parameters
    ----------

    value : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ReturnedValue QV4::ObjectIterator::nextPropertyNameAsString(Value
    #      *value)
    return self.uglySide.call(
        'ritual_ZN3QV414ObjectIterator24nextPropertyNameAsStringEPNS_5Value'
        'E',
        self._addressOf(value),
    )

  @overload()
  def nextPropertyNameAsString(self) -> int:
    """
    Calls Qt's 'ReturnedValue
    QV4::ObjectIterator::nextPropertyNameAsString()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-objectiterator.html#nextPropertyNameAsString
    """
    #  ReturnedValue QV4::ObjectIterator::nextPropertyNameAsString()
    return self.uglySide.call(
        'ritual_ZN3QV414ObjectIterator24nextPropertyNameAsStringEv',
    )
