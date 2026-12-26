"""
TestQAbstract3DAxis asks each function of QAbstract3DAxis what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtDataVisualization import QAbstract3DAxis, QCategory3DAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstract3DAxis(CharonTest):
  """The functions of QAbstract3DAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCategory3DAxis()
    self.other = QCategory3DAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstract3DAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstract3DAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstract3DAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstract3DAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstract3DAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstract3DAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QAbstract3DAxis::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_labels(self) -> None:
    """What 'labels' answers."""
    one, other = self.one, self.other
    #  QStringList QAbstract3DAxis::labels() const
    self.assertAnswer(one.labels(), QStringList([]))
    self.assertAnswer(other.labels(), QStringList([]))

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  AxisOrientation QAbstract3DAxis::orientation() const
    self.assertAnswer(
        one.orientation(),
        QAbstract3DAxis.AxisOrientation.AxisOrientationNone)
    self.assertAnswer(
        other.orientation(),
        QAbstract3DAxis.AxisOrientation.AxisOrientationNone)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QAbstract3DAxis::type() const
    self.assertAnswer(one.type(), QAbstract3DAxis.AxisType.AxisTypeCategory)
    self.assertAnswer(
        other.type(), QAbstract3DAxis.AxisType.AxisTypeCategory)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  float QAbstract3DAxis::min() const
    self.assertAnswer(one.min(), 0.0)
    self.assertAnswer(other.min(), 0.0)

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  float QAbstract3DAxis::max() const
    self.assertAnswer(one.max(), 10.0)
    self.assertAnswer(other.max(), 10.0)

  def test_is_auto_adjust_range(self) -> None:
    """What 'isAutoAdjustRange' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::isAutoAdjustRange() const
    self.assertAnswer(one.isAutoAdjustRange(), True)
    self.assertAnswer(other.isAutoAdjustRange(), True)

  def test_label_auto_rotation(self) -> None:
    """What 'labelAutoRotation' answers."""
    one, other = self.one, self.other
    #  float QAbstract3DAxis::labelAutoRotation() const
    self.assertAnswer(one.labelAutoRotation(), 0.0)
    self.assertAnswer(other.labelAutoRotation(), 0.0)

  def test_is_title_visible(self) -> None:
    """What 'isTitleVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::isTitleVisible() const
    self.assertAnswer(one.isTitleVisible(), False)
    self.assertAnswer(other.isTitleVisible(), False)

  def test_is_title_fixed(self) -> None:
    """What 'isTitleFixed' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::isTitleFixed() const
    self.assertAnswer(one.isTitleFixed(), True)
    self.assertAnswer(other.isTitleFixed(), True)

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_labels(self) -> None:
    """What 'setLabels' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setLabels(const QStringList &labels)
    one.setLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.labels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.labels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setMin(float min)
    one.setMin(1.5)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.isAutoAdjustRange(), False)
    other.setMin(0.25)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.isAutoAdjustRange(), False)

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setMax(float max)
    one.setMax(1.5)
    self.assertAnswer(one.max(), 1.5)
    self.assertAnswer(one.isAutoAdjustRange(), False)
    other.setMax(0.25)
    self.assertAnswer(other.max(), 0.25)
    self.assertAnswer(other.isAutoAdjustRange(), False)

  def test_set_auto_adjust_range(self) -> None:
    """What 'setAutoAdjustRange' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setAutoAdjustRange(bool autoAdjust)
    one.setAutoAdjustRange(True)
    other.setAutoAdjustRange(False)
    self.assertAnswer(other.isAutoAdjustRange(), False)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setRange(float min, float max)
    one.setRange(1.5, 0.25)
    self.assertAnswer(one.min(), 1.5)
    self.assertAnswer(one.max(), 2.5)
    self.assertAnswer(one.isAutoAdjustRange(), False)
    other.setRange(0.25, 3.0)
    self.assertAnswer(other.min(), 0.25)
    self.assertAnswer(other.max(), 3.0)
    self.assertAnswer(other.isAutoAdjustRange(), False)

  def test_set_label_auto_rotation(self) -> None:
    """What 'setLabelAutoRotation' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setLabelAutoRotation(float angle)
    one.setLabelAutoRotation(1.5)
    self.assertAnswer(one.labelAutoRotation(), 1.5)
    other.setLabelAutoRotation(0.25)
    self.assertAnswer(other.labelAutoRotation(), 0.25)

  def test_set_title_visible(self) -> None:
    """What 'setTitleVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setTitleVisible(bool visible)
    one.setTitleVisible(True)
    self.assertAnswer(one.isTitleVisible(), True)
    other.setTitleVisible(False)

  def test_set_title_fixed(self) -> None:
    """What 'setTitleFixed' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setTitleFixed(bool fixed)
    one.setTitleFixed(True)
    other.setTitleFixed(False)
    self.assertAnswer(other.isTitleFixed(), False)

  def test_title_changed(self) -> None:
    """What 'titleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::titleChanged(const QString &newTitle)
    self.assertEmits(one.titleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.titleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_labels_changed(self) -> None:
    """What 'labelsChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::labelsChanged()
    self.assertEmits(one.labelsChanged, (), ())
    self.assertEmits(other.labelsChanged, (), ())

  def test_orientation_changed(self) -> None:
    """What 'orientationChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QAbstract3DAxis::orientationChanged(QAbstract3DAxis::AxisOrientati
    #      on orientation)
    self.assertEmits(
        one.orientationChanged,
        (QAbstract3DAxis.AxisOrientation.AxisOrientationX,),
        (QAbstract3DAxis.AxisOrientation.AxisOrientationX,))
    self.assertEmits(
        other.orientationChanged,
        (QAbstract3DAxis.AxisOrientation.AxisOrientationZ,),
        (QAbstract3DAxis.AxisOrientation.AxisOrientationZ,))

  def test_min_changed(self) -> None:
    """What 'minChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::minChanged(float value)
    self.assertEmits(one.minChanged, (1.5,), (1.5,))
    self.assertEmits(other.minChanged, (0.25,), (0.25,))

  def test_max_changed(self) -> None:
    """What 'maxChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::maxChanged(float value)
    self.assertEmits(one.maxChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxChanged, (0.25,), (0.25,))

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::rangeChanged(float min, float max)
    self.assertEmits(one.rangeChanged, (1.5, 0.25), (1.5, 0.25))
    self.assertEmits(other.rangeChanged, (0.25, 3.0), (0.25, 3.0))

  def test_auto_adjust_range_changed(self) -> None:
    """What 'autoAdjustRangeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::autoAdjustRangeChanged(bool autoAdjust)
    self.assertEmits(one.autoAdjustRangeChanged, (True,), (True,))
    self.assertEmits(other.autoAdjustRangeChanged, (False,), (False,))

  def test_label_auto_rotation_changed(self) -> None:
    """What 'labelAutoRotationChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::labelAutoRotationChanged(float angle)
    self.assertEmits(one.labelAutoRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelAutoRotationChanged, (0.25,), (0.25,))

  def test_title_visibility_changed(self) -> None:
    """What 'titleVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::titleVisibilityChanged(bool visible)
    self.assertEmits(one.titleVisibilityChanged, (True,), (True,))
    self.assertEmits(other.titleVisibilityChanged, (False,), (False,))

  def test_title_fixed_changed(self) -> None:
    """What 'titleFixedChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::titleFixedChanged(bool fixed)
    self.assertEmits(one.titleFixedChanged, (True,), (True,))
    self.assertEmits(other.titleFixedChanged, (False,), (False,))
