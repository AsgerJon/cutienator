"""
TestQLogValue3DAxisFormatter asks each function of QLogValue3DAxisFormatter
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGraphs import QLogValue3DAxisFormatter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLogValue3DAxisFormatter(CharonTest):
  """The functions of QLogValue3DAxisFormatter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLogValue3DAxisFormatter()
    self.other = QLogValue3DAxisFormatter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLogValue3DAxisFormatter::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QLogValue3DAxisFormatter.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QLogValue3DAxisFormatter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QLogValue3DAxisFormatter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLogValue3DAxisFormatter.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLogValue3DAxisFormatter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_base(self) -> None:
    """What 'base' answers."""
    one, other = self.one, self.other
    #  qreal QLogValue3DAxisFormatter::base() const
    self.assertAnswer(one.base(), 10.0)
    self.assertAnswer(other.base(), 10.0)

  def test_auto_sub_grid(self) -> None:
    """What 'autoSubGrid' answers."""
    one, other = self.one, self.other
    #  bool QLogValue3DAxisFormatter::autoSubGrid() const
    self.assertAnswer(one.autoSubGrid(), True)
    self.assertAnswer(other.autoSubGrid(), True)

  def test_edge_labels_visible(self) -> None:
    """What 'edgeLabelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QLogValue3DAxisFormatter::edgeLabelsVisible() const
    self.assertAnswer(one.edgeLabelsVisible(), True)
    self.assertAnswer(other.edgeLabelsVisible(), True)

  def test_create_new_instance(self) -> None:
    """What 'createNewInstance' answers."""
    one, other = self.one, self.other
    #  QValue3DAxisFormatter *QLogValue3DAxisFormatter::createNewInstance()
    #      const
    self.assertIs(type(one.createNewInstance()), QLogValue3DAxisFormatter)
    self.assertIs(type(other.createNewInstance()), QLogValue3DAxisFormatter)

  def test_position_at(self) -> None:
    """What 'positionAt' answers."""
    one, other = self.one, self.other
    #  float QLogValue3DAxisFormatter::positionAt(float value) const
    self.assertAnswer(one.positionAt(1.5), float('inf'))
    self.assertAnswer(other.positionAt(0.25), float('-inf'))

  def test_value_at(self) -> None:
    """What 'valueAt' answers."""
    one, other = self.one, self.other
    #  float QLogValue3DAxisFormatter::valueAt(float position) const
    self.assertAnswer(one.valueAt(1.5), 1.0)
    self.assertAnswer(other.valueAt(0.25), 1.0)

  def test_set_base(self) -> None:
    """What 'setBase' answers."""
    one = self.one
    #  void QLogValue3DAxisFormatter::setBase(qreal base)
    one.setBase(1.5)
    self.assertAnswer(one.base(), 1.5)

  def test_set_auto_sub_grid(self) -> None:
    """What 'setAutoSubGrid' answers."""
    one, other = self.one, self.other
    #  void QLogValue3DAxisFormatter::setAutoSubGrid(bool enabled)
    one.setAutoSubGrid(True)
    other.setAutoSubGrid(False)
    self.assertAnswer(other.autoSubGrid(), False)

  def test_set_edge_labels_visible(self) -> None:
    """What 'setEdgeLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QLogValue3DAxisFormatter::setEdgeLabelsVisible(bool enabled)
    one.setEdgeLabelsVisible(True)
    other.setEdgeLabelsVisible(False)
    self.assertAnswer(other.edgeLabelsVisible(), False)

  def test_made(self) -> None:
    """What a new QLogValue3DAxisFormatter answers."""
    #  QLogValue3DAxisFormatter::QLogValue3DAxisFormatter(QObject *parent)
    parent = QObject()
    made = QLogValue3DAxisFormatter(parent)
    parent2 = QObject()
    made = QLogValue3DAxisFormatter(parent2)
    made = QLogValue3DAxisFormatter()

  def test_base_changed(self) -> None:
    """What 'baseChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValue3DAxisFormatter::baseChanged(qreal base)
    self.assertEmits(one.baseChanged, (1.5,), (1.5,))
    self.assertEmits(other.baseChanged, (0.25,), (0.25,))

  def test_auto_sub_grid_changed(self) -> None:
    """What 'autoSubGridChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValue3DAxisFormatter::autoSubGridChanged(bool enabled)
    self.assertEmits(one.autoSubGridChanged, (True,), (True,))
    self.assertEmits(other.autoSubGridChanged, (False,), (False,))

  def test_edge_labels_visible_changed(self) -> None:
    """What 'edgeLabelsVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QLogValue3DAxisFormatter::edgeLabelsVisibleChanged(bool enabled)
    self.assertEmits(one.edgeLabelsVisibleChanged, (True,), (True,))
    self.assertEmits(other.edgeLabelsVisibleChanged, (False,), (False,))

class TestQLogValue3DAxisFormatterOfQt(TestQLogValue3DAxisFormatter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
