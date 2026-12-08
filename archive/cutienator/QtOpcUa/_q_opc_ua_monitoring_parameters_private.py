"""
QOpcUaMonitoringParametersPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/6.12.0/QtOpcUa/private/qopcuamonitoringparameters_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpcUaMonitoringParametersPrivate to be private: it declares the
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
from ..QtCore import QSet, QSharedData
from . import QOpcUa, QOpcUaMonitoringParameters


class QOpcUaMonitoringParametersPrivate(QSharedData):
  """
  The cute side of Qt's QOpcUaMonitoringParametersPrivate: a plain Python
  object standing in front of one C++ QOpcUaMonitoringParametersPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QOpcUaMonitoringParametersPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QOpcUaMonitoringParametersPrivate around as a copy, so every
  C++ QOpcUaMonitoringParametersPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QOpcUaMonitoringParametersPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpcUaMonitoringParametersPrivate that Python can read are attributes, 18
  in all: 'samplingInterval', 'filter', 'filterResult', 'queueSize',
  'discardOldest', 'monitoringMode', 'indexRange', 'triggeredItemIds',
  'subscriptionId', 'monitoredItemId', 'publishingInterval', 'lifetimeCount',
  'maxKeepAliveCount', 'maxNotificationsPerPublish', 'priority',
  'publishingEnabled', 'statusCode', 'shared'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpcUaMonitoringParametersPrivate::~QOpcUaMonitoringParametersPrivate(
    )': the destructor: Python removes its C++
    QOpcUaMonitoringParametersPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpcUaMonitoringParametersPrivate is created at the first use,
    not by 'QOpcUaMonitoringParametersPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaMonitoringParametersPrivate back gives a copy
    the ritual made for Python, in a new cute
    QOpcUaMonitoringParametersPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaMonitoringParametersPrivate'

  #  Qt's '~QOpcUaMonitoringParametersPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QOpcUaMonitoringParametersPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QOpcUaMonitoringParametersPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaMonitoringParametersPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  samplingInterval = Field()
  filter = Field()
  filterResult = Field()
  queueSize = Field()
  discardOldest = Field()
  monitoringMode = Field()
  indexRange = Field()
  triggeredItemIds = Field()
  subscriptionId = Field()
  monitoredItemId = Field()
  publishingInterval = Field()
  lifetimeCount = Field()
  maxKeepAliveCount = Field()
  maxNotificationsPerPublish = Field()
  priority = Field()
  publishingEnabled = Field()
  statusCode = Field()
  shared = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @samplingInterval.GET
  def _getSamplingInterval(self) -> float:
    """
    Reads Qt's data member 'double
    QOpcUaMonitoringParametersPrivate::samplingInterval'.
    """
    #  reads the data member double
    #      QOpcUaMonitoringParametersPrivate::samplingInterval
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate16samplingInterval',
    )

  @filter.GET
  def _getFilter(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QOpcUaMonitoringParametersPrivate::filter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpcUaMonitoringParametersPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant
    #      QOpcUaMonitoringParametersPrivate::filter
    address = self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate6filter',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @filterResult.GET
  def _getFilterResult(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QOpcUaMonitoringParametersPrivate::filterResult' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaMonitoringParametersPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant
    #      QOpcUaMonitoringParametersPrivate::filterResult
    address = self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate12filterResult',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @queueSize.GET
  def _getQueueSize(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::queueSize'.
    """
    #  reads the data member quint32
    #      QOpcUaMonitoringParametersPrivate::queueSize
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate9queueSize',
    )

  @discardOldest.GET
  def _getDiscardOldest(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaMonitoringParametersPrivate::discardOldest'.
    """
    #  reads the data member bool
    #      QOpcUaMonitoringParametersPrivate::discardOldest
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate13discardOldest',
    )

  @monitoringMode.GET
  def _getMonitoringMode(self) -> QOpcUaMonitoringParameters.MonitoringMode:
    """
    Reads Qt's data member 'QOpcUaMonitoringParameters::MonitoringMode
    QOpcUaMonitoringParametersPrivate::monitoringMode'.
    """
    #  reads the data member QOpcUaMonitoringParameters::MonitoringMode
    #      QOpcUaMonitoringParametersPrivate::monitoringMode
    return QOpcUaMonitoringParameters.MonitoringMode(self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate14monitoringMode',
    ))

  @indexRange.GET
  def _getIndexRange(self) -> str:
    """
    Reads Qt's data member 'QString
    QOpcUaMonitoringParametersPrivate::indexRange'.
    """
    #  reads the data member QString
    #      QOpcUaMonitoringParametersPrivate::indexRange
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate10indexRange',
    )

  @triggeredItemIds.GET
  def _getTriggeredItemIds(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<quint32>
    QOpcUaMonitoringParametersPrivate::triggeredItemIds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QOpcUaMonitoringParametersPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSet<quint32>
    #      QOpcUaMonitoringParametersPrivate::triggeredItemIds
    address = self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate16triggeredItemIds',
    )
    return QSet['quint32']._cuteInside(address, self)

  @subscriptionId.GET
  def _getSubscriptionId(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::subscriptionId'.
    """
    #  reads the data member quint32
    #      QOpcUaMonitoringParametersPrivate::subscriptionId
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate14subscriptionId',
    )

  @monitoredItemId.GET
  def _getMonitoredItemId(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::monitoredItemId'.
    """
    #  reads the data member quint32
    #      QOpcUaMonitoringParametersPrivate::monitoredItemId
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate15monitoredItemId',
    )

  @publishingInterval.GET
  def _getPublishingInterval(self) -> float:
    """
    Reads Qt's data member 'double
    QOpcUaMonitoringParametersPrivate::publishingInterval'.
    """
    #  reads the data member double
    #      QOpcUaMonitoringParametersPrivate::publishingInterval
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate18publishingInterval',
    )

  @lifetimeCount.GET
  def _getLifetimeCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::lifetimeCount'.
    """
    #  reads the data member quint32
    #      QOpcUaMonitoringParametersPrivate::lifetimeCount
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate13lifetimeCount',
    )

  @maxKeepAliveCount.GET
  def _getMaxKeepAliveCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::maxKeepAliveCount'.
    """
    #  reads the data member quint32
    #      QOpcUaMonitoringParametersPrivate::maxKeepAliveCount
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate17maxKeepAliveCount',
    )

  @maxNotificationsPerPublish.GET
  def _getMaxNotificationsPerPublish(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::maxNotificationsPerPublish'.
    """
    #  reads the data member quint32
    #      QOpcUaMonitoringParametersPrivate::maxNotificationsPerPublish
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate26maxNotificationsPe'
        'rPublish',
    )

  @priority.GET
  def _getPriority(self) -> int:
    """
    Reads Qt's data member 'quint8
    QOpcUaMonitoringParametersPrivate::priority'.
    """
    #  reads the data member quint8
    #      QOpcUaMonitoringParametersPrivate::priority
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate8priority',
    )

  @publishingEnabled.GET
  def _getPublishingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaMonitoringParametersPrivate::publishingEnabled'.
    """
    #  reads the data member bool
    #      QOpcUaMonitoringParametersPrivate::publishingEnabled
    return self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate17publishingEnabled',
    )

  @statusCode.GET
  def _getStatusCode(self) -> QOpcUa.UaStatusCode:
    """
    Reads Qt's data member 'QOpcUa::UaStatusCode
    QOpcUaMonitoringParametersPrivate::statusCode'.
    """
    #  reads the data member QOpcUa::UaStatusCode
    #      QOpcUaMonitoringParametersPrivate::statusCode
    return QOpcUa.UaStatusCode(self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate10statusCode',
    ))

  @shared.GET
  def _getShared(self) -> QOpcUaMonitoringParameters.SubscriptionType:
    """
    Reads Qt's data member 'QOpcUaMonitoringParameters::SubscriptionType
    QOpcUaMonitoringParametersPrivate::shared'.
    """
    #  reads the data member QOpcUaMonitoringParameters::SubscriptionType
    #      QOpcUaMonitoringParametersPrivate::shared
    return QOpcUaMonitoringParameters.SubscriptionType(self.uglySide.call(
        'ritual_get_33QOpcUaMonitoringParametersPrivate6shared',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @samplingInterval.SET
  def _setSamplingInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QOpcUaMonitoringParametersPrivate::samplingInterval'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('samplingInterval', value, int, float)
    #  writes the data member double
    #      QOpcUaMonitoringParametersPrivate::samplingInterval
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate16samplingInterval',
        value,
    )

  @filter.SET
  def _setFilter(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QOpcUaMonitoringParametersPrivate::filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('filter', value, QVariant)
    #  writes the data member QVariant
    #      QOpcUaMonitoringParametersPrivate::filter
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate6filter',
        self._valueOf(value),
    )

  @filterResult.SET
  def _setFilterResult(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QOpcUaMonitoringParametersPrivate::filterResult'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('filterResult', value, QVariant)
    #  writes the data member QVariant
    #      QOpcUaMonitoringParametersPrivate::filterResult
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate12filterResult',
        self._valueOf(value),
    )

  @queueSize.SET
  def _setQueueSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::queueSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('queueSize', value, int)
    #  writes the data member quint32
    #      QOpcUaMonitoringParametersPrivate::queueSize
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate9queueSize', value,
    )

  @discardOldest.SET
  def _setDiscardOldest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaMonitoringParametersPrivate::discardOldest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('discardOldest', value, bool)
    #  writes the data member bool
    #      QOpcUaMonitoringParametersPrivate::discardOldest
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate13discardOldest',
        value,
    )

  @monitoringMode.SET
  def _setMonitoringMode(
      self,
      value: QOpcUaMonitoringParameters.MonitoringMode,
  ) -> None:
    """
    Writes Qt's data member 'QOpcUaMonitoringParameters::MonitoringMode
    QOpcUaMonitoringParametersPrivate::monitoringMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUaMonitoringParameters.MonitoringMode):
      raise TypeException(
          'monitoringMode', value, QOpcUaMonitoringParameters.MonitoringMode)
    #  writes the data member QOpcUaMonitoringParameters::MonitoringMode
    #      QOpcUaMonitoringParametersPrivate::monitoringMode
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate14monitoringMode',
        value.value,
    )

  @indexRange.SET
  def _setIndexRange(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOpcUaMonitoringParametersPrivate::indexRange'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('indexRange', value, str)
    #  writes the data member QString
    #      QOpcUaMonitoringParametersPrivate::indexRange
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate10indexRange', value,
    )

  @triggeredItemIds.SET
  def _setTriggeredItemIds(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<quint32>
    QOpcUaMonitoringParametersPrivate::triggeredItemIds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('triggeredItemIds', value, QSet['quint32'])
    #  writes the data member QSet<quint32>
    #      QOpcUaMonitoringParametersPrivate::triggeredItemIds
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate16triggeredItemIds',
        self._valueOf(value),
    )

  @subscriptionId.SET
  def _setSubscriptionId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::subscriptionId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subscriptionId', value, int)
    #  writes the data member quint32
    #      QOpcUaMonitoringParametersPrivate::subscriptionId
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate14subscriptionId',
        value,
    )

  @monitoredItemId.SET
  def _setMonitoredItemId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::monitoredItemId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('monitoredItemId', value, int)
    #  writes the data member quint32
    #      QOpcUaMonitoringParametersPrivate::monitoredItemId
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate15monitoredItemId',
        value,
    )

  @publishingInterval.SET
  def _setPublishingInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QOpcUaMonitoringParametersPrivate::publishingInterval'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('publishingInterval', value, int, float)
    #  writes the data member double
    #      QOpcUaMonitoringParametersPrivate::publishingInterval
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate18publishingInterval',
        value,
    )

  @lifetimeCount.SET
  def _setLifetimeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::lifetimeCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lifetimeCount', value, int)
    #  writes the data member quint32
    #      QOpcUaMonitoringParametersPrivate::lifetimeCount
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate13lifetimeCount',
        value,
    )

  @maxKeepAliveCount.SET
  def _setMaxKeepAliveCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::maxKeepAliveCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxKeepAliveCount', value, int)
    #  writes the data member quint32
    #      QOpcUaMonitoringParametersPrivate::maxKeepAliveCount
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate17maxKeepAliveCount',
        value,
    )

  @maxNotificationsPerPublish.SET
  def _setMaxNotificationsPerPublish(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaMonitoringParametersPrivate::maxNotificationsPerPublish'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxNotificationsPerPublish', value, int)
    #  writes the data member quint32
    #      QOpcUaMonitoringParametersPrivate::maxNotificationsPerPublish
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate26maxNotificationsPe'
        'rPublish',
        value,
    )

  @priority.SET
  def _setPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QOpcUaMonitoringParametersPrivate::priority'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('priority', value, int)
    #  writes the data member quint8
    #      QOpcUaMonitoringParametersPrivate::priority
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate8priority', value,
    )

  @publishingEnabled.SET
  def _setPublishingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaMonitoringParametersPrivate::publishingEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('publishingEnabled', value, bool)
    #  writes the data member bool
    #      QOpcUaMonitoringParametersPrivate::publishingEnabled
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate17publishingEnabled',
        value,
    )

  @statusCode.SET
  def _setStatusCode(self, value: QOpcUa.UaStatusCode) -> None:
    """
    Writes Qt's data member 'QOpcUa::UaStatusCode
    QOpcUaMonitoringParametersPrivate::statusCode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.UaStatusCode):
      raise TypeException('statusCode', value, QOpcUa.UaStatusCode)
    #  writes the data member QOpcUa::UaStatusCode
    #      QOpcUaMonitoringParametersPrivate::statusCode
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate10statusCode',
        value.value,
    )

  @shared.SET
  def _setShared(
      self,
      value: QOpcUaMonitoringParameters.SubscriptionType,
  ) -> None:
    """
    Writes Qt's data member 'QOpcUaMonitoringParameters::SubscriptionType
    QOpcUaMonitoringParametersPrivate::shared'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUaMonitoringParameters.SubscriptionType):
      raise TypeException(
          'shared', value, QOpcUaMonitoringParameters.SubscriptionType)
    #  writes the data member QOpcUaMonitoringParameters::SubscriptionType
    #      QOpcUaMonitoringParametersPrivate::shared
    self.uglySide.call(
        'ritual_set_33QOpcUaMonitoringParametersPrivate6shared', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaMonitoringParametersPrivate:
    """
    Gives a new QOpcUaMonitoringParametersPrivate made by Qt's copy
    constructor: a C++ QOpcUaMonitoringParametersPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QOpcUaMonitoringParametersPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaMonitoringParametersPrivate:
    """As '__copy__': C++ copies a QOpcUaMonitoringParametersPrivate whole."""
    return QOpcUaMonitoringParametersPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaMonitoringParametersPrivate::QOpcUaMonitoringParametersPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamonitoringparametersprivate.html
    """
    #  QOpcUaMonitoringParametersPrivate::QOpcUaMonitoringParametersPrivate()
    self._noteCreation(
        QOpcUaMonitoringParametersPrivate, lambda: Rituals.callFrom(
            'QtOpcUa', 'ritual_ZN33QOpcUaMonitoringParametersPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpcUaMonitoringParametersPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaMonitoringParametersPrivate::QOpcUaMonitoringParametersPrivate(
    const QOpcUaMonitoringParametersPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuamonitoringparametersprivate.html

    Parameters
    ----------

    other : QOpcUaMonitoringParametersPrivate
      Passed on as a value: Qt reads the C++
      QOpcUaMonitoringParametersPrivate, which stays Python's own.
    """
    #  QOpcUaMonitoringParametersPrivate::
    #      QOpcUaMonitoringParametersPrivate(const
    #      QOpcUaMonitoringParametersPrivate &other)
    self._noteCreation(
        QOpcUaMonitoringParametersPrivate, lambda: Rituals.callFrom(
            'QtOpcUa', 'ritual_ZN33QOpcUaMonitoringParametersPrivateC1ERKS_',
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
