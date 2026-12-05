"""
QMqttServerConnectionPropertiesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttconnectionproperties_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMqttServerConnectionPropertiesData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from . import QMqtt, QMqttServerConnectionProperties


class QMqttServerConnectionPropertiesData(QSharedData):
  """
  The cute side of Qt's QMqttServerConnectionPropertiesData: a plain Python
  object standing in front of one C++ QMqttServerConnectionPropertiesData.

  It is built on the cute 'QSharedData', as Qt's
  QMqttServerConnectionPropertiesData is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QMqttServerConnectionPropertiesData around as a copy, so every
  C++ QMqttServerConnectionPropertiesData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QMqttServerConnectionPropertiesData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QMqttServerConnectionPropertiesData that Python can read are attributes, 12
  in all: 'details', 'reasonString', 'responseInformation',
  'serverReference', 'serverKeepAlive', 'maximumQoS', 'reasonCode', 'valid',
  'retainAvailable', 'wildcardSupported', 'subscriptionIdentifierSupported',
  'sharedSubscriptionSupported'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMqttServerConnectionPropertiesData::
    ~QMqttServerConnectionPropertiesData()': the destructor: Python removes
    its C++ QMqttServerConnectionPropertiesData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QMqttServerConnectionPropertiesData is created at the first use,
    not by 'QMqttServerConnectionPropertiesData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttServerConnectionPropertiesData back gives a copy
    the ritual made for Python, in a new cute
    QMqttServerConnectionPropertiesData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttServerConnectionPropertiesData'

  #  Qt's '~QMqttServerConnectionPropertiesData()'. Naming it makes this a
  #  value class: Python owns every C++ QMqttServerConnectionPropertiesData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QMqttServerConnectionPropertiesDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttServerConnectionPropertiesData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  details = Field()
  reasonString = Field()
  responseInformation = Field()
  serverReference = Field()
  serverKeepAlive = Field()
  maximumQoS = Field()
  reasonCode = Field()
  valid = Field()
  retainAvailable = Field()
  wildcardSupported = Field()
  subscriptionIdentifierSupported = Field()
  sharedSubscriptionSupported = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @details.GET
  def _getDetails(
      self,
  ) -> QMqttServerConnectionProperties.ServerPropertyDetails:
    """
    Reads Qt's data member
    'QMqttServerConnectionProperties::ServerPropertyDetails
    QMqttServerConnectionPropertiesData::details'.
    """
    #  reads the data member
    #      QMqttServerConnectionProperties::ServerPropertyDetails
    #      QMqttServerConnectionPropertiesData::details
    return QMqttServerConnectionProperties.ServerPropertyDetails(
        self.uglySide.call(
            'ritual_get_35QMqttServerConnectionPropertiesData7details',
        ))

  @reasonString.GET
  def _getReasonString(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttServerConnectionPropertiesData::reasonString'.
    """
    #  reads the data member QString
    #      QMqttServerConnectionPropertiesData::reasonString
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData12reasonString',
    )

  @responseInformation.GET
  def _getResponseInformation(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttServerConnectionPropertiesData::responseInformation'.
    """
    #  reads the data member QString
    #      QMqttServerConnectionPropertiesData::responseInformation
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData19responseInformat'
        'ion',
    )

  @serverReference.GET
  def _getServerReference(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttServerConnectionPropertiesData::serverReference'.
    """
    #  reads the data member QString
    #      QMqttServerConnectionPropertiesData::serverReference
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData15serverReference',
    )

  @serverKeepAlive.GET
  def _getServerKeepAlive(self) -> int:
    """
    Reads Qt's data member 'quint16
    QMqttServerConnectionPropertiesData::serverKeepAlive'.
    """
    #  reads the data member quint16
    #      QMqttServerConnectionPropertiesData::serverKeepAlive
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData15serverKeepAlive',
    )

  @maximumQoS.GET
  def _getMaximumQoS(self) -> int:
    """
    Reads Qt's data member 'quint8
    QMqttServerConnectionPropertiesData::maximumQoS'.
    """
    #  reads the data member quint8
    #      QMqttServerConnectionPropertiesData::maximumQoS
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData10maximumQoS',
    )

  @reasonCode.GET
  def _getReasonCode(self) -> QMqtt.ReasonCode:
    """
    Reads Qt's data member 'QMqtt::ReasonCode
    QMqttServerConnectionPropertiesData::reasonCode'.
    """
    #  reads the data member QMqtt::ReasonCode
    #      QMqttServerConnectionPropertiesData::reasonCode
    return QMqtt.ReasonCode(self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData10reasonCode',
    ))

  @valid.GET
  def _getValid(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttServerConnectionPropertiesData::valid'.
    """
    #  reads the data member bool QMqttServerConnectionPropertiesData::valid
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData5valid',
    )

  @retainAvailable.GET
  def _getRetainAvailable(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMqttServerConnectionPropertiesData::retainAvailable'.
    """
    #  reads the data member bool
    #      QMqttServerConnectionPropertiesData::retainAvailable
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData15retainAvailable',
    )

  @wildcardSupported.GET
  def _getWildcardSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMqttServerConnectionPropertiesData::wildcardSupported'.
    """
    #  reads the data member bool
    #      QMqttServerConnectionPropertiesData::wildcardSupported
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData17wildcardSupporte'
        'd',
    )

  @subscriptionIdentifierSupported.GET
  def _getSubscriptionIdentifierSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMqttServerConnectionPropertiesData::subscriptionIdentifierSupported'.
    """
    #  reads the data member bool QMqttServerConnectionPropertiesData::
    #      subscriptionIdentifierSupported
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData31subscriptionIden'
        'tifierSupported',
    )

  @sharedSubscriptionSupported.GET
  def _getSharedSubscriptionSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMqttServerConnectionPropertiesData::sharedSubscriptionSupported'.
    """
    #  reads the data member bool
    #      QMqttServerConnectionPropertiesData::sharedSubscriptionSupported
    return self.uglySide.call(
        'ritual_get_35QMqttServerConnectionPropertiesData27sharedSubscripti'
        'onSupported',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @details.SET
  def _setDetails(
      self,
      value: QMqttServerConnectionProperties.ServerPropertyDetails,
  ) -> None:
    """
    Writes Qt's data member
    'QMqttServerConnectionProperties::ServerPropertyDetails
    QMqttServerConnectionPropertiesData::details'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqttServerConnectionProperties.ServerPropertyDetails):
      raise TypeException(
          'details', value, QMqttServerConnectionProperties.ServerPropertyDetails)
    #  writes the data member
    #      QMqttServerConnectionProperties::ServerPropertyDetails
    #      QMqttServerConnectionPropertiesData::details
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData7details',
        value.value,
    )

  @reasonString.SET
  def _setReasonString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttServerConnectionPropertiesData::reasonString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('reasonString', value, str)
    #  writes the data member QString
    #      QMqttServerConnectionPropertiesData::reasonString
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData12reasonString',
        value,
    )

  @responseInformation.SET
  def _setResponseInformation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttServerConnectionPropertiesData::responseInformation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('responseInformation', value, str)
    #  writes the data member QString
    #      QMqttServerConnectionPropertiesData::responseInformation
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData19responseInformat'
        'ion',
        value,
    )

  @serverReference.SET
  def _setServerReference(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttServerConnectionPropertiesData::serverReference'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('serverReference', value, str)
    #  writes the data member QString
    #      QMqttServerConnectionPropertiesData::serverReference
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData15serverReference',
        value,
    )

  @serverKeepAlive.SET
  def _setServerKeepAlive(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QMqttServerConnectionPropertiesData::serverKeepAlive'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serverKeepAlive', value, int)
    #  writes the data member quint16
    #      QMqttServerConnectionPropertiesData::serverKeepAlive
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData15serverKeepAlive',
        value,
    )

  @maximumQoS.SET
  def _setMaximumQoS(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QMqttServerConnectionPropertiesData::maximumQoS'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumQoS', value, int)
    #  writes the data member quint8
    #      QMqttServerConnectionPropertiesData::maximumQoS
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData10maximumQoS',
        value,
    )

  @reasonCode.SET
  def _setReasonCode(self, value: QMqtt.ReasonCode) -> None:
    """
    Writes Qt's data member 'QMqtt::ReasonCode
    QMqttServerConnectionPropertiesData::reasonCode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqtt.ReasonCode):
      raise TypeException('reasonCode', value, QMqtt.ReasonCode)
    #  writes the data member QMqtt::ReasonCode
    #      QMqttServerConnectionPropertiesData::reasonCode
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData10reasonCode',
        value.value,
    )

  @valid.SET
  def _setValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttServerConnectionPropertiesData::valid'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('valid', value, bool)
    #  writes the data member bool QMqttServerConnectionPropertiesData::valid
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData5valid', value,
    )

  @retainAvailable.SET
  def _setRetainAvailable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttServerConnectionPropertiesData::retainAvailable'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('retainAvailable', value, bool)
    #  writes the data member bool
    #      QMqttServerConnectionPropertiesData::retainAvailable
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData15retainAvailable',
        value,
    )

  @wildcardSupported.SET
  def _setWildcardSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttServerConnectionPropertiesData::wildcardSupported'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wildcardSupported', value, bool)
    #  writes the data member bool
    #      QMqttServerConnectionPropertiesData::wildcardSupported
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData17wildcardSupporte'
        'd',
        value,
    )

  @subscriptionIdentifierSupported.SET
  def _setSubscriptionIdentifierSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttServerConnectionPropertiesData::subscriptionIdentifierSupported'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('subscriptionIdentifierSupported', value, bool)
    #  writes the data member bool QMqttServerConnectionPropertiesData::
    #      subscriptionIdentifierSupported
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData31subscriptionIden'
        'tifierSupported',
        value,
    )

  @sharedSubscriptionSupported.SET
  def _setSharedSubscriptionSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttServerConnectionPropertiesData::sharedSubscriptionSupported'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sharedSubscriptionSupported', value, bool)
    #  writes the data member bool
    #      QMqttServerConnectionPropertiesData::sharedSubscriptionSupported
    self.uglySide.call(
        'ritual_set_35QMqttServerConnectionPropertiesData27sharedSubscripti'
        'onSupported',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttServerConnectionPropertiesData:
    """
    Gives a new QMqttServerConnectionPropertiesData made by Qt's copy
    constructor: a C++ QMqttServerConnectionPropertiesData of its own, which
    Python owns, holding what this one holds.
    """
    return QMqttServerConnectionPropertiesData(self)

  def __deepcopy__(self, memo: dict) -> QMqttServerConnectionPropertiesData:
    """As '__copy__': C++ copies a QMqttServerConnectionPropertiesData whole."""
    return QMqttServerConnectionPropertiesData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMqttServerConnectionPropertiesData::
    QMqttServerConnectionPropertiesData()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttserverconnectionpropertiesdata.html
    """
    #  QMqttServerConnectionPropertiesData::
    #      QMqttServerConnectionPropertiesData()
    self._noteCreation(
        QMqttServerConnectionPropertiesData, lambda: Rituals.callFrom(
            'QtMqtt', 'ritual_ZN35QMqttServerConnectionPropertiesDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QMqttServerConnectionPropertiesData) -> None:
    """
    Notes what was given, for Qt's 'QMqttServerConnectionPropertiesData::
    QMqttServerConnectionPropertiesData(const
    QMqttServerConnectionPropertiesData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttserverconnectionpropertiesdata.html

    Parameters
    ----------

    other : QMqttServerConnectionPropertiesData
      Passed on as a value: Qt reads the C++
      QMqttServerConnectionPropertiesData, which stays Python's own.
    """
    #  QMqttServerConnectionPropertiesData::
    #      QMqttServerConnectionPropertiesData(const
    #      QMqttServerConnectionPropertiesData &other)
    self._noteCreation(
        QMqttServerConnectionPropertiesData, lambda: Rituals.callFrom(
            'QtMqtt',
            'ritual_ZN35QMqttServerConnectionPropertiesDataC1ERKS_',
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
