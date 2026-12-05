"""
QMqttPublishPropertiesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttpublishproperties_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMqttPublishPropertiesData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QMqtt, QMqttPublishProperties


class QMqttPublishPropertiesData(QSharedData):
  """
  The cute side of Qt's QMqttPublishPropertiesData: a plain Python object
  standing in front of one C++ QMqttPublishPropertiesData.

  It is built on the cute 'QSharedData', as Qt's QMqttPublishPropertiesData
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QMqttPublishPropertiesData around as a copy, so every C++
  QMqttPublishPropertiesData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QMqttPublishPropertiesData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMqttPublishPropertiesData that Python can read are attributes, 9 in all:
  'responseTopic', 'contentType', 'correlationData', 'messageExpiry',
  'subscriptionIdentifier', 'details', 'topicAlias', 'payloadIndicator',
  'userProperties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMqttPublishPropertiesData::~QMqttPublishPropertiesData()': the
    destructor: Python removes its C++ QMqttPublishPropertiesData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QMqttPublishPropertiesData is created at the first use, not by
    'QMqttPublishPropertiesData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttPublishPropertiesData back gives a copy the
    ritual made for Python, in a new cute QMqttPublishPropertiesData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttPublishPropertiesData'

  #  Qt's '~QMqttPublishPropertiesData()'. Naming it makes this a value
  #  class: Python owns every C++ QMqttPublishPropertiesData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QMqttPublishPropertiesDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttPublishPropertiesData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  responseTopic = Field()
  contentType = Field()
  correlationData = Field()
  messageExpiry = Field()
  subscriptionIdentifier = Field()
  details = Field()
  topicAlias = Field()
  payloadIndicator = Field()
  userProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @responseTopic.GET
  def _getResponseTopic(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttPublishPropertiesData::responseTopic'.
    """
    #  reads the data member QString
    #      QMqttPublishPropertiesData::responseTopic
    return self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData13responseTopic',
    )

  @contentType.GET
  def _getContentType(self) -> str:
    """
    Reads Qt's data member 'QString QMqttPublishPropertiesData::contentType'.
    """
    #  reads the data member QString QMqttPublishPropertiesData::contentType
    return self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData11contentType',
    )

  @correlationData.GET
  def _getCorrelationData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QMqttPublishPropertiesData::correlationData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttPublishPropertiesData. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QMqttPublishPropertiesData::correlationData
    address = self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData15correlationData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @messageExpiry.GET
  def _getMessageExpiry(self) -> int:
    """
    Reads Qt's data member 'quint32
    QMqttPublishPropertiesData::messageExpiry'.
    """
    #  reads the data member quint32
    #      QMqttPublishPropertiesData::messageExpiry
    return self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData13messageExpiry',
    )

  @subscriptionIdentifier.GET
  def _getSubscriptionIdentifier(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32>
    QMqttPublishPropertiesData::subscriptionIdentifier' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QMqttPublishPropertiesData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<quint32>
    #      QMqttPublishPropertiesData::subscriptionIdentifier
    address = self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData22subscriptionIdentifier',
    )
    return QList['quint32']._cuteInside(address, self)

  @details.GET
  def _getDetails(self) -> QMqttPublishProperties.PublishPropertyDetails:
    """
    Reads Qt's data member 'QMqttPublishProperties::PublishPropertyDetails
    QMqttPublishPropertiesData::details'.
    """
    #  reads the data member QMqttPublishProperties::PublishPropertyDetails
    #      QMqttPublishPropertiesData::details
    return QMqttPublishProperties.PublishPropertyDetails(self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData7details',
    ))

  @topicAlias.GET
  def _getTopicAlias(self) -> int:
    """
    Reads Qt's data member 'quint16 QMqttPublishPropertiesData::topicAlias'.
    """
    #  reads the data member quint16 QMqttPublishPropertiesData::topicAlias
    return self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData10topicAlias',
    )

  @payloadIndicator.GET
  def _getPayloadIndicator(self) -> QMqtt.PayloadFormatIndicator:
    """
    Reads Qt's data member 'QMqtt::PayloadFormatIndicator
    QMqttPublishPropertiesData::payloadIndicator'.
    """
    #  reads the data member QMqtt::PayloadFormatIndicator
    #      QMqttPublishPropertiesData::payloadIndicator
    return QMqtt.PayloadFormatIndicator(self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData16payloadIndicator',
    ))

  @userProperties.GET
  def _getUserProperties(self) -> QMqttUserProperties:
    """
    Reads Qt's data member 'QMqttUserProperties
    QMqttPublishPropertiesData::userProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttPublishPropertiesData. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttUserProperties
    #      QMqttPublishPropertiesData::userProperties
    address = self.uglySide.call(
        'ritual_get_26QMqttPublishPropertiesData14userProperties',
    )
    from . import QMqttUserProperties
    return QMqttUserProperties._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @responseTopic.SET
  def _setResponseTopic(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttPublishPropertiesData::responseTopic'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('responseTopic', value, str)
    #  writes the data member QString
    #      QMqttPublishPropertiesData::responseTopic
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData13responseTopic', value,
    )

  @contentType.SET
  def _setContentType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttPublishPropertiesData::contentType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contentType', value, str)
    #  writes the data member QString QMqttPublishPropertiesData::contentType
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData11contentType', value,
    )

  @correlationData.SET
  def _setCorrelationData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QMqttPublishPropertiesData::correlationData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('correlationData', value, QByteArray)
    #  writes the data member QByteArray
    #      QMqttPublishPropertiesData::correlationData
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData15correlationData',
        self._valueOf(value),
    )

  @messageExpiry.SET
  def _setMessageExpiry(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QMqttPublishPropertiesData::messageExpiry'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageExpiry', value, int)
    #  writes the data member quint32
    #      QMqttPublishPropertiesData::messageExpiry
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData13messageExpiry', value,
    )

  @subscriptionIdentifier.SET
  def _setSubscriptionIdentifier(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32>
    QMqttPublishPropertiesData::subscriptionIdentifier'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('subscriptionIdentifier', value, QList['quint32'])
    #  writes the data member QList<quint32>
    #      QMqttPublishPropertiesData::subscriptionIdentifier
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData22subscriptionIdentifier',
        self._valueOf(value),
    )

  @details.SET
  def _setDetails(
      self,
      value: QMqttPublishProperties.PublishPropertyDetails,
  ) -> None:
    """
    Writes Qt's data member 'QMqttPublishProperties::PublishPropertyDetails
    QMqttPublishPropertiesData::details'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QMqttPublishProperties.PublishPropertyDetails):
      raise TypeException(
          'details', value, QMqttPublishProperties.PublishPropertyDetails)
    #  writes the data member QMqttPublishProperties::PublishPropertyDetails
    #      QMqttPublishPropertiesData::details
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData7details', value.value,
    )

  @topicAlias.SET
  def _setTopicAlias(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QMqttPublishPropertiesData::topicAlias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topicAlias', value, int)
    #  writes the data member quint16 QMqttPublishPropertiesData::topicAlias
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData10topicAlias', value,
    )

  @payloadIndicator.SET
  def _setPayloadIndicator(
      self,
      value: QMqtt.PayloadFormatIndicator,
  ) -> None:
    """
    Writes Qt's data member 'QMqtt::PayloadFormatIndicator
    QMqttPublishPropertiesData::payloadIndicator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqtt.PayloadFormatIndicator):
      raise TypeException(
          'payloadIndicator', value, QMqtt.PayloadFormatIndicator)
    #  writes the data member QMqtt::PayloadFormatIndicator
    #      QMqttPublishPropertiesData::payloadIndicator
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData16payloadIndicator',
        value.value,
    )

  @userProperties.SET
  def _setUserProperties(self, value: QMqttUserProperties) -> None:
    """
    Writes Qt's data member 'QMqttUserProperties
    QMqttPublishPropertiesData::userProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttUserProperties
    if not isinstance(value, QMqttUserProperties):
      raise TypeException('userProperties', value, QMqttUserProperties)
    #  writes the data member QMqttUserProperties
    #      QMqttPublishPropertiesData::userProperties
    self.uglySide.call(
        'ritual_set_26QMqttPublishPropertiesData14userProperties',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttPublishPropertiesData:
    """
    Gives a new QMqttPublishPropertiesData made by Qt's copy constructor: a
    C++ QMqttPublishPropertiesData of its own, which Python owns, holding
    what this one holds.
    """
    return QMqttPublishPropertiesData(self)

  def __deepcopy__(self, memo: dict) -> QMqttPublishPropertiesData:
    """As '__copy__': C++ copies a QMqttPublishPropertiesData whole."""
    return QMqttPublishPropertiesData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMqttPublishPropertiesData::QMqttPublishPropertiesData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttpublishpropertiesdata.html
    """
    #  QMqttPublishPropertiesData::QMqttPublishPropertiesData()
    self._noteCreation(QMqttPublishPropertiesData, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN26QMqttPublishPropertiesDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMqttPublishPropertiesData) -> None:
    """
    Notes what was given, for Qt's
    'QMqttPublishPropertiesData::QMqttPublishPropertiesData(const
    QMqttPublishPropertiesData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttpublishpropertiesdata.html

    Parameters
    ----------

    other : QMqttPublishPropertiesData
      Passed on as a value: Qt reads the C++ QMqttPublishPropertiesData,
      which stays Python's own.
    """
    #  QMqttPublishPropertiesData::QMqttPublishPropertiesData(const
    #      QMqttPublishPropertiesData &other)
    self._noteCreation(QMqttPublishPropertiesData, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN26QMqttPublishPropertiesDataC1ERKS_',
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
