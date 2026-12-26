"""
TestQAbstractSeries asks each function of QAbstractSeries what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QAreaSeries
from cutienator.QtCharts import QBarCategoryAxis
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQAbstractSeries(CharonTest):
  """The functions of QAbstractSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAreaSeries()
    self.other = QAreaSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  SeriesType QAbstractSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.SeriesTypeArea)
    self.assertAnswer(
        other.type(), QAbstractSeries.SeriesType.SeriesTypeArea)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QAbstractSeries::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QAbstractSeries::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_use_open_gl(self) -> None:
    """What 'useOpenGL' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::useOpenGL() const
    self.assertAnswer(one.useOpenGL(), False)
    self.assertAnswer(other.useOpenGL(), False)

  def test_chart(self) -> None:
    """What 'chart' answers."""
    one, other = self.one, self.other
    #  QChart *QAbstractSeries::chart() const
    self.assertIsNone(one.chart())
    self.assertIsNone(other.chart())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)
    one.setVisible()

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    self.assertAnswer(one.opacity(), 1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_set_use_open_gl(self) -> None:
    """What 'setUseOpenGL' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setUseOpenGL(bool enable)
    one.setUseOpenGL(True)
    other.setUseOpenGL(False)
    one.setUseOpenGL()

  def test_attach_axis(self) -> None:
    """What 'attachAxis' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::attachAxis(QAbstractAxis *axis)
    axis = QBarCategoryAxis()
    self.assertAnswer(one.attachAxis(axis), False)
    axis2 = QBarCategoryAxis()
    self.assertAnswer(other.attachAxis(axis2), False)
    axis3 = QBarCategoryAxis()
    self.assertAnswer(one.attachAxis(axis3), False)
    axis4 = QBarCategoryAxis()
    self.assertAnswer(other.attachAxis(axis4), False)

  def test_detach_axis(self) -> None:
    """What 'detachAxis' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::detachAxis(QAbstractAxis *axis)
    axis = QBarCategoryAxis()
    self.assertAnswer(one.detachAxis(axis), False)
    axis2 = QBarCategoryAxis()
    self.assertAnswer(other.detachAxis(axis2), False)
    axis3 = QBarCategoryAxis()
    self.assertAnswer(one.detachAxis(axis3), False)
    axis4 = QBarCategoryAxis()
    self.assertAnswer(other.detachAxis(axis4), False)

  def test_attached_axes(self) -> None:
    """What 'attachedAxes' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractAxis *> QAbstractSeries::attachedAxes()
    self.assertEqual(len(one.attachedAxes()), 0)
    self.assertEqual(len(other.attachedAxes()), 0)

  def test_show(self) -> None:
    """What 'show' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::show()
    one.show()
    other.show()

  def test_hide(self) -> None:
    """What 'hide' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hide()
    one.hide()
    self.assertAnswer(one.isVisible(), False)
    other.hide()
    self.assertAnswer(other.isVisible(), False)

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::nameChanged()
    self.assertEmits(one.nameChanged, (), ())
    self.assertEmits(other.nameChanged, (), ())

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::visibleChanged()
    self.assertEmits(one.visibleChanged, (), ())
    self.assertEmits(other.visibleChanged, (), ())

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::opacityChanged()
    self.assertEmits(one.opacityChanged, (), ())
    self.assertEmits(other.opacityChanged, (), ())

  def test_use_open_glchanged(self) -> None:
    """What 'useOpenGLChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::useOpenGLChanged()
    self.assertEmits(one.useOpenGLChanged, (), ())
    self.assertEmits(other.useOpenGLChanged, (), ())

class TestQAbstractSeriesOfQt(TestQAbstractSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
