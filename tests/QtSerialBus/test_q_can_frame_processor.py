"""
TestQCanFrameProcessor asks each function of QCanFrameProcessor what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QStringList
from cutienator.QtSerialBus import QCanBusFrame, QCanFrameProcessor
from cutienator.QtSerialBus import QCanMessageDescription
from cutienator.QtSerialBus import QCanUniqueIdDescription

from tests.charon_test import CharonTest


class TestQCanFrameProcessor(CharonTest):
  """The functions of QCanFrameProcessor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanFrameProcessor()
    self.other = QCanFrameProcessor()

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QCanFrameProcessor::error() const
    self.assertAnswer(one.error(), QCanFrameProcessor.Error.NULL)
    self.assertAnswer(other.error(), QCanFrameProcessor.Error.NULL)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QCanFrameProcessor::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_warnings(self) -> None:
    """What 'warnings' answers."""
    one, other = self.one, self.other
    #  QStringList QCanFrameProcessor::warnings() const
    self.assertAnswer(one.warnings(), QStringList([]))
    self.assertAnswer(other.warnings(), QStringList([]))

  def test_message_descriptions(self) -> None:
    """What 'messageDescriptions' answers."""
    one, other = self.one, self.other
    #  QList<QCanMessageDescription>
    #      QCanFrameProcessor::messageDescriptions() const
    self.assertEqual(len(one.messageDescriptions()), 0)
    self.assertEqual(len(other.messageDescriptions()), 0)

  def test_unique_id_description(self) -> None:
    """What 'uniqueIdDescription' answers."""
    one, other = self.one, self.other
    #  QCanUniqueIdDescription QCanFrameProcessor::uniqueIdDescription()
    #      const
    given = one.uniqueIdDescription()
    self.assertIs(type(given), QCanUniqueIdDescription)
    given = other.uniqueIdDescription()
    self.assertIs(type(given), QCanUniqueIdDescription)

  def test_set_message_descriptions(self) -> None:
    """What 'setMessageDescriptions' answers."""
    one, other = self.one, self.other
    #  void QCanFrameProcessor::setMessageDescriptions(const
    #      QList<QCanMessageDescription> &descriptions)
    one.setMessageDescriptions(
        QList[QCanMessageDescription](
            [
                QCanMessageDescription(),
                QCanMessageDescription(),
                QCanMessageDescription()]))
    self.assertEqual(len(one.messageDescriptions()), 1)
    other.setMessageDescriptions(
        QList[QCanMessageDescription](
            [
                QCanMessageDescription(),
                QCanMessageDescription(),
                QCanMessageDescription()]))
    self.assertEqual(len(other.messageDescriptions()), 1)

  def test_set_unique_id_description(self) -> None:
    """What 'setUniqueIdDescription' answers."""
    one, other = self.one, self.other
    #  void QCanFrameProcessor::setUniqueIdDescription(const
    #      QCanUniqueIdDescription &description)
    one.setUniqueIdDescription(QCanUniqueIdDescription())
    other.setUniqueIdDescription(QCanUniqueIdDescription())

  def test_made(self) -> None:
    """What a new QCanFrameProcessor answers."""
    #  QCanFrameProcessor::QCanFrameProcessor()
    made = QCanFrameProcessor()

  def test_parse_frame(self) -> None:
    """What 'parseFrame' answers."""
    one, other = self.one, self.other
    #  ParseResult QCanFrameProcessor::parseFrame(const QCanBusFrame &frame)
    one.parseFrame(QCanBusFrame(QCanBusFrame.FrameType.DataFrame))
    self.assertAnswer(one.error(), QCanFrameProcessor.Error.Decoding)
    self.assertAnswer(
        one.errorString(),
        'No valid unique identifier description is specified.')
    other.parseFrame(QCanBusFrame())
    self.assertAnswer(other.error(), QCanFrameProcessor.Error.Decoding)
    self.assertAnswer(
        other.errorString(),
        'No valid unique identifier description is specified.')

  def test_add_message_descriptions(self) -> None:
    """What 'addMessageDescriptions' answers."""
    one, other = self.one, self.other
    #  void QCanFrameProcessor::addMessageDescriptions(const
    #      QList<QCanMessageDescription> &descriptions)
    one.addMessageDescriptions(
        QList[QCanMessageDescription](
            [
                QCanMessageDescription(),
                QCanMessageDescription(),
                QCanMessageDescription()]))
    self.assertEqual(len(one.messageDescriptions()), 1)
    other.addMessageDescriptions(
        QList[QCanMessageDescription](
            [
                QCanMessageDescription(),
                QCanMessageDescription(),
                QCanMessageDescription()]))
    self.assertEqual(len(other.messageDescriptions()), 1)

  def test_clear_message_descriptions(self) -> None:
    """What 'clearMessageDescriptions' answers."""
    one, other = self.one, self.other
    #  void QCanFrameProcessor::clearMessageDescriptions()
    one.clearMessageDescriptions()
    other.clearMessageDescriptions()
