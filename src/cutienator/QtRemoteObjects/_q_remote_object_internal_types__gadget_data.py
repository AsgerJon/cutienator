"""
QRemoteObjectInternalTypes::GadgetData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::GadgetData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class GadgetData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::GadgetData: a plain
  Python object standing in front of one C++
  QRemoteObjectInternalTypes::GadgetData.

  C++ hands a QRemoteObjectInternalTypes::GadgetData around as a copy, so
  every C++ QRemoteObjectInternalTypes::GadgetData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::GadgetData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::GadgetData that Python can read are attributes,
  2 in all: 'properties', 'enums'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::GadgetData::~GadgetData()': the
    destructor: Python removes its C++ QRemoteObjectInternalTypes::GadgetData
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::GadgetData is created at the first
    use, not by 'QRemoteObjectInternalTypes::GadgetData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::GadgetData back gives a
    copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::GadgetData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::GadgetData'

  #  Qt's '~QRemoteObjectInternalTypes::GadgetData()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QRemoteObjectInternalTypes::GadgetData behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN26QRemoteObjectInternalTypes10GadgetDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::GadgetData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  properties = Field()
  enums = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @properties.GET
  def _getProperties(
      self,
  ) -> QList[QRemoteObjectInternalTypes.GadgetProperty]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::GadgetProperty>
    QRemoteObjectInternalTypes::GadgetData::properties' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRemoteObjectInternalTypes::GadgetData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<GadgetProperty>
    #      QRemoteObjectInternalTypes::GadgetData::properties
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes10GadgetData10properties',
    )
    return QList[QRemoteObjectInternalTypes.GadgetProperty]._cuteInside(address, self)

  @enums.GET
  def _getEnums(self) -> QList[QRemoteObjectInternalTypes.EnumData]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::EnumData>
    QRemoteObjectInternalTypes::GadgetData::enums' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::GadgetData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<EnumData>
    #      QRemoteObjectInternalTypes::GadgetData::enums
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes10GadgetData5enums',
    )
    return QList[QRemoteObjectInternalTypes.EnumData]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @properties.SET
  def _setProperties(
      self,
      value: QList[QRemoteObjectInternalTypes.GadgetProperty],
  ) -> None:
    """
    Writes Qt's data member
    'QList<QRemoteObjectInternalTypes::GadgetProperty>
    QRemoteObjectInternalTypes::GadgetData::properties'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.GadgetProperty](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.GadgetProperty]):
      raise TypeException(
          'properties', value, QList[QRemoteObjectInternalTypes.GadgetProperty])
    #  writes the data member QList<GadgetProperty>
    #      QRemoteObjectInternalTypes::GadgetData::properties
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes10GadgetData10properties',
        self._valueOf(value),
    )

  @enums.SET
  def _setEnums(
      self,
      value: QList[QRemoteObjectInternalTypes.EnumData],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectInternalTypes::EnumData>
    QRemoteObjectInternalTypes::GadgetData::enums'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.EnumData](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.EnumData]):
      raise TypeException(
          'enums', value, QList[QRemoteObjectInternalTypes.EnumData])
    #  writes the data member QList<EnumData>
    #      QRemoteObjectInternalTypes::GadgetData::enums
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes10GadgetData5enums',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GadgetData:
    """
    Gives a new QRemoteObjectInternalTypes::GadgetData made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::GadgetData of its own,
    which Python owns, holding what this one holds.
    """
    return GadgetData(self)

  def __deepcopy__(self, memo: dict) -> GadgetData:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::GadgetData whole."""
    return GadgetData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::GadgetData::GadgetData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-gadgetdata.html
    """
    #  QRemoteObjectInternalTypes::GadgetData::GadgetData()
    self._noteCreation(GadgetData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes10GadgetDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GadgetData) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::GadgetData::GadgetData(const
    QRemoteObjectInternalTypes::GadgetData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-gadgetdata.html

    Parameters
    ----------

    other : GadgetData
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::GadgetData, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::GadgetData::GadgetData(const
    #      QRemoteObjectInternalTypes::GadgetData &other)
    self._noteCreation(GadgetData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes10GadgetDataC1ERKS0_',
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
