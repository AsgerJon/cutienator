"""
QPropertyProxyBindingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyProxyBindingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPropertyProxyBindingData: a plain Python object
  standing in front of one C++ QPropertyProxyBindingData.

  C++ hands a QPropertyProxyBindingData around as a copy, so every C++
  QPropertyProxyBindingData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPropertyProxyBindingData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPropertyProxyBindingData that Python can read are attributes, 3 in all:
  'd_ptr', 'originalBindingData', 'propertyData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyProxyBindingData::~QPropertyProxyBindingData()': the
    destructor: Python removes its C++ QPropertyProxyBindingData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QPropertyProxyBindingData is created at the first use, not by
    'QPropertyProxyBindingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyProxyBindingData back gives a copy the
    ritual made for Python, in a new cute QPropertyProxyBindingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyProxyBindingData'

  #  Qt's '~QPropertyProxyBindingData()'. Naming it makes this a value class:
  #  Python owns every C++ QPropertyProxyBindingData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QPropertyProxyBindingDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyProxyBindingData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d_ptr = Field()
  originalBindingData = Field()
  propertyData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> int:
    """
    Reads Qt's data member 'quintptr QPropertyProxyBindingData::d_ptr'.
    """
    #  reads the data member quintptr QPropertyProxyBindingData::d_ptr
    return self.uglySide.call('ritual_get_25QPropertyProxyBindingData5d_ptr')

  @originalBindingData.GET
  def _getOriginalBindingData(
      self,
  ) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Reads Qt's data member 'const QtPrivate::QPropertyBindingData *
    QPropertyProxyBindingData::originalBindingData'.
    """
    #  reads the data member const QtPrivate::QPropertyBindingData *
    #      QPropertyProxyBindingData::originalBindingData
    address = self.uglySide.call(
        'ritual_get_25QPropertyProxyBindingData19originalBindingData',
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  @propertyData.GET
  def _getPropertyData(self) -> Optional[QUntypedPropertyData]:
    """
    Reads Qt's data member 'QUntypedPropertyData *
    QPropertyProxyBindingData::propertyData'.
    """
    #  reads the data member QUntypedPropertyData *
    #      QPropertyProxyBindingData::propertyData
    address = self.uglySide.call(
        'ritual_get_25QPropertyProxyBindingData12propertyData',
    )
    from . import QUntypedPropertyData
    return QUntypedPropertyData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QPropertyProxyBindingData::d_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('d_ptr', value, int)
    #  writes the data member quintptr QPropertyProxyBindingData::d_ptr
    self.uglySide.call('ritual_set_25QPropertyProxyBindingData5d_ptr', value)

  @originalBindingData.SET
  def _setOriginalBindingData(
      self,
      value: QtPrivate.QPropertyBindingData,
  ) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QPropertyBindingData *
    QPropertyProxyBindingData::originalBindingData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QPropertyBindingData, NoneType)):
      raise TypeException(
          'originalBindingData', value, QtPrivate.QPropertyBindingData, NoneType)
    #  writes the data member const QtPrivate::QPropertyBindingData *
    #      QPropertyProxyBindingData::originalBindingData
    self.uglySide.call(
        'ritual_set_25QPropertyProxyBindingData19originalBindingData',
        self._addressOf(value),
    )

  @propertyData.SET
  def _setPropertyData(self, value: QUntypedPropertyData) -> None:
    """
    Writes Qt's data member 'QUntypedPropertyData *
    QPropertyProxyBindingData::propertyData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QUntypedPropertyData
    if not isinstance(value, (QUntypedPropertyData, NoneType)):
      raise TypeException(
          'propertyData', value, QUntypedPropertyData, NoneType)
    #  writes the data member QUntypedPropertyData *
    #      QPropertyProxyBindingData::propertyData
    self.uglySide.call(
        'ritual_set_25QPropertyProxyBindingData12propertyData',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyProxyBindingData:
    """
    Gives a new QPropertyProxyBindingData made by Qt's copy constructor: a
    C++ QPropertyProxyBindingData of its own, which Python owns, holding what
    this one holds.
    """
    return QPropertyProxyBindingData(self)

  def __deepcopy__(self, memo: dict) -> QPropertyProxyBindingData:
    """As '__copy__': C++ copies a QPropertyProxyBindingData whole."""
    return QPropertyProxyBindingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyProxyBindingData::QPropertyProxyBindingData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyproxybindingdata.html
    """
    #  QPropertyProxyBindingData::QPropertyProxyBindingData()
    self._noteCreation(QPropertyProxyBindingData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPropertyProxyBindingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPropertyProxyBindingData) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyProxyBindingData::QPropertyProxyBindingData(const
    QPropertyProxyBindingData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyproxybindingdata.html

    Parameters
    ----------

    other : QPropertyProxyBindingData
      Passed on as a value: Qt reads the C++ QPropertyProxyBindingData, which
      stays Python's own.
    """
    #  QPropertyProxyBindingData::QPropertyProxyBindingData(const
    #      QPropertyProxyBindingData &other)
    self._noteCreation(QPropertyProxyBindingData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPropertyProxyBindingDataC1ERKS_',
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
