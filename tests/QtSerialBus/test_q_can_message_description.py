"""
TestQCanMessageDescription asks each function of QCanMessageDescription what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtSerialBus import QCanMessageDescription
from cutienator.QtSerialBus import QCanSignalDescription

from tests.charon_test import CharonTest


class TestQCanMessageDescription(CharonTest):
  """The functions of QCanMessageDescription."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanMessageDescription()
    self.other = QCanMessageDescription()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QCanMessageDescription::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QCanMessageDescription::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  quint8 QCanMessageDescription::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_transmitter(self) -> None:
    """What 'transmitter' answers."""
    one, other = self.one, self.other
    #  QString QCanMessageDescription::transmitter() const
    self.assertAnswer(one.transmitter(), '')
    self.assertAnswer(other.transmitter(), '')

  def test_comment(self) -> None:
    """What 'comment' answers."""
    one, other = self.one, self.other
    #  QString QCanMessageDescription::comment() const
    self.assertAnswer(one.comment(), '')
    self.assertAnswer(other.comment(), '')

  def test_signal_descriptions(self) -> None:
    """What 'signalDescriptions' answers."""
    one, other = self.one, self.other
    #  QList<QCanSignalDescription>
    #      QCanMessageDescription::signalDescriptions() const
    self.assertEqual(len(one.signalDescriptions()), 0)
    self.assertEqual(len(other.signalDescriptions()), 0)

  def test_signal_description_for_name(self) -> None:
    """What 'signalDescriptionForName' answers."""
    one, other = self.one, self.other
    #  QCanSignalDescription
    #      QCanMessageDescription::signalDescriptionForName(const QString
    #      &name) const
    given = one.signalDescriptionForName('Hello World')
    self.assertIs(type(given), QCanSignalDescription)
    given = other.signalDescriptionForName('abcdefgh')
    self.assertIs(type(given), QCanSignalDescription)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::setSize(quint8 size)
    one.setSize(2)
    self.assertAnswer(one.size(), 2)
    other.setSize(3)
    self.assertAnswer(other.size(), 3)

  def test_set_transmitter(self) -> None:
    """What 'setTransmitter' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::setTransmitter(const QString
    #      &transmitter)
    one.setTransmitter('Hello World')
    self.assertAnswer(one.transmitter(), 'Hello World')
    other.setTransmitter('abcdefgh')
    self.assertAnswer(other.transmitter(), 'abcdefgh')

  def test_set_comment(self) -> None:
    """What 'setComment' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::setComment(const QString &text)
    one.setComment('Hello World')
    self.assertAnswer(one.comment(), 'Hello World')
    other.setComment('abcdefgh')
    self.assertAnswer(other.comment(), 'abcdefgh')

  def test_set_signal_descriptions(self) -> None:
    """What 'setSignalDescriptions' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::setSignalDescriptions(const
    #      QList<QCanSignalDescription> &descriptions)
    one.setSignalDescriptions(
        QList[QCanSignalDescription](
            [
                QCanSignalDescription(),
                QCanSignalDescription(),
                QCanSignalDescription()]))
    self.assertEqual(len(one.signalDescriptions()), 1)
    other.setSignalDescriptions(
        QList[QCanSignalDescription](
            [
                QCanSignalDescription(),
                QCanSignalDescription(),
                QCanSignalDescription()]))
    self.assertEqual(len(other.signalDescriptions()), 1)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QCanMessageDescription &msg)
    self.assertAnswer(
        self.debugged(one), 'QCanMessageDescription("", ID = 0, Size = 0) ')
    self.assertAnswer(
        self.debugged(other),
        'QCanMessageDescription("", ID = 0, Size = 0) ')

  def test_made(self) -> None:
    """What a new QCanMessageDescription answers."""
    one, other = self.one, self.other
    #  QCanMessageDescription::QCanMessageDescription()
    made = QCanMessageDescription()
    #  QCanMessageDescription::QCanMessageDescription(const
    #      QCanMessageDescription &other)
    made = QCanMessageDescription(other)
    made = QCanMessageDescription(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::swap(QCanMessageDescription &other)
    one.swap(other)
    other.swap(one)

  def test_clear_signal_descriptions(self) -> None:
    """What 'clearSignalDescriptions' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::clearSignalDescriptions()
    one.clearSignalDescriptions()
    other.clearSignalDescriptions()

  def test_add_signal_description(self) -> None:
    """What 'addSignalDescription' answers."""
    one, other = self.one, self.other
    #  void QCanMessageDescription::addSignalDescription(const
    #      QCanSignalDescription &description)
    one.addSignalDescription(QCanSignalDescription())
    self.assertEqual(len(one.signalDescriptions()), 1)
    other.addSignalDescription(QCanSignalDescription())
    self.assertEqual(len(other.signalDescriptions()), 1)
