"""
TestQBoxSet asks each function of QBoxSet what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBoxSet
from cutienator.QtCore import QList, QObject, Qt
from cutienator.QtGui import QBrush, QColor, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQBoxSet(CharonTest):
  """The functions of QBoxSet."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBoxSet()
    self.other = QBoxSet()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBoxSet::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBoxSet.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBoxSet.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBoxSet.tr('Hello World'), 'Hello World')
    self.assertAnswer(QBoxSet.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBoxSet::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_label(self) -> None:
    """What 'label' answers."""
    one, other = self.one, self.other
    #  QString QBoxSet::label() const
    self.assertAnswer(one.label(), '')
    self.assertAnswer(other.label(), '')

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QBoxSet::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QBoxSet::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QBoxSet::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::setLabel(const QString label)
    one.setLabel('Hello World')
    self.assertAnswer(one.label(), 'Hello World')
    other.setLabel('abcdefgh')
    self.assertAnswer(other.label(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::setValue(const int index, const qreal value)
    one.setValue(2, 1.5)
    other.setValue(3, 0.25)

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QBoxSet &QBoxSet::operator<<(const qreal &value)
    one << 1.5
    self.assertAnswer(one.count(), 1)
    other << 0.25
    self.assertAnswer(other.count(), 1)

  def test_made(self) -> None:
    """What a new QBoxSet answers."""
    #  QBoxSet::QBoxSet(const QString label, QObject *parent)
    parent = QObject()
    made = QBoxSet('Hello World', parent)
    self.assertAnswer(made.label(), 'Hello World')
    parent2 = QObject()
    made = QBoxSet('abcdefgh', parent2)
    self.assertAnswer(made.label(), 'abcdefgh')
    made = QBoxSet()
    made = QBoxSet('Hello World')
    self.assertAnswer(made.label(), 'Hello World')
    #  QBoxSet::QBoxSet(const qreal le, const qreal lq, const qreal m, const
    #      qreal uq, const qreal ue, const QString label, QObject *parent)
    parent3 = QObject()
    made = QBoxSet(1.5, 0.25, 3.0, -2.5, 1.5, 'Hello World', parent3)
    self.assertAnswer(made.label(), 'Hello World')
    self.assertAnswer(made.count(), 5)
    parent4 = QObject()
    made = QBoxSet(0.25, 3.0, -2.5, 1.5, 0.25, 'abcdefgh', parent4)
    self.assertAnswer(made.label(), 'abcdefgh')
    self.assertAnswer(made.count(), 5)
    made = QBoxSet(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.count(), 5)
    made = QBoxSet(1.5, 0.25, 3.0, -2.5, 1.5, 'Hello World')
    self.assertAnswer(made.label(), 'Hello World')
    self.assertAnswer(made.count(), 5)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::append(const qreal value)
    one.append(1.5)
    self.assertAnswer(one.count(), 1)
    other.append(0.25)
    self.assertAnswer(other.count(), 1)
    #  void QBoxSet::append(const QList<qreal> &values)
    one.append(QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(one.count(), 5)
    other.append(QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(other.count(), 5)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::clear()
    one.clear()
    other.clear()

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::clicked()
    self.assertEmits(one.clicked, (), ())
    self.assertEmits(other.clicked, (), ())

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::hovered(bool status)
    self.assertEmits(one.hovered, (True,), (True,))
    self.assertEmits(other.hovered, (False,), (False,))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::pressed()
    self.assertEmits(one.pressed, (), ())
    self.assertEmits(other.pressed, (), ())

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::released()
    self.assertEmits(one.released, (), ())
    self.assertEmits(other.released, (), ())

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::doubleClicked()
    self.assertEmits(one.doubleClicked, (), ())
    self.assertEmits(other.doubleClicked, (), ())

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::penChanged()
    self.assertEmits(one.penChanged, (), ())
    self.assertEmits(other.penChanged, (), ())

  def test_brush_changed(self) -> None:
    """What 'brushChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::brushChanged()
    self.assertEmits(one.brushChanged, (), ())
    self.assertEmits(other.brushChanged, (), ())

  def test_values_changed(self) -> None:
    """What 'valuesChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::valuesChanged()
    self.assertEmits(one.valuesChanged, (), ())
    self.assertEmits(other.valuesChanged, (), ())

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::valueChanged(int index)
    self.assertEmits(one.valueChanged, (2,), (2,))
    self.assertEmits(other.valueChanged, (3,), (3,))

  def test_cleared(self) -> None:
    """What 'cleared' answers."""
    one, other = self.one, self.other
    #  void QBoxSet::cleared()
    self.assertEmits(one.cleared, (), ())
    self.assertEmits(other.cleared, (), ())
