"""
TestQPolarChart asks each function of QPolarChart what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QPolarChart
from cutienator.QtCore import QRectF, Qt
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsRectItem

from tests.charon_test import CharonTest


class TestQPolarChart(CharonTest):
  """The functions of QPolarChart."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPolarChart()
    self.other = QPolarChart()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPolarChart::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPolarChart.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPolarChart.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPolarChart.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPolarChart.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPolarChart::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QPolarChart answers."""
    #  QPolarChart::QPolarChart(QGraphicsItem *parent, Qt::WindowFlags
    #      wFlags)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QPolarChart(parent, Qt.WindowFlags.Window)
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    self.assertAnswer(made.isWindow(), True)
    self.assertAnswer(made.isPanel(), True)
    self.assertAnswer(
        made.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges |
        QGraphicsItem.GraphicsItemFlags.ItemIsPanel)
    made = QPolarChart()
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QPolarChart(parent3)
