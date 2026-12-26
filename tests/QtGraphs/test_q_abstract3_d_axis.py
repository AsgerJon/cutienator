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
from cutienator.QtGraphs import QAbstract3DAxis, QCategory3DAxis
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
    #  QAbstract3DAxis::AxisOrientation QAbstract3DAxis::orientation() const
    self.assertAnswer(
        one.orientation(), QAbstract3DAxis.AxisOrientation.NULL)
    self.assertAnswer(
        other.orientation(), QAbstract3DAxis.AxisOrientation.NULL)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstract3DAxis::AxisType QAbstract3DAxis::type() const
    self.assertAnswer(one.type(), QAbstract3DAxis.AxisType.Category)
    self.assertAnswer(other.type(), QAbstract3DAxis.AxisType.Category)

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

  def test_is_scale_labels_by_count(self) -> None:
    """What 'isScaleLabelsByCount' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::isScaleLabelsByCount() const
    self.assertAnswer(one.isScaleLabelsByCount(), False)
    self.assertAnswer(other.isScaleLabelsByCount(), False)

  def test_label_size(self) -> None:
    """What 'labelSize' answers."""
    one, other = self.one, self.other
    #  qreal QAbstract3DAxis::labelSize() const
    self.assertAnswer(one.labelSize(), 1.0)
    self.assertAnswer(other.labelSize(), 1.0)

  def test_label_auto_angle(self) -> None:
    """What 'labelAutoAngle' answers."""
    one, other = self.one, self.other
    #  float QAbstract3DAxis::labelAutoAngle() const
    self.assertAnswer(one.labelAutoAngle(), 0.0)
    self.assertAnswer(other.labelAutoAngle(), 0.0)

  def test_is_title_visible(self) -> None:
    """What 'isTitleVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::isTitleVisible() const
    self.assertAnswer(one.isTitleVisible(), False)
    self.assertAnswer(other.isTitleVisible(), False)

  def test_labels_visible(self) -> None:
    """What 'labelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::labelsVisible() const
    self.assertAnswer(one.labelsVisible(), True)
    self.assertAnswer(other.labelsVisible(), True)

  def test_is_title_fixed(self) -> None:
    """What 'isTitleFixed' answers."""
    one, other = self.one, self.other
    #  bool QAbstract3DAxis::isTitleFixed() const
    self.assertAnswer(one.isTitleFixed(), True)
    self.assertAnswer(other.isTitleFixed(), True)

  def test_title_offset(self) -> None:
    """What 'titleOffset' answers."""
    one, other = self.one, self.other
    #  float QAbstract3DAxis::titleOffset() const
    self.assertAnswer(one.titleOffset(), 0.0)
    self.assertAnswer(other.titleOffset(), 0.0)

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

  def test_set_scale_labels_by_count(self) -> None:
    """What 'setScaleLabelsByCount' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setScaleLabelsByCount(bool adjust)
    one.setScaleLabelsByCount(True)
    self.assertAnswer(one.isScaleLabelsByCount(), True)
    other.setScaleLabelsByCount(False)

  def test_set_label_size(self) -> None:
    """What 'setLabelSize' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setLabelSize(qreal size)
    one.setLabelSize(1.5)
    self.assertAnswer(one.labelSize(), 1.5)
    other.setLabelSize(0.25)
    self.assertAnswer(other.labelSize(), 0.25)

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

  def test_set_label_auto_angle(self) -> None:
    """What 'setLabelAutoAngle' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setLabelAutoAngle(float degree)
    one.setLabelAutoAngle(1.5)
    self.assertAnswer(one.labelAutoAngle(), 1.5)
    other.setLabelAutoAngle(0.25)
    self.assertAnswer(other.labelAutoAngle(), 0.25)

  def test_set_title_visible(self) -> None:
    """What 'setTitleVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setTitleVisible(bool visible)
    one.setTitleVisible(True)
    self.assertAnswer(one.isTitleVisible(), True)
    other.setTitleVisible(False)

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    other.setLabelsVisible(False)
    self.assertAnswer(other.labelsVisible(), False)

  def test_set_title_fixed(self) -> None:
    """What 'setTitleFixed' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setTitleFixed(bool fixed)
    one.setTitleFixed(True)
    other.setTitleFixed(False)
    self.assertAnswer(other.isTitleFixed(), False)

  def test_set_title_offset(self) -> None:
    """What 'setTitleOffset' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::setTitleOffset(float offset)
    one.setTitleOffset(1.5)
    other.setTitleOffset(0.25)
    self.assertAnswer(other.titleOffset(), 0.25)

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
        (QAbstract3DAxis.AxisOrientation.X,),
        (QAbstract3DAxis.AxisOrientation.X,))
    self.assertEmits(
        other.orientationChanged,
        (QAbstract3DAxis.AxisOrientation.Z,),
        (QAbstract3DAxis.AxisOrientation.Z,))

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

  def test_scale_labels_by_count_changed(self) -> None:
    """What 'scaleLabelsByCountChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::scaleLabelsByCountChanged(bool adjust)
    self.assertEmits(one.scaleLabelsByCountChanged, (True,), (True,))
    self.assertEmits(other.scaleLabelsByCountChanged, (False,), (False,))

  def test_label_size_changed(self) -> None:
    """What 'labelSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::labelSizeChanged(qreal size)
    self.assertEmits(one.labelSizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelSizeChanged, (0.25,), (0.25,))

  def test_label_auto_angle_changed(self) -> None:
    """What 'labelAutoAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::labelAutoAngleChanged(float angle)
    self.assertEmits(one.labelAutoAngleChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelAutoAngleChanged, (0.25,), (0.25,))

  def test_title_visible_changed(self) -> None:
    """What 'titleVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::titleVisibleChanged(bool visible)
    self.assertEmits(one.titleVisibleChanged, (True,), (True,))
    self.assertEmits(other.titleVisibleChanged, (False,), (False,))

  def test_label_visible_changed(self) -> None:
    """What 'labelVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::labelVisibleChanged(bool visible)
    self.assertEmits(one.labelVisibleChanged, (True,), (True,))
    self.assertEmits(other.labelVisibleChanged, (False,), (False,))

  def test_title_fixed_changed(self) -> None:
    """What 'titleFixedChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::titleFixedChanged(bool fixed)
    self.assertEmits(one.titleFixedChanged, (True,), (True,))
    self.assertEmits(other.titleFixedChanged, (False,), (False,))

  def test_title_offset_changed(self) -> None:
    """What 'titleOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstract3DAxis::titleOffsetChanged(float offset)
    self.assertEmits(one.titleOffsetChanged, (1.5,), (1.5,))
    self.assertEmits(other.titleOffsetChanged, (0.25,), (0.25,))
