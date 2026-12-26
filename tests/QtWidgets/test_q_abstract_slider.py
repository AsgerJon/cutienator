"""
TestQAbstractSlider asks each function of QAbstractSlider what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QKeyEvent, QWheelEvent
from cutienator.QtWidgets import QAbstractSlider, QApplication, QWidget

from tests.charon_test import CharonTest


class TestQAbstractSlider(CharonTest):
  """The functions of QAbstractSlider."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractSlider()
    self.other = QAbstractSlider()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractSlider::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractSlider.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractSlider.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractSlider.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractSlider.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractSlider::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QAbstractSlider::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_minimum(self) -> None:
    """What 'minimum' answers."""
    one, other = self.one, self.other
    #  int QAbstractSlider::minimum() const
    self.assertAnswer(one.minimum(), 0)
    self.assertAnswer(other.minimum(), 0)

  def test_maximum(self) -> None:
    """What 'maximum' answers."""
    one, other = self.one, self.other
    #  int QAbstractSlider::maximum() const
    self.assertAnswer(one.maximum(), 99)
    self.assertAnswer(other.maximum(), 99)

  def test_single_step(self) -> None:
    """What 'singleStep' answers."""
    one, other = self.one, self.other
    #  int QAbstractSlider::singleStep() const
    self.assertAnswer(one.singleStep(), 1)
    self.assertAnswer(other.singleStep(), 1)

  def test_page_step(self) -> None:
    """What 'pageStep' answers."""
    one, other = self.one, self.other
    #  int QAbstractSlider::pageStep() const
    self.assertAnswer(one.pageStep(), 10)
    self.assertAnswer(other.pageStep(), 10)

  def test_has_tracking(self) -> None:
    """What 'hasTracking' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSlider::hasTracking() const
    self.assertAnswer(one.hasTracking(), True)
    self.assertAnswer(other.hasTracking(), True)

  def test_is_slider_down(self) -> None:
    """What 'isSliderDown' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSlider::isSliderDown() const
    self.assertAnswer(one.isSliderDown(), False)
    self.assertAnswer(other.isSliderDown(), False)

  def test_slider_position(self) -> None:
    """What 'sliderPosition' answers."""
    one, other = self.one, self.other
    #  int QAbstractSlider::sliderPosition() const
    self.assertAnswer(one.sliderPosition(), 0)
    self.assertAnswer(other.sliderPosition(), 0)

  def test_inverted_appearance(self) -> None:
    """What 'invertedAppearance' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSlider::invertedAppearance() const
    self.assertAnswer(one.invertedAppearance(), False)
    self.assertAnswer(other.invertedAppearance(), False)

  def test_inverted_controls(self) -> None:
    """What 'invertedControls' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSlider::invertedControls() const
    self.assertAnswer(one.invertedControls(), False)
    self.assertAnswer(other.invertedControls(), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  int QAbstractSlider::value() const
    self.assertAnswer(one.value(), 0)
    self.assertAnswer(other.value(), 0)

  def test_repeat_action(self) -> None:
    """What 'repeatAction' answers."""
    one, other = self.one, self.other
    #  SliderAction QAbstractSlider::repeatAction() const
    self.assertAnswer(
        one.repeatAction(), QAbstractSlider.SliderAction.SliderNoAction)
    self.assertAnswer(
        other.repeatAction(), QAbstractSlider.SliderAction.SliderNoAction)

  def test_set_minimum(self) -> None:
    """What 'setMinimum' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setMinimum(int a0)
    one.setMinimum(2)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.sliderPosition(), 2)
    self.assertAnswer(one.value(), 2)
    other.setMinimum(3)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.sliderPosition(), 3)
    self.assertAnswer(other.value(), 3)

  def test_set_maximum(self) -> None:
    """What 'setMaximum' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setMaximum(int a0)
    one.setMaximum(2)
    self.assertAnswer(one.maximum(), 2)
    other.setMaximum(3)
    self.assertAnswer(other.maximum(), 3)

  def test_set_single_step(self) -> None:
    """What 'setSingleStep' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setSingleStep(int a0)
    one.setSingleStep(2)
    self.assertAnswer(one.singleStep(), 2)
    other.setSingleStep(3)
    self.assertAnswer(other.singleStep(), 3)

  def test_set_page_step(self) -> None:
    """What 'setPageStep' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setPageStep(int a0)
    one.setPageStep(2)
    self.assertAnswer(one.pageStep(), 2)
    other.setPageStep(3)
    self.assertAnswer(other.pageStep(), 3)

  def test_set_tracking(self) -> None:
    """What 'setTracking' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setTracking(bool enable)
    one.setTracking(True)
    other.setTracking(False)
    self.assertAnswer(other.hasTracking(), False)

  def test_set_slider_down(self) -> None:
    """What 'setSliderDown' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setSliderDown(bool a0)
    one.setSliderDown(True)
    self.assertAnswer(one.isSliderDown(), True)
    other.setSliderDown(False)

  def test_set_slider_position(self) -> None:
    """What 'setSliderPosition' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setSliderPosition(int a0)
    one.setSliderPosition(2)
    self.assertAnswer(one.sliderPosition(), 2)
    self.assertAnswer(one.value(), 2)
    other.setSliderPosition(3)
    self.assertAnswer(other.sliderPosition(), 3)
    self.assertAnswer(other.value(), 3)

  def test_set_inverted_appearance(self) -> None:
    """What 'setInvertedAppearance' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setInvertedAppearance(bool a0)
    one.setInvertedAppearance(True)
    self.assertAnswer(one.invertedAppearance(), True)
    other.setInvertedAppearance(False)

  def test_set_inverted_controls(self) -> None:
    """What 'setInvertedControls' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setInvertedControls(bool a0)
    one.setInvertedControls(True)
    self.assertAnswer(one.invertedControls(), True)
    other.setInvertedControls(False)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setValue(int a0)
    one.setValue(2)
    self.assertAnswer(one.sliderPosition(), 2)
    self.assertAnswer(one.value(), 2)
    other.setValue(3)
    self.assertAnswer(other.sliderPosition(), 3)
    self.assertAnswer(other.value(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setOrientation(Qt::Orientation a0)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setRange(int min, int max)
    one.setRange(2, 3)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.maximum(), 3)
    self.assertAnswer(one.sliderPosition(), 2)
    self.assertAnswer(one.value(), 2)
    other.setRange(3, 5)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.maximum(), 5)
    self.assertAnswer(other.sliderPosition(), 3)
    self.assertAnswer(other.value(), 3)

  def test_set_repeat_action(self) -> None:
    """What 'setRepeatAction' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::setRepeatAction(SliderAction action, int
    #      thresholdTime, int repeatTime)
    one.setRepeatAction(
        QAbstractSlider.SliderAction.SliderSingleStepAdd, 2, 3)
    self.assertAnswer(
        one.repeatAction(), QAbstractSlider.SliderAction.SliderSingleStepAdd)
    other.setRepeatAction(QAbstractSlider.SliderAction.SliderMove, 3, 5)
    self.assertAnswer(
        other.repeatAction(), QAbstractSlider.SliderAction.SliderMove)
    one.setRepeatAction(QAbstractSlider.SliderAction.SliderSingleStepAdd)
    one.setRepeatAction(QAbstractSlider.SliderAction.SliderSingleStepAdd, 2)

  def test_made(self) -> None:
    """What a new QAbstractSlider answers."""
    #  QAbstractSlider::QAbstractSlider(QWidget *parent)
    parent = QWidget()
    made = QAbstractSlider(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QAbstractSlider(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QAbstractSlider()

  def test_trigger_action(self) -> None:
    """What 'triggerAction' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::triggerAction(SliderAction action)
    one.triggerAction(QAbstractSlider.SliderAction.SliderSingleStepAdd)
    self.assertAnswer(one.sliderPosition(), 1)
    self.assertAnswer(one.value(), 1)
    other.triggerAction(QAbstractSlider.SliderAction.SliderMove)

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::valueChanged(int value)
    self.assertEmits(one.valueChanged, (2,), (2,))
    self.assertEmits(other.valueChanged, (3,), (3,))

  def test_slider_pressed(self) -> None:
    """What 'sliderPressed' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::sliderPressed()
    self.assertEmits(one.sliderPressed, (), ())
    self.assertEmits(other.sliderPressed, (), ())

  def test_slider_moved(self) -> None:
    """What 'sliderMoved' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::sliderMoved(int position)
    self.assertEmits(one.sliderMoved, (2,), (2,))
    self.assertEmits(other.sliderMoved, (3,), (3,))

  def test_slider_released(self) -> None:
    """What 'sliderReleased' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::sliderReleased()
    self.assertEmits(one.sliderReleased, (), ())
    self.assertEmits(other.sliderReleased, (), ())

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::rangeChanged(int min, int max)
    self.assertEmits(one.rangeChanged, (2, 3), (2, 3))
    self.assertEmits(other.rangeChanged, (3, 5), (3, 5))

  def test_action_triggered(self) -> None:
    """What 'actionTriggered' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::actionTriggered(int action)
    self.assertEmits(one.actionTriggered, (2,), (2,))
    self.assertEmits(other.actionTriggered, (3,), (3,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSlider::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_slider_change(self) -> None:
    """What 'sliderChange' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::sliderChange(SliderChange change)
    one.sliderChange(QAbstractSlider.SliderChange.SliderOrientationChange)
    other.sliderChange(QAbstractSlider.SliderChange.SliderValueChange)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::keyPressEvent(QKeyEvent *ev)
    ev = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(ev)
    ev = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(ev)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::wheelEvent(QWheelEvent *e)
    e = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(e)
    self.assertAnswer(one.sliderPosition(), 3)
    self.assertAnswer(one.value(), 3)
    e = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(e)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSlider::changeEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.changeEvent(e)

class TestQAbstractSliderOfQt(TestQAbstractSlider):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
