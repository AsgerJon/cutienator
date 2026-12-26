"""
TestQWaylandXdgOutputV1 asks each function of QWaylandXdgOutputV1 what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QRect, QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandOutput
from cutienator.QtWaylandCompositor import QWaylandXdgOutputManagerV1
from cutienator.QtWaylandCompositor import QWaylandXdgOutputV1

from tests.charon_test import CharonTest


class TestQWaylandXdgOutputV1(CharonTest):
  """The functions of QWaylandXdgOutputV1."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandXdgOutputV1()
    self.other = QWaylandXdgOutputV1()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandXdgOutputV1::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandXdgOutputV1.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandXdgOutputV1.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandXdgOutputV1.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandXdgOutputV1.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandXdgOutputV1::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_manager(self) -> None:
    """What 'manager' answers."""
    one, other = self.one, self.other
    #  QWaylandXdgOutputManagerV1 *QWaylandXdgOutputV1::manager() const
    self.assertIsNone(one.manager())
    self.assertIsNone(other.manager())

  def test_output(self) -> None:
    """What 'output' answers."""
    one, other = self.one, self.other
    #  QWaylandOutput *QWaylandXdgOutputV1::output() const
    self.assertIsNone(one.output())
    self.assertIsNone(other.output())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QWaylandXdgOutputV1::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QWaylandXdgOutputV1::description() const
    self.assertAnswer(one.description(), '')
    self.assertAnswer(other.description(), '')

  def test_logical_position(self) -> None:
    """What 'logicalPosition' answers."""
    one, other = self.one, self.other
    #  QPoint QWaylandXdgOutputV1::logicalPosition() const
    self.assertAnswer(one.logicalPosition(), QPoint(0, 0))
    self.assertAnswer(other.logicalPosition(), QPoint(0, 0))

  def test_logical_size(self) -> None:
    """What 'logicalSize' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandXdgOutputV1::logicalSize() const
    self.assertAnswer(one.logicalSize(), QSize(-1, -1))
    self.assertAnswer(other.logicalSize(), QSize(-1, -1))

  def test_logical_geometry(self) -> None:
    """What 'logicalGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QWaylandXdgOutputV1::logicalGeometry() const
    self.assertAnswer(one.logicalGeometry(), QRect(0, 0, -1, -1))
    self.assertAnswer(other.logicalGeometry(), QRect(0, 0, -1, -1))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::setDescription(const QString &name)
    one.setDescription('Hello World')
    self.assertAnswer(one.description(), 'Hello World')
    other.setDescription('abcdefgh')
    self.assertAnswer(other.description(), 'abcdefgh')

  def test_set_logical_position(self) -> None:
    """What 'setLogicalPosition' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::setLogicalPosition(const QPoint &position)
    one.setLogicalPosition(QPoint(3, -4))
    self.assertAnswer(one.logicalPosition(), QPoint(3, -4))
    self.assertAnswer(one.logicalGeometry(), QRect(3, -4, -1, -1))
    other.setLogicalPosition(QPoint(-7, 5))
    self.assertAnswer(other.logicalPosition(), QPoint(-7, 5))
    self.assertAnswer(other.logicalGeometry(), QRect(-7, 5, -1, -1))

  def test_set_logical_size(self) -> None:
    """What 'setLogicalSize' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::setLogicalSize(const QSize &size)
    one.setLogicalSize(QSize(30, 20))
    self.assertAnswer(one.logicalSize(), QSize(30, 20))
    self.assertAnswer(one.logicalGeometry(), QRect(0, 0, 30, 20))
    other.setLogicalSize(QSize(7, 45))
    self.assertAnswer(other.logicalSize(), QSize(7, 45))
    self.assertAnswer(other.logicalGeometry(), QRect(0, 0, 7, 45))

  def test_made(self) -> None:
    """What a new QWaylandXdgOutputV1 answers."""
    #  QWaylandXdgOutputV1::QWaylandXdgOutputV1()
    made = QWaylandXdgOutputV1()
    #  QWaylandXdgOutputV1::QWaylandXdgOutputV1(QWaylandOutput *output,
    #      QWaylandXdgOutputManagerV1 *manager)
    output3 = QWaylandOutput()
    manager3 = QWaylandXdgOutputManagerV1()
    made = QWaylandXdgOutputV1(output3, manager3)
    output4 = QWaylandOutput()
    manager4 = QWaylandXdgOutputManagerV1()
    made = QWaylandXdgOutputV1(output4, manager4)

  def test_manager_changed(self) -> None:
    """What 'managerChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::managerChanged()
    self.assertEmits(one.managerChanged, (), ())
    self.assertEmits(other.managerChanged, (), ())

  def test_output_changed(self) -> None:
    """What 'outputChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::outputChanged()
    self.assertEmits(one.outputChanged, (), ())
    self.assertEmits(other.outputChanged, (), ())

  def test_logical_position_changed(self) -> None:
    """What 'logicalPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::logicalPositionChanged()
    self.assertEmits(one.logicalPositionChanged, (), ())
    self.assertEmits(other.logicalPositionChanged, (), ())

  def test_logical_size_changed(self) -> None:
    """What 'logicalSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::logicalSizeChanged()
    self.assertEmits(one.logicalSizeChanged, (), ())
    self.assertEmits(other.logicalSizeChanged, (), ())

  def test_logical_geometry_changed(self) -> None:
    """What 'logicalGeometryChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::logicalGeometryChanged()
    self.assertEmits(one.logicalGeometryChanged, (), ())
    self.assertEmits(other.logicalGeometryChanged, (), ())

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::nameChanged()
    self.assertEmits(one.nameChanged, (), ())
    self.assertEmits(other.nameChanged, (), ())

  def test_description_changed(self) -> None:
    """What 'descriptionChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputV1::descriptionChanged()
    self.assertEmits(one.descriptionChanged, (), ())
    self.assertEmits(other.descriptionChanged, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandXdgOutputV1::data()
    one.data()
    other.data()
