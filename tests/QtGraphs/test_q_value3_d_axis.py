"""
TestQValue3DAxis asks each function of QValue3DAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGraphs import QValue3DAxis, QValue3DAxisFormatter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQValue3DAxis(CharonTest):
  """The functions of QValue3DAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QValue3DAxis()
    self.other = QValue3DAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QValue3DAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QValue3DAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QValue3DAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QValue3DAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QValue3DAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QValue3DAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_segment_count(self) -> None:
    """What 'segmentCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QValue3DAxis::segmentCount() const
    self.assertAnswer(one.segmentCount(), 5)
    self.assertAnswer(other.segmentCount(), 5)

  def test_sub_segment_count(self) -> None:
    """What 'subSegmentCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QValue3DAxis::subSegmentCount() const
    self.assertAnswer(one.subSegmentCount(), 1)
    self.assertAnswer(other.subSegmentCount(), 1)

  def test_label_format(self) -> None:
    """What 'labelFormat' answers."""
    one, other = self.one, self.other
    #  QString QValue3DAxis::labelFormat() const
    self.assertAnswer(one.labelFormat(), '%.2f')
    self.assertAnswer(other.labelFormat(), '%.2f')

  def test_formatter(self) -> None:
    """What 'formatter' answers."""
    one, other = self.one, self.other
    #  QValue3DAxisFormatter *QValue3DAxis::formatter() const
    self.assertIs(type(one.formatter()), QValue3DAxisFormatter)
    self.assertIs(type(other.formatter()), QValue3DAxisFormatter)

  def test_reversed(self) -> None:
    """What 'reversed' answers."""
    one, other = self.one, self.other
    #  bool QValue3DAxis::reversed() const
    self.assertAnswer(one.reversed(), False)
    self.assertAnswer(other.reversed(), False)

  def test_set_segment_count(self) -> None:
    """What 'setSegmentCount' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::setSegmentCount(qsizetype count)
    one.setSegmentCount(2)
    self.assertAnswer(one.segmentCount(), 2)
    self.assertAnswer(one.labels(), QStringList(['0.00', '5.00', '10.00']))
    other.setSegmentCount(3)
    self.assertAnswer(other.segmentCount(), 3)
    self.assertAnswer(
        other.labels(), QStringList(['0.00', '3.33', '6.67', '10.00']))

  def test_set_sub_segment_count(self) -> None:
    """What 'setSubSegmentCount' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::setSubSegmentCount(qsizetype count)
    one.setSubSegmentCount(2)
    self.assertAnswer(one.subSegmentCount(), 2)
    other.setSubSegmentCount(3)
    self.assertAnswer(other.subSegmentCount(), 3)

  def test_set_label_format(self) -> None:
    """What 'setLabelFormat' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::setLabelFormat(const QString &format)
    one.setLabelFormat('Hello World')
    self.assertAnswer(one.labelFormat(), 'Hello World')
    self.assertAnswer(
        one.labels(),
        QStringList(
            [
                'Hello World',
                'Hello World',
                'Hello World',
                'Hello World',
                'Hello World',
                'Hello World']))
    other.setLabelFormat('abcdefgh')
    self.assertAnswer(other.labelFormat(), 'abcdefgh')
    self.assertAnswer(
        other.labels(),
        QStringList(
            [
                'abcdefgh',
                'abcdefgh',
                'abcdefgh',
                'abcdefgh',
                'abcdefgh',
                'abcdefgh']))

  def test_set_formatter(self) -> None:
    """What 'setFormatter' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::setFormatter(QValue3DAxisFormatter *formatter)
    formatter = QValue3DAxisFormatter()
    one.setFormatter(formatter)
    formatter2 = QValue3DAxisFormatter()
    other.setFormatter(formatter2)

  def test_set_reversed(self) -> None:
    """What 'setReversed' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::setReversed(bool enable)
    one.setReversed(True)
    self.assertAnswer(one.reversed(), True)
    other.setReversed(False)

  def test_made(self) -> None:
    """What a new QValue3DAxis answers."""
    #  QValue3DAxis::QValue3DAxis(QObject *parent)
    parent = QObject()
    made = QValue3DAxis(parent)
    parent2 = QObject()
    made = QValue3DAxis(parent2)
    made = QValue3DAxis()

  def test_recalculate(self) -> None:
    """What 'recalculate' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::recalculate()
    one.recalculate()
    other.recalculate()

  def test_grid_size(self) -> None:
    """What 'gridSize' answers."""
    one, other = self.one, self.other
    #  qsizetype QValue3DAxis::gridSize()
    self.assertAnswer(one.gridSize(), 0)
    self.assertAnswer(other.gridSize(), 0)

  def test_sub_grid_size(self) -> None:
    """What 'subGridSize' answers."""
    one, other = self.one, self.other
    #  qsizetype QValue3DAxis::subGridSize()
    self.assertAnswer(one.subGridSize(), 0)
    self.assertAnswer(other.subGridSize(), 0)

  def test_position_at(self) -> None:
    """What 'positionAt' answers."""
    one, other = self.one, self.other
    #  float QValue3DAxis::positionAt(float x)
    self.assertAnswer(one.positionAt(1.5), float('inf'))
    self.assertAnswer(other.positionAt(0.25), float('inf'))

  def test_string_for_value(self) -> None:
    """What 'stringForValue' answers."""
    one, other = self.one, self.other
    #  QString QValue3DAxis::stringForValue(float x)
    self.assertAnswer(one.stringForValue(1.5), '1.50')
    self.assertAnswer(other.stringForValue(0.25), '0.25')

  def test_segment_count_changed(self) -> None:
    """What 'segmentCountChanged' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::segmentCountChanged(qsizetype count)
    self.assertEmits(one.segmentCountChanged, (2,), (2,))
    self.assertEmits(other.segmentCountChanged, (3,), (3,))

  def test_sub_segment_count_changed(self) -> None:
    """What 'subSegmentCountChanged' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::subSegmentCountChanged(qsizetype count)
    self.assertEmits(one.subSegmentCountChanged, (2,), (2,))
    self.assertEmits(other.subSegmentCountChanged, (3,), (3,))

  def test_label_format_changed(self) -> None:
    """What 'labelFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::labelFormatChanged(const QString &format)
    self.assertEmits(
        one.labelFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_formatter_changed(self) -> None:
    """What 'formatterChanged' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::formatterChanged(QValue3DAxisFormatter *formatter)
    formatter = QValue3DAxisFormatter()
    self.assertEmits(one.formatterChanged, (formatter,), (formatter,))
    formatter2 = QValue3DAxisFormatter()
    self.assertEmits(other.formatterChanged, (formatter2,), (formatter2,))

  def test_reversed_changed(self) -> None:
    """What 'reversedChanged' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::reversedChanged(bool enable)
    self.assertEmits(one.reversedChanged, (True,), (True,))
    self.assertEmits(other.reversedChanged, (False,), (False,))

  def test_formatter_dirty(self) -> None:
    """What 'formatterDirty' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxis::formatterDirty()
    self.assertEmits(one.formatterDirty, (), ())
    self.assertEmits(other.formatterDirty, (), ())
