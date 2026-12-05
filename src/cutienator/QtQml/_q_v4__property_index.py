"""
QV4::PropertyIndex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4property_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::PropertyIndex to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PropertyIndex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::PropertyIndex: a plain Python object standing in
  front of one C++ QV4::PropertyIndex.

  C++ hands a QV4::PropertyIndex around as a copy, so every C++
  QV4::PropertyIndex behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::PropertyIndex that has a ritual and that Python
  can call so far, 2 names in all: 'set', 'isNull'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::PropertyIndex that Python can read are attributes, 2 in all: 'base',
  'slot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Value *QV4::PropertyIndex::operator->() const': an operator
    Python has no name for.
  - Qt's 'const Value &QV4::PropertyIndex::operator*() const': an operator
    Python has no name for.
  - Qt's 'QV4::PropertyIndex::~PropertyIndex()': the destructor: Python
    removes its C++ QV4::PropertyIndex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::PropertyIndex is created at the first use, not by
    'QV4::PropertyIndex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::PropertyIndex back gives a copy the ritual made
    for Python, in a new cute QV4::PropertyIndex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::PropertyIndex'

  #  Qt's '~QV4::PropertyIndex()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::PropertyIndex behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN3QV413PropertyIndexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::PropertyIndex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  base = Field()
  slot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.GET
  def _getBase(self) -> Optional[QV4.Heap.Base]:
    """
    Reads Qt's data member 'QV4::Heap::Base * QV4::PropertyIndex::base'.
    """
    #  reads the data member Heap::Base * QV4::PropertyIndex::base
    address = self.uglySide.call('ritual_get_3QV413PropertyIndex4base')
    return QV4.Heap.Base._cuteAt(address)

  @slot.GET
  def _getSlot(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::PropertyIndex::slot'.
    """
    #  reads the data member Value * QV4::PropertyIndex::slot
    address = self.uglySide.call('ritual_get_3QV413PropertyIndex4slot')
    return QV4.Value._cuteAt(address)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QV4::PropertyIndex::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyindex.html#isNull
    """
    #  bool QV4::PropertyIndex::isNull() const
    return self.uglySide.call('ritual_ZNK3QV413PropertyIndex6isNullEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.SET
  def _setBase(self, value: QV4.Heap.Base) -> None:
    """
    Writes Qt's data member 'QV4::Heap::Base * QV4::PropertyIndex::base'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.Base, NoneType)):
      raise TypeException('base', value, QV4.Heap.Base, NoneType)
    #  writes the data member Heap::Base * QV4::PropertyIndex::base
    self.uglySide.call(
        'ritual_set_3QV413PropertyIndex4base', self._addressOf(value),
    )

  @slot.SET
  def _setSlot(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::PropertyIndex::slot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('slot', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::PropertyIndex::slot
    self.uglySide.call(
        'ritual_set_3QV413PropertyIndex4slot', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertyIndex:
    """
    Gives a new QV4::PropertyIndex made by Qt's copy constructor: a C++
    QV4::PropertyIndex of its own, which Python owns, holding what this one
    holds.
    """
    return PropertyIndex(self)

  def __deepcopy__(self, memo: dict) -> PropertyIndex:
    """As '__copy__': C++ copies a QV4::PropertyIndex whole."""
    return PropertyIndex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::PropertyIndex::PropertyIndex()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-propertyindex.html#PropertyIndex
    """
    #  QV4::PropertyIndex::PropertyIndex()
    self._noteCreation(PropertyIndex, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV413PropertyIndexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertyIndex) -> None:
    """
    Notes what was given, for Qt's 'QV4::PropertyIndex::PropertyIndex(const
    QV4::PropertyIndex &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-propertyindex.html#PropertyIndex

    Parameters
    ----------

    other : PropertyIndex
      Passed on as a value: Qt reads the C++ QV4::PropertyIndex, which stays
      Python's own.
    """
    #  QV4::PropertyIndex::PropertyIndex(const QV4::PropertyIndex &other)
    self._noteCreation(PropertyIndex, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV413PropertyIndexC1ERKS0_',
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

  @overload(WAIT['QV4.EngineBase'], WAIT['QV4.Value'])
  @overload(NoneType, WAIT['QV4.Value'])
  def set(self, e: Optional[QV4.EngineBase], newVal: QV4.Value) -> None:
    """
    Calls Qt's 'void QV4::PropertyIndex::set(EngineBase *e, Value newVal)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyindex.html#set

    Parameters
    ----------

    e : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newVal : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  void QV4::PropertyIndex::set(EngineBase *e, Value newVal)
    self.uglySide.call(
        'ritual_ZN3QV413PropertyIndex3setEPNS_10EngineBaseENS_5ValueE',
        self._addressOf(e), self._valueOf(newVal),
    )
