"""
QtMetaContainerPrivate::QMetaSequenceInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QtMetaContainerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaSequenceInterface(QtMetaContainerPrivate.QMetaContainerInterface):
  """
  The cute side of Qt's QtMetaContainerPrivate::QMetaSequenceInterface: a
  plain Python object standing in front of one C++
  QtMetaContainerPrivate::QMetaSequenceInterface.

  It is built on the cute 'QtMetaContainerPrivate::QMetaContainerInterface',
  as Qt's QtMetaContainerPrivate::QMetaSequenceInterface is built on Qt's
  QtMetaContainerPrivate::QMetaContainerInterface, and has everything that
  class has.

  C++ hands a QtMetaContainerPrivate::QMetaSequenceInterface around as a
  copy, so every C++ QtMetaContainerPrivate::QMetaSequenceInterface behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMetaContainerPrivate::QMetaSequenceInterface yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtMetaContainerPrivate::QMetaSequenceInterface that Python can read
  are attributes, 12 in all: 'valueMetaType', 'addRemoveCapabilities',
  'valueAtIndexFn', 'setValueAtIndexFn', 'addValueFn', 'removeValueFn',
  'valueAtIteratorFn', 'setValueAtIteratorFn', 'insertValueAtIteratorFn',
  'valueAtConstIteratorFn', 'eraseValueAtIteratorFn',
  'eraseRangeAtIteratorFn'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtMetaContainerPrivate::QMetaSequenceInterface::~QMetaSequenceInterface(
    )': the destructor: Python removes its C++
    QtMetaContainerPrivate::QMetaSequenceInterface by it, and has no other
    use for it.
  - Qt's 'writes the data member ValueAtIndexFn
    QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIndexFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SetValueAtIndexFn
    QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIndexFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AddValueFn
    QtMetaContainerPrivate::QMetaSequenceInterface::addValueFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member RemoveValueFn
    QtMetaContainerPrivate::QMetaSequenceInterface::removeValueFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SetValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member InsertValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::insertValueAtIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::valueAtConstIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member EraseValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::eraseValueAtIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member EraseRangeAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::eraseRangeAtIteratorFn':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::QMetaSequenceInterface is created at the
    first use, not by 'QtMetaContainerPrivate::QMetaSequenceInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::QMetaSequenceInterface back
    gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::QMetaSequenceInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::QMetaSequenceInterface'

  #  Qt's '~QtMetaContainerPrivate::QMetaSequenceInterface()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMetaContainerPrivate::QMetaSequenceInterface behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate22QMetaSequenceInterfaceD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMetaContainerPrivate::QMetaSequenceInterface,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  valueMetaType = Field()
  addRemoveCapabilities = Field()
  valueAtIndexFn = Field()
  setValueAtIndexFn = Field()
  addValueFn = Field()
  removeValueFn = Field()
  valueAtIteratorFn = Field()
  setValueAtIteratorFn = Field()
  insertValueAtIteratorFn = Field()
  valueAtConstIteratorFn = Field()
  eraseValueAtIteratorFn = Field()
  eraseRangeAtIteratorFn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @valueMetaType.GET
  def _getValueMetaType(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QtMetaContainerPrivate::QMetaSequenceInterface::valueMetaType'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QtMetaContainerPrivate::QMetaSequenceInterface::valueMetaType
    address = self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface13value'
        'MetaType',
    )
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @addRemoveCapabilities.GET
  def _getAddRemoveCapabilities(
      self,
  ) -> QtMetaContainerPrivate.AddRemoveCapabilities:
    """
    Reads Qt's data member 'QtMetaContainerPrivate::AddRemoveCapabilities
    QtMetaContainerPrivate::QMetaSequenceInterface::addRemoveCapabilities'.
    """
    #  reads the data member AddRemoveCapabilities
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      addRemoveCapabilities
    return QtMetaContainerPrivate.AddRemoveCapabilities(self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface21addRe'
        'moveCapabilities',
    ))

  @valueAtIndexFn.GET
  def _getValueAtIndexFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::ValueAtIndexFn
    QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIndexFn'.
    """
    #  reads the data member ValueAtIndexFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIndexFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface14value'
        'AtIndexFn',
    )

  @setValueAtIndexFn.GET
  def _getSetValueAtIndexFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::SetValueAtIndexFn
    QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIndexFn'.
    """
    #  reads the data member SetValueAtIndexFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIndexFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface17setVa'
        'lueAtIndexFn',
    )

  @addValueFn.GET
  def _getAddValueFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::AddValueFn
    QtMetaContainerPrivate::QMetaSequenceInterface::addValueFn'.
    """
    #  reads the data member AddValueFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::addValueFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface10addVa'
        'lueFn',
    )

  @removeValueFn.GET
  def _getRemoveValueFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::RemoveValueFn
    QtMetaContainerPrivate::QMetaSequenceInterface::removeValueFn'.
    """
    #  reads the data member RemoveValueFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::removeValueFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface13remov'
        'eValueFn',
    )

  @valueAtIteratorFn.GET
  def _getValueAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::ValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIteratorFn'.
    """
    #  reads the data member ValueAtIteratorFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface17value'
        'AtIteratorFn',
    )

  @setValueAtIteratorFn.GET
  def _getSetValueAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::SetValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIteratorFn'.
    """
    #  reads the data member SetValueAtIteratorFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      setValueAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface20setVa'
        'lueAtIteratorFn',
    )

  @insertValueAtIteratorFn.GET
  def _getInsertValueAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::InsertValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::insertValueAtIteratorFn'.
    """
    #  reads the data member InsertValueAtIteratorFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      insertValueAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface23inser'
        'tValueAtIteratorFn',
    )

  @valueAtConstIteratorFn.GET
  def _getValueAtConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::ValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::valueAtConstIteratorFn'.
    """
    #  reads the data member ValueAtIteratorFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      valueAtConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface22value'
        'AtConstIteratorFn',
    )

  @eraseValueAtIteratorFn.GET
  def _getEraseValueAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::EraseValueAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::eraseValueAtIteratorFn'.
    """
    #  reads the data member EraseValueAtIteratorFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      eraseValueAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface22erase'
        'ValueAtIteratorFn',
    )

  @eraseRangeAtIteratorFn.GET
  def _getEraseRangeAtIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaSequenceInterface::EraseRangeAtIteratorFn
    QtMetaContainerPrivate::QMetaSequenceInterface::eraseRangeAtIteratorFn'.
    """
    #  reads the data member EraseRangeAtIteratorFn
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      eraseRangeAtIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface22erase'
        'RangeAtIteratorFn',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @valueMetaType.SET
  def _setValueMetaType(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QtMetaContainerPrivate::QMetaSequenceInterface::valueMetaType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'valueMetaType', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QtMetaContainerPrivate::QMetaSequenceInterface::valueMetaType
    self.uglySide.call(
        'ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface13value'
        'MetaType',
        self._addressOf(value),
    )

  @addRemoveCapabilities.SET
  def _setAddRemoveCapabilities(
      self,
      value: QtMetaContainerPrivate.AddRemoveCapabilities,
  ) -> None:
    """
    Writes Qt's data member 'QtMetaContainerPrivate::AddRemoveCapabilities
    QtMetaContainerPrivate::QMetaSequenceInterface::addRemoveCapabilities'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtMetaContainerPrivate.AddRemoveCapabilities):
      raise TypeException(
          'addRemoveCapabilities', value, QtMetaContainerPrivate.AddRemoveCapabilities)
    #  writes the data member AddRemoveCapabilities
    #      QtMetaContainerPrivate::QMetaSequenceInterface::
    #      addRemoveCapabilities
    self.uglySide.call(
        'ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface21addRe'
        'moveCapabilities',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaSequenceInterface:
    """
    Gives a new QtMetaContainerPrivate::QMetaSequenceInterface made by Qt's
    copy constructor: a C++ QtMetaContainerPrivate::QMetaSequenceInterface of
    its own, which Python owns, holding what this one holds.
    """
    return QMetaSequenceInterface(self)

  def __deepcopy__(self, memo: dict) -> QMetaSequenceInterface:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::QMetaSequenceInterface whole."""
    return QMetaSequenceInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::QMetaSequenceInterface::QMetaSequenceInterface(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-qmetasequenceinterface.html
    """
    #  QtMetaContainerPrivate::QMetaSequenceInterface::
    #      QMetaSequenceInterface()
    self._noteCreation(QMetaSequenceInterface, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate22QMetaSequenceInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaSequenceInterface) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::QMetaSequenceInterface::QMetaSequenceInterface(
    const QtMetaContainerPrivate::QMetaSequenceInterface &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-qmetasequenceinterface.html

    Parameters
    ----------

    other : QMetaSequenceInterface
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::QMetaSequenceInterface, which stays Python's
      own.
    """
    #  QtMetaContainerPrivate::QMetaSequenceInterface::
    #      QMetaSequenceInterface(const
    #      QtMetaContainerPrivate::QMetaSequenceInterface &other)
    self._noteCreation(QMetaSequenceInterface, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate22QMetaSequenceInterfaceC1ERKS0_',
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
