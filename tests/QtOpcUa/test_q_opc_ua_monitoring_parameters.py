"""
TestQOpcUaMonitoringParameters asks each function of
QOpcUaMonitoringParameters what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QHash, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaEventFilterResult
from cutienator.QtOpcUa import QOpcUaMonitoringParameters

from tests.charon_test import CharonTest


class TestQOpcUaMonitoringParameters(CharonTest):
  """The functions of QOpcUaMonitoringParameters."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaMonitoringParameters(
        1.5, QOpcUaMonitoringParameters.SubscriptionType.Exclusive, 2)
    self.other = QOpcUaMonitoringParameters()

  def test_sampling_interval(self) -> None:
    """What 'samplingInterval' answers."""
    one, other = self.one, self.other
    #  double QOpcUaMonitoringParameters::samplingInterval() const
    self.assertAnswer(one.samplingInterval(), 0.0)
    self.assertAnswer(other.samplingInterval(), 0.0)

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaMonitoringParameters::filter() const
    self.assertAnswer(one.filter(), QVariant())
    self.assertAnswer(other.filter(), QVariant())

  def test_filter_result(self) -> None:
    """What 'filterResult' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaMonitoringParameters::filterResult() const
    self.assertAnswer(one.filterResult(), QVariant())
    self.assertAnswer(other.filterResult(), QVariant())

  def test_queue_size(self) -> None:
    """What 'queueSize' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaMonitoringParameters::queueSize() const
    self.assertAnswer(one.queueSize(), 0)
    self.assertAnswer(other.queueSize(), 0)

  def test_discard_oldest(self) -> None:
    """What 'discardOldest' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaMonitoringParameters::discardOldest() const
    self.assertAnswer(one.discardOldest(), True)
    self.assertAnswer(other.discardOldest(), True)

  def test_monitoring_mode(self) -> None:
    """What 'monitoringMode' answers."""
    one, other = self.one, self.other
    #  QOpcUaMonitoringParameters::MonitoringMode
    #      QOpcUaMonitoringParameters::monitoringMode() const
    self.assertAnswer(
        one.monitoringMode(),
        QOpcUaMonitoringParameters.MonitoringMode.Reporting)
    self.assertAnswer(
        other.monitoringMode(),
        QOpcUaMonitoringParameters.MonitoringMode.Reporting)

  def test_subscription_id(self) -> None:
    """What 'subscriptionId' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaMonitoringParameters::subscriptionId() const
    self.assertAnswer(one.subscriptionId(), 2)
    self.assertAnswer(other.subscriptionId(), 0)

  def test_monitored_item_id(self) -> None:
    """What 'monitoredItemId' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaMonitoringParameters::monitoredItemId() const
    self.assertAnswer(one.monitoredItemId(), 0)
    self.assertAnswer(other.monitoredItemId(), 0)

  def test_publishing_interval(self) -> None:
    """What 'publishingInterval' answers."""
    one, other = self.one, self.other
    #  double QOpcUaMonitoringParameters::publishingInterval() const
    self.assertAnswer(one.publishingInterval(), 1.5)
    self.assertAnswer(other.publishingInterval(), 0.0)

  def test_lifetime_count(self) -> None:
    """What 'lifetimeCount' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaMonitoringParameters::lifetimeCount() const
    self.assertAnswer(one.lifetimeCount(), 150)
    self.assertAnswer(other.lifetimeCount(), 150)

  def test_max_keep_alive_count(self) -> None:
    """What 'maxKeepAliveCount' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaMonitoringParameters::maxKeepAliveCount() const
    self.assertAnswer(one.maxKeepAliveCount(), 50)
    self.assertAnswer(other.maxKeepAliveCount(), 50)

  def test_max_notifications_per_publish(self) -> None:
    """What 'maxNotificationsPerPublish' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaMonitoringParameters::maxNotificationsPerPublish() const
    self.assertAnswer(one.maxNotificationsPerPublish(), 0)
    self.assertAnswer(other.maxNotificationsPerPublish(), 0)

  def test_priority(self) -> None:
    """What 'priority' answers."""
    one, other = self.one, self.other
    #  quint8 QOpcUaMonitoringParameters::priority() const
    self.assertAnswer(one.priority(), 0)
    self.assertAnswer(other.priority(), 0)

  def test_is_publishing_enabled(self) -> None:
    """What 'isPublishingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaMonitoringParameters::isPublishingEnabled() const
    self.assertAnswer(one.isPublishingEnabled(), True)
    self.assertAnswer(other.isPublishingEnabled(), True)

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaMonitoringParameters::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.BadNoEntryExists)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadNoEntryExists)

  def test_subscription_type(self) -> None:
    """What 'subscriptionType' answers."""
    one, other = self.one, self.other
    #  QOpcUaMonitoringParameters::SubscriptionType
    #      QOpcUaMonitoringParameters::subscriptionType() const
    self.assertAnswer(
        one.subscriptionType(),
        QOpcUaMonitoringParameters.SubscriptionType.Exclusive)
    self.assertAnswer(
        other.subscriptionType(),
        QOpcUaMonitoringParameters.SubscriptionType.Shared)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaMonitoringParameters::indexRange() const
    self.assertAnswer(one.indexRange(), '')
    self.assertAnswer(other.indexRange(), '')

  def test_set_sampling_interval(self) -> None:
    """What 'setSamplingInterval' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setSamplingInterval(double
    #      samplingInterval)
    one.setSamplingInterval(1.5)
    self.assertAnswer(one.samplingInterval(), 1.5)
    other.setSamplingInterval(0.25)
    self.assertAnswer(other.samplingInterval(), 0.25)

  def test_set_filter_result(self) -> None:
    """What 'setFilterResult' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setFilterResult(const
    #      QOpcUaEventFilterResult &eventFilterResult)
    one.setFilterResult(QOpcUaEventFilterResult())
    other.setFilterResult(QOpcUaEventFilterResult())

  def test_set_queue_size(self) -> None:
    """What 'setQueueSize' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setQueueSize(quint32 queueSize)
    one.setQueueSize(2)
    self.assertAnswer(one.queueSize(), 2)
    other.setQueueSize(3)
    self.assertAnswer(other.queueSize(), 3)

  def test_set_discard_oldest(self) -> None:
    """What 'setDiscardOldest' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setDiscardOldest(bool discardOldest)
    one.setDiscardOldest(True)
    other.setDiscardOldest(False)
    self.assertAnswer(other.discardOldest(), False)

  def test_set_monitoring_mode(self) -> None:
    """What 'setMonitoringMode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setMonitoringMode(MonitoringMode
    #      monitoringMode)
    one.setMonitoringMode(QOpcUaMonitoringParameters.MonitoringMode.Sampling)
    self.assertAnswer(
        one.monitoringMode(),
        QOpcUaMonitoringParameters.MonitoringMode.Sampling)
    other.setMonitoringMode(
        QOpcUaMonitoringParameters.MonitoringMode.Reporting)

  def test_set_subscription_id(self) -> None:
    """What 'setSubscriptionId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setSubscriptionId(quint32
    #      subscriptionId)
    one.setSubscriptionId(2)
    other.setSubscriptionId(3)
    self.assertAnswer(other.subscriptionId(), 3)

  def test_set_monitored_item_id(self) -> None:
    """What 'setMonitoredItemId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setMonitoredItemId(quint32
    #      monitoredItemId)
    one.setMonitoredItemId(2)
    self.assertAnswer(one.monitoredItemId(), 2)
    other.setMonitoredItemId(3)
    self.assertAnswer(other.monitoredItemId(), 3)

  def test_set_publishing_interval(self) -> None:
    """What 'setPublishingInterval' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setPublishingInterval(double
    #      publishingInterval)
    one.setPublishingInterval(1.5)
    other.setPublishingInterval(0.25)
    self.assertAnswer(other.publishingInterval(), 0.25)

  def test_set_lifetime_count(self) -> None:
    """What 'setLifetimeCount' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setLifetimeCount(quint32
    #      lifetimeCount)
    one.setLifetimeCount(2)
    self.assertAnswer(one.lifetimeCount(), 2)
    other.setLifetimeCount(3)
    self.assertAnswer(other.lifetimeCount(), 3)

  def test_set_max_keep_alive_count(self) -> None:
    """What 'setMaxKeepAliveCount' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setMaxKeepAliveCount(quint32
    #      maxKeepAliveCount)
    one.setMaxKeepAliveCount(2)
    self.assertAnswer(one.maxKeepAliveCount(), 2)
    other.setMaxKeepAliveCount(3)
    self.assertAnswer(other.maxKeepAliveCount(), 3)

  def test_set_max_notifications_per_publish(self) -> None:
    """What 'setMaxNotificationsPerPublish' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setMaxNotificationsPerPublish(quint32
    #      maxNotificationsPerPublish)
    one.setMaxNotificationsPerPublish(2)
    self.assertAnswer(one.maxNotificationsPerPublish(), 2)
    other.setMaxNotificationsPerPublish(3)
    self.assertAnswer(other.maxNotificationsPerPublish(), 3)

  def test_set_priority(self) -> None:
    """What 'setPriority' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setPriority(quint8 priority)
    one.setPriority(2)
    self.assertAnswer(one.priority(), 2)
    other.setPriority(3)
    self.assertAnswer(other.priority(), 3)

  def test_set_publishing_enabled(self) -> None:
    """What 'setPublishingEnabled' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setPublishingEnabled(bool
    #      publishingEnabled)
    one.setPublishingEnabled(True)
    other.setPublishingEnabled(False)
    self.assertAnswer(other.isPublishingEnabled(), False)

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setStatusCode(QOpcUa::UaStatusCode
    #      statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_subscription_type(self) -> None:
    """What 'setSubscriptionType' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setSubscriptionType(SubscriptionType
    #      subscriptionType)
    one.setSubscriptionType(
        QOpcUaMonitoringParameters.SubscriptionType.Exclusive)
    other.setSubscriptionType(
        QOpcUaMonitoringParameters.SubscriptionType.Exclusive)
    self.assertAnswer(
        other.subscriptionType(),
        QOpcUaMonitoringParameters.SubscriptionType.Exclusive)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::setIndexRange(const QString
    #      &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QOpcUaMonitoringParameters answers."""
    one, other = self.one, self.other
    #  QOpcUaMonitoringParameters::QOpcUaMonitoringParameters()
    made = QOpcUaMonitoringParameters()
    self.assertAnswer(made.subscriptionId(), 0)
    self.assertAnswer(made.publishingInterval(), 0.0)
    self.assertAnswer(
        made.subscriptionType(),
        QOpcUaMonitoringParameters.SubscriptionType.Shared)
    #  QOpcUaMonitoringParameters::QOpcUaMonitoringParameters(double
    #      publishingInterval, SubscriptionType subscriptionType, quint32
    #      subscriptionId)
    made = QOpcUaMonitoringParameters(
        1.5, QOpcUaMonitoringParameters.SubscriptionType.Exclusive, 2)
    made = QOpcUaMonitoringParameters(
        0.25, QOpcUaMonitoringParameters.SubscriptionType.Exclusive, 3)
    self.assertAnswer(made.subscriptionId(), 3)
    self.assertAnswer(made.publishingInterval(), 0.25)
    made = QOpcUaMonitoringParameters(1.5)
    self.assertAnswer(made.subscriptionId(), 0)
    self.assertAnswer(
        made.subscriptionType(),
        QOpcUaMonitoringParameters.SubscriptionType.Shared)
    made = QOpcUaMonitoringParameters(
        1.5, QOpcUaMonitoringParameters.SubscriptionType.Exclusive)
    self.assertAnswer(made.subscriptionId(), 0)
    #  QOpcUaMonitoringParameters::QOpcUaMonitoringParameters(const
    #      QOpcUaMonitoringParameters &other)
    made = QOpcUaMonitoringParameters(other)
    self.assertAnswer(made.subscriptionId(), 0)
    self.assertAnswer(made.publishingInterval(), 0.0)
    self.assertAnswer(
        made.subscriptionType(),
        QOpcUaMonitoringParameters.SubscriptionType.Shared)
    made = QOpcUaMonitoringParameters(one)

  def test_clear_filter(self) -> None:
    """What 'clearFilter' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::clearFilter()
    one.clearFilter()
    other.clearFilter()

  def test_clear_filter_result(self) -> None:
    """What 'clearFilterResult' answers."""
    one, other = self.one, self.other
    #  void QOpcUaMonitoringParameters::clearFilterResult()
    one.clearFilterResult()
    other.clearFilterResult()

  def test_failed_triggered_items_status(self) -> None:
    """What 'failedTriggeredItemsStatus' answers."""
    one, other = self.one, self.other
    #  QHash<quint32, QOpcUa::UaStatusCode>
    #      QOpcUaMonitoringParameters::failedTriggeredItemsStatus() const
    self.assertAnswer(
        one.failedTriggeredItemsStatus(),
        QHash['quint32', QOpcUa.UaStatusCode]({}))
    self.assertAnswer(
        other.failedTriggeredItemsStatus(),
        QHash['quint32', QOpcUa.UaStatusCode]({}))
