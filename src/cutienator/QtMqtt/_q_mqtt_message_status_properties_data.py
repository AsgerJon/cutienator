"""
QMqttMessageStatusPropertiesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttpublishproperties_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMqttMessageStatusPropertiesData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData
from . import QMqtt


class QMqttMessageStatusPropertiesData(QSharedData):
  """
  The cute side of Qt's QMqttMessageStatusPropertiesData: a plain Python
  object standing in front of one C++ QMqttMessageStatusPropertiesData.

  It is built on the cute 'QSharedData', as Qt's
  QMqttMessageStatusPropertiesData is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QMqttMessageStatusPropertiesData around as a copy, so every C++
  QMqttMessageStatusPropertiesData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QMqttMessageStatusPropertiesData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QMqttMessageStatusPropertiesData that Python can read are attributes, 3 in
  all: 'userProperties', 'reasonString', 'reasonCode'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QMqttMessageStatusPropertiesData::~QMqttMessageStatusPropertiesData()':
    the destructor: Python removes its C++ QMqttMessageStatusPropertiesData
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMqttMessageStatusPropertiesData is created at the first use, not
    by 'QMqttMessageStatusPropertiesData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttMessageStatusPropertiesData back gives a copy
    the ritual made for Python, in a new cute
    QMqttMessageStatusPropertiesData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttMessageStatusPropertiesData'

  #  Qt's '~QMqttMessageStatusPropertiesData()'. Naming it makes this a value
  #  class: Python owns every C++ QMqttMessageStatusPropertiesData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QMqttMessageStatusPropertiesDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttMessageStatusPropertiesData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  userProperties = Field()
  reasonString = Field()
  reasonCode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userProperties.GET
  def _getUserProperties(self) -> QMqttUserProperties:
    """
    Reads Qt's data member 'QMqttUserProperties
    QMqttMessageStatusPropertiesData::userProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttMessageStatusPropertiesData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMqttUserProperties
    #      QMqttMessageStatusPropertiesData::userProperties
    address = self.uglySide.call(
        'ritual_get_32QMqttMessageStatusPropertiesData14userProperties',
    )
    from . import QMqttUserProperties
    return QMqttUserProperties._cuteInside(address, self)

  @reasonString.GET
  def _getReasonString(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttMessageStatusPropertiesData::reasonString'.
    """
    #  reads the data member QString
    #      QMqttMessageStatusPropertiesData::reasonString
    return self.uglySide.call(
        'ritual_get_32QMqttMessageStatusPropertiesData12reasonString',
    )

  @reasonCode.GET
  def _getReasonCode(self) -> QMqtt.ReasonCode:
    """
    Reads Qt's data member 'QMqtt::ReasonCode
    QMqttMessageStatusPropertiesData::reasonCode'.
    """
    #  reads the data member QMqtt::ReasonCode
    #      QMqttMessageStatusPropertiesData::reasonCode
    return QMqtt.ReasonCode(self.uglySide.call(
        'ritual_get_32QMqttMessageStatusPropertiesData10reasonCode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userProperties.SET
  def _setUserProperties(self, value: QMqttUserProperties) -> None:
    """
    Writes Qt's data member 'QMqttUserProperties
    QMqttMessageStatusPropertiesData::userProperties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMqttUserProperties
    if not isinstance(value, QMqttUserProperties):
      raise TypeException('userProperties', value, QMqttUserProperties)
    #  writes the data member QMqttUserProperties
    #      QMqttMessageStatusPropertiesData::userProperties
    self.uglySide.call(
        'ritual_set_32QMqttMessageStatusPropertiesData14userProperties',
        self._valueOf(value),
    )

  @reasonString.SET
  def _setReasonString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttMessageStatusPropertiesData::reasonString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('reasonString', value, str)
    #  writes the data member QString
    #      QMqttMessageStatusPropertiesData::reasonString
    self.uglySide.call(
        'ritual_set_32QMqttMessageStatusPropertiesData12reasonString', value,
    )

  @reasonCode.SET
  def _setReasonCode(self, value: QMqtt.ReasonCode) -> None:
    """
    Writes Qt's data member 'QMqtt::ReasonCode
    QMqttMessageStatusPropertiesData::reasonCode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqtt.ReasonCode):
      raise TypeException('reasonCode', value, QMqtt.ReasonCode)
    #  writes the data member QMqtt::ReasonCode
    #      QMqttMessageStatusPropertiesData::reasonCode
    self.uglySide.call(
        'ritual_set_32QMqttMessageStatusPropertiesData10reasonCode',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttMessageStatusPropertiesData:
    """
    Gives a new QMqttMessageStatusPropertiesData made by Qt's copy
    constructor: a C++ QMqttMessageStatusPropertiesData of its own, which
    Python owns, holding what this one holds.
    """
    return QMqttMessageStatusPropertiesData(self)

  def __deepcopy__(self, memo: dict) -> QMqttMessageStatusPropertiesData:
    """As '__copy__': C++ copies a QMqttMessageStatusPropertiesData whole."""
    return QMqttMessageStatusPropertiesData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMqttMessageStatusPropertiesData::QMqttMessageStatusPropertiesData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttmessagestatuspropertiesdata.html
    """
    #  QMqttMessageStatusPropertiesData::QMqttMessageStatusPropertiesData()
    self._noteCreation(
        QMqttMessageStatusPropertiesData, lambda: Rituals.callFrom(
            'QtMqtt', 'ritual_ZN32QMqttMessageStatusPropertiesDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QMqttMessageStatusPropertiesData) -> None:
    """
    Notes what was given, for Qt's
    'QMqttMessageStatusPropertiesData::QMqttMessageStatusPropertiesData(const
    QMqttMessageStatusPropertiesData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttmessagestatuspropertiesdata.html

    Parameters
    ----------

    other : QMqttMessageStatusPropertiesData
      Passed on as a value: Qt reads the C++
      QMqttMessageStatusPropertiesData, which stays Python's own.
    """
    #  QMqttMessageStatusPropertiesData::
    #      QMqttMessageStatusPropertiesData(const
    #      QMqttMessageStatusPropertiesData &other)
    self._noteCreation(
        QMqttMessageStatusPropertiesData, lambda: Rituals.callFrom(
            'QtMqtt', 'ritual_ZN32QMqttMessageStatusPropertiesDataC1ERKS_',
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
