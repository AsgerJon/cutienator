"""
TestQOpcUaNodeCreationAttributes asks each function of
QOpcUaNodeCreationAttributes what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaLocalizedText
from cutienator.QtOpcUa import QOpcUaNodeCreationAttributes

from tests.charon_test import CharonTest


class TestQOpcUaNodeCreationAttributes(CharonTest):
  """The functions of QOpcUaNodeCreationAttributes."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaNodeCreationAttributes()
    self.other = QOpcUaNodeCreationAttributes()

  def test_access_level(self) -> None:
    """What 'accessLevel' answers."""
    one, other = self.one, self.other
    #  QOpcUa::AccessLevel QOpcUaNodeCreationAttributes::accessLevel() const
    self.assertAnswer(one.accessLevel(), QOpcUa.AccessLevel.NULL)
    self.assertAnswer(other.accessLevel(), QOpcUa.AccessLevel.NULL)

  def test_has_access_level(self) -> None:
    """What 'hasAccessLevel' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasAccessLevel() const
    self.assertAnswer(one.hasAccessLevel(), False)
    self.assertAnswer(other.hasAccessLevel(), False)

  def test_array_dimensions(self) -> None:
    """What 'arrayDimensions' answers."""
    one, other = self.one, self.other
    #  QList<quint32> QOpcUaNodeCreationAttributes::arrayDimensions() const
    self.assertAnswer(one.arrayDimensions(), QList['quint32']([]))
    self.assertAnswer(other.arrayDimensions(), QList['quint32']([]))

  def test_has_array_dimensions(self) -> None:
    """What 'hasArrayDimensions' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasArrayDimensions() const
    self.assertAnswer(one.hasArrayDimensions(), False)
    self.assertAnswer(other.hasArrayDimensions(), False)

  def test_contains_no_loops(self) -> None:
    """What 'containsNoLoops' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::containsNoLoops() const
    self.assertAnswer(one.containsNoLoops(), False)
    self.assertAnswer(other.containsNoLoops(), False)

  def test_has_contains_no_loops(self) -> None:
    """What 'hasContainsNoLoops' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasContainsNoLoops() const
    self.assertAnswer(one.hasContainsNoLoops(), False)
    self.assertAnswer(other.hasContainsNoLoops(), False)

  def test_data_type_id(self) -> None:
    """What 'dataTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaNodeCreationAttributes::dataTypeId() const
    self.assertAnswer(one.dataTypeId(), '')
    self.assertAnswer(other.dataTypeId(), '')

  def test_has_data_type_id(self) -> None:
    """What 'hasDataTypeId' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasDataTypeId() const
    self.assertAnswer(one.hasDataTypeId(), False)
    self.assertAnswer(other.hasDataTypeId(), False)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaNodeCreationAttributes::description() const
    given = one.description()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.description()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_has_description(self) -> None:
    """What 'hasDescription' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasDescription() const
    self.assertAnswer(one.hasDescription(), False)
    self.assertAnswer(other.hasDescription(), False)

  def test_display_name(self) -> None:
    """What 'displayName' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaNodeCreationAttributes::displayName() const
    given = one.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_has_display_name(self) -> None:
    """What 'hasDisplayName' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasDisplayName() const
    self.assertAnswer(one.hasDisplayName(), False)
    self.assertAnswer(other.hasDisplayName(), False)

  def test_event_notifier(self) -> None:
    """What 'eventNotifier' answers."""
    one, other = self.one, self.other
    #  QOpcUa::EventNotifier QOpcUaNodeCreationAttributes::eventNotifier()
    #      const
    self.assertAnswer(one.eventNotifier(), QOpcUa.EventNotifier.NULL)
    self.assertAnswer(other.eventNotifier(), QOpcUa.EventNotifier.NULL)

  def test_has_event_notifier(self) -> None:
    """What 'hasEventNotifier' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasEventNotifier() const
    self.assertAnswer(one.hasEventNotifier(), False)
    self.assertAnswer(other.hasEventNotifier(), False)

  def test_executable(self) -> None:
    """What 'executable' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::executable() const
    self.assertAnswer(one.executable(), False)
    self.assertAnswer(other.executable(), False)

  def test_has_executable(self) -> None:
    """What 'hasExecutable' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasExecutable() const
    self.assertAnswer(one.hasExecutable(), False)
    self.assertAnswer(other.hasExecutable(), False)

  def test_historizing(self) -> None:
    """What 'historizing' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::historizing() const
    self.assertAnswer(one.historizing(), False)
    self.assertAnswer(other.historizing(), False)

  def test_has_historizing(self) -> None:
    """What 'hasHistorizing' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasHistorizing() const
    self.assertAnswer(one.hasHistorizing(), False)
    self.assertAnswer(other.hasHistorizing(), False)

  def test_inverse_name(self) -> None:
    """What 'inverseName' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaNodeCreationAttributes::inverseName() const
    given = one.inverseName()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.inverseName()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_has_inverse_name(self) -> None:
    """What 'hasInverseName' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasInverseName() const
    self.assertAnswer(one.hasInverseName(), False)
    self.assertAnswer(other.hasInverseName(), False)

  def test_is_abstract(self) -> None:
    """What 'isAbstract' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::isAbstract() const
    self.assertAnswer(one.isAbstract(), False)
    self.assertAnswer(other.isAbstract(), False)

  def test_has_is_abstract(self) -> None:
    """What 'hasIsAbstract' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasIsAbstract() const
    self.assertAnswer(one.hasIsAbstract(), False)
    self.assertAnswer(other.hasIsAbstract(), False)

  def test_minimum_sampling_interval(self) -> None:
    """What 'minimumSamplingInterval' answers."""
    one, other = self.one, self.other
    #  double QOpcUaNodeCreationAttributes::minimumSamplingInterval() const
    self.assertAnswer(one.minimumSamplingInterval(), 0.0)
    self.assertAnswer(other.minimumSamplingInterval(), 0.0)

  def test_has_minimum_sampling_interval(self) -> None:
    """What 'hasMinimumSamplingInterval' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasMinimumSamplingInterval() const
    self.assertAnswer(one.hasMinimumSamplingInterval(), False)
    self.assertAnswer(other.hasMinimumSamplingInterval(), False)

  def test_symmetric(self) -> None:
    """What 'symmetric' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::symmetric() const
    self.assertAnswer(one.symmetric(), False)
    self.assertAnswer(other.symmetric(), False)

  def test_has_symmetric(self) -> None:
    """What 'hasSymmetric' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasSymmetric() const
    self.assertAnswer(one.hasSymmetric(), False)
    self.assertAnswer(other.hasSymmetric(), False)

  def test_user_access_level(self) -> None:
    """What 'userAccessLevel' answers."""
    one, other = self.one, self.other
    #  QOpcUa::AccessLevel QOpcUaNodeCreationAttributes::userAccessLevel()
    #      const
    self.assertAnswer(one.userAccessLevel(), QOpcUa.AccessLevel.NULL)
    self.assertAnswer(other.userAccessLevel(), QOpcUa.AccessLevel.NULL)

  def test_has_user_access_level(self) -> None:
    """What 'hasUserAccessLevel' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasUserAccessLevel() const
    self.assertAnswer(one.hasUserAccessLevel(), False)
    self.assertAnswer(other.hasUserAccessLevel(), False)

  def test_user_executable(self) -> None:
    """What 'userExecutable' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::userExecutable() const
    self.assertAnswer(one.userExecutable(), False)
    self.assertAnswer(other.userExecutable(), False)

  def test_has_user_executable(self) -> None:
    """What 'hasUserExecutable' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasUserExecutable() const
    self.assertAnswer(one.hasUserExecutable(), False)
    self.assertAnswer(other.hasUserExecutable(), False)

  def test_user_write_mask(self) -> None:
    """What 'userWriteMask' answers."""
    one, other = self.one, self.other
    #  QOpcUa::WriteMask QOpcUaNodeCreationAttributes::userWriteMask() const
    self.assertAnswer(one.userWriteMask(), QOpcUa.WriteMask.NULL)
    self.assertAnswer(other.userWriteMask(), QOpcUa.WriteMask.NULL)

  def test_has_user_write_mask(self) -> None:
    """What 'hasUserWriteMask' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasUserWriteMask() const
    self.assertAnswer(one.hasUserWriteMask(), False)
    self.assertAnswer(other.hasUserWriteMask(), False)

  def test_value_rank(self) -> None:
    """What 'valueRank' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaNodeCreationAttributes::valueRank() const
    self.assertAnswer(one.valueRank(), 0)
    self.assertAnswer(other.valueRank(), 0)

  def test_has_value_rank(self) -> None:
    """What 'hasValueRank' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasValueRank() const
    self.assertAnswer(one.hasValueRank(), False)
    self.assertAnswer(other.hasValueRank(), False)

  def test_write_mask(self) -> None:
    """What 'writeMask' answers."""
    one, other = self.one, self.other
    #  QOpcUa::WriteMask QOpcUaNodeCreationAttributes::writeMask() const
    self.assertAnswer(one.writeMask(), QOpcUa.WriteMask.NULL)
    self.assertAnswer(other.writeMask(), QOpcUa.WriteMask.NULL)

  def test_has_write_mask(self) -> None:
    """What 'hasWriteMask' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasWriteMask() const
    self.assertAnswer(one.hasWriteMask(), False)
    self.assertAnswer(other.hasWriteMask(), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QOpcUaNodeCreationAttributes::value() const
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(other.value(), QVariant())

  def test_has_value(self) -> None:
    """What 'hasValue' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaNodeCreationAttributes::hasValue() const
    self.assertAnswer(one.hasValue(), False)
    self.assertAnswer(other.hasValue(), False)

  def test_value_type(self) -> None:
    """What 'valueType' answers."""
    one, other = self.one, self.other
    #  QOpcUa::Types QOpcUaNodeCreationAttributes::valueType() const
    self.assertAnswer(one.valueType(), QOpcUa.Types.Undefined)
    self.assertAnswer(other.valueType(), QOpcUa.Types.Undefined)

  def test_set_access_level(self) -> None:
    """What 'setAccessLevel' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setAccessLevel(QOpcUa::AccessLevel
    #      accessLevel)
    one.setAccessLevel(QOpcUa.AccessLevel.CurrentRead)
    self.assertAnswer(one.accessLevel(), QOpcUa.AccessLevel.CurrentRead)
    self.assertAnswer(one.hasAccessLevel(), True)
    other.setAccessLevel(QOpcUa.AccessLevel.TimestampWrite)
    self.assertAnswer(other.accessLevel(), QOpcUa.AccessLevel.TimestampWrite)
    self.assertAnswer(other.hasAccessLevel(), True)

  def test_set_array_dimensions(self) -> None:
    """What 'setArrayDimensions' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setArrayDimensions(const
    #      QList<quint32> &arrayDimensions)
    one.setArrayDimensions(QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(
        one.arrayDimensions(), QList['quint32']([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.hasArrayDimensions(), True)
    other.setArrayDimensions(QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(
        other.arrayDimensions(), QList['quint32']([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.hasArrayDimensions(), True)

  def test_set_contains_no_loops(self) -> None:
    """What 'setContainsNoLoops' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setContainsNoLoops(bool
    #      containsNoLoops)
    one.setContainsNoLoops(True)
    self.assertAnswer(one.containsNoLoops(), True)
    self.assertAnswer(one.hasContainsNoLoops(), True)
    other.setContainsNoLoops(False)
    self.assertAnswer(other.hasContainsNoLoops(), True)

  def test_set_data_type_id(self) -> None:
    """What 'setDataTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setDataTypeId(const QString
    #      &dataTypeId)
    one.setDataTypeId('Hello World')
    self.assertAnswer(one.dataTypeId(), 'Hello World')
    self.assertAnswer(one.hasDataTypeId(), True)
    other.setDataTypeId('abcdefgh')
    self.assertAnswer(other.dataTypeId(), 'abcdefgh')
    self.assertAnswer(other.hasDataTypeId(), True)

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setDescription(const
    #      QOpcUaLocalizedText &description)
    one.setDescription(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    self.assertAnswer(one.hasDescription(), True)
    other.setDescription(QOpcUaLocalizedText())
    self.assertAnswer(other.hasDescription(), True)

  def test_set_display_name(self) -> None:
    """What 'setDisplayName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setDisplayName(const
    #      QOpcUaLocalizedText &displayName)
    one.setDisplayName(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    self.assertAnswer(one.hasDisplayName(), True)
    other.setDisplayName(QOpcUaLocalizedText())
    self.assertAnswer(other.hasDisplayName(), True)

  def test_set_event_notifier(self) -> None:
    """What 'setEventNotifier' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaNodeCreationAttributes::setEventNotifier(QOpcUa::EventNotifi
    #      er eventNotifier)
    one.setEventNotifier(QOpcUa.EventNotifier.SubscribeToEvents)
    self.assertAnswer(
        one.eventNotifier(), QOpcUa.EventNotifier.SubscribeToEvents)
    self.assertAnswer(one.hasEventNotifier(), True)
    other.setEventNotifier(QOpcUa.EventNotifier.HistoryWrite)
    self.assertAnswer(
        other.eventNotifier(), QOpcUa.EventNotifier.HistoryWrite)
    self.assertAnswer(other.hasEventNotifier(), True)

  def test_set_executable(self) -> None:
    """What 'setExecutable' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setExecutable(bool executable)
    one.setExecutable(True)
    self.assertAnswer(one.executable(), True)
    self.assertAnswer(one.hasExecutable(), True)
    other.setExecutable(False)
    self.assertAnswer(other.hasExecutable(), True)

  def test_set_historizing(self) -> None:
    """What 'setHistorizing' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setHistorizing(bool historizing)
    one.setHistorizing(True)
    self.assertAnswer(one.historizing(), True)
    self.assertAnswer(one.hasHistorizing(), True)
    other.setHistorizing(False)
    self.assertAnswer(other.hasHistorizing(), True)

  def test_set_inverse_name(self) -> None:
    """What 'setInverseName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setInverseName(const
    #      QOpcUaLocalizedText &inverseName)
    one.setInverseName(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    self.assertAnswer(one.hasInverseName(), True)
    other.setInverseName(QOpcUaLocalizedText())
    self.assertAnswer(other.hasInverseName(), True)

  def test_set_is_abstract(self) -> None:
    """What 'setIsAbstract' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setIsAbstract(bool isAbstract)
    one.setIsAbstract(True)
    self.assertAnswer(one.isAbstract(), True)
    self.assertAnswer(one.hasIsAbstract(), True)
    other.setIsAbstract(False)
    self.assertAnswer(other.hasIsAbstract(), True)

  def test_set_minimum_sampling_interval(self) -> None:
    """What 'setMinimumSamplingInterval' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setMinimumSamplingInterval(double
    #      minimumSamplingInterval)
    one.setMinimumSamplingInterval(1.5)
    self.assertAnswer(one.minimumSamplingInterval(), 1.5)
    self.assertAnswer(one.hasMinimumSamplingInterval(), True)
    other.setMinimumSamplingInterval(0.25)
    self.assertAnswer(other.minimumSamplingInterval(), 0.25)
    self.assertAnswer(other.hasMinimumSamplingInterval(), True)

  def test_set_symmetric(self) -> None:
    """What 'setSymmetric' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setSymmetric(bool symmetric)
    one.setSymmetric(True)
    self.assertAnswer(one.symmetric(), True)
    self.assertAnswer(one.hasSymmetric(), True)
    other.setSymmetric(False)
    self.assertAnswer(other.hasSymmetric(), True)

  def test_set_user_access_level(self) -> None:
    """What 'setUserAccessLevel' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaNodeCreationAttributes::setUserAccessLevel(QOpcUa::AccessLev
    #      el userAccessLevel)
    one.setUserAccessLevel(QOpcUa.AccessLevel.CurrentRead)
    self.assertAnswer(one.userAccessLevel(), QOpcUa.AccessLevel.CurrentRead)
    self.assertAnswer(one.hasUserAccessLevel(), True)
    other.setUserAccessLevel(QOpcUa.AccessLevel.TimestampWrite)
    self.assertAnswer(
        other.userAccessLevel(), QOpcUa.AccessLevel.TimestampWrite)
    self.assertAnswer(other.hasUserAccessLevel(), True)

  def test_set_user_executable(self) -> None:
    """What 'setUserExecutable' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setUserExecutable(bool
    #      userExecutable)
    one.setUserExecutable(True)
    self.assertAnswer(one.userExecutable(), True)
    self.assertAnswer(one.hasUserExecutable(), True)
    other.setUserExecutable(False)
    self.assertAnswer(other.hasUserExecutable(), True)

  def test_set_user_write_mask(self) -> None:
    """What 'setUserWriteMask' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setUserWriteMask(QOpcUa::WriteMask
    #      userWriteMask)
    one.setUserWriteMask(QOpcUa.WriteMask.AccessLevel)
    self.assertAnswer(one.userWriteMask(), QOpcUa.WriteMask.AccessLevel)
    self.assertAnswer(one.hasUserWriteMask(), True)
    other.setUserWriteMask(QOpcUa.WriteMask.AccessLevelEx)
    self.assertAnswer(other.userWriteMask(), QOpcUa.WriteMask.AccessLevelEx)
    self.assertAnswer(other.hasUserWriteMask(), True)

  def test_set_value_rank(self) -> None:
    """What 'setValueRank' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setValueRank(qint32 valueRank)
    one.setValueRank(2)
    self.assertAnswer(one.valueRank(), 2)
    self.assertAnswer(one.hasValueRank(), True)
    other.setValueRank(3)
    self.assertAnswer(other.valueRank(), 3)
    self.assertAnswer(other.hasValueRank(), True)

  def test_set_write_mask(self) -> None:
    """What 'setWriteMask' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setWriteMask(QOpcUa::WriteMask
    #      writeMask)
    one.setWriteMask(QOpcUa.WriteMask.AccessLevel)
    self.assertAnswer(one.writeMask(), QOpcUa.WriteMask.AccessLevel)
    self.assertAnswer(one.hasWriteMask(), True)
    other.setWriteMask(QOpcUa.WriteMask.AccessLevelEx)
    self.assertAnswer(other.writeMask(), QOpcUa.WriteMask.AccessLevelEx)
    self.assertAnswer(other.hasWriteMask(), True)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QOpcUaNodeCreationAttributes::setValue(const QVariant &value,
    #      QOpcUa::Types type)
    one.setValue(QVariant(5), QOpcUa.Types.Int32)
    self.assertAnswer(one.value(), QVariant(5))
    self.assertAnswer(one.hasValue(), True)
    self.assertAnswer(one.valueType(), QOpcUa.Types.Int32)
    other.setValue(QVariant('12'), QOpcUa.Types.Undefined)
    self.assertAnswer(other.value(), QVariant('12'))
    self.assertAnswer(other.hasValue(), True)
    one.setValue(QVariant(5))
    self.assertAnswer(one.valueType(), QOpcUa.Types.Undefined)

  def test_made(self) -> None:
    """What a new QOpcUaNodeCreationAttributes answers."""
    one, other = self.one, self.other
    #  QOpcUaNodeCreationAttributes::QOpcUaNodeCreationAttributes()
    made = QOpcUaNodeCreationAttributes()
    #  QOpcUaNodeCreationAttributes::QOpcUaNodeCreationAttributes(const
    #      QOpcUaNodeCreationAttributes &other)
    made = QOpcUaNodeCreationAttributes(other)
    made = QOpcUaNodeCreationAttributes(one)
