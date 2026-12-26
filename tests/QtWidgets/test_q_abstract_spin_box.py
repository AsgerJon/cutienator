"""
TestQAbstractSpinBox asks each function of QAbstractSpinBox what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QTimerEvent, QVariant, Qt
from cutienator.QtGui import QCloseEvent, QFocusEvent, QHideEvent, QKeyEvent
from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
from cutienator.QtGui import QShowEvent, QWheelEvent
from cutienator.QtWidgets import QAbstractSpinBox, QApplication, QLineEdit
from cutienator.QtWidgets import QStyleOptionSpinBox, QWidget

from tests.charon_test import CharonTest


class TestQAbstractSpinBox(CharonTest):
  """The functions of QAbstractSpinBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractSpinBox()
    self.other = QAbstractSpinBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractSpinBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractSpinBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractSpinBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractSpinBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractSpinBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractSpinBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_button_symbols(self) -> None:
    """What 'buttonSymbols' answers."""
    one, other = self.one, self.other
    #  ButtonSymbols QAbstractSpinBox::buttonSymbols() const
    self.assertAnswer(
        one.buttonSymbols(), QAbstractSpinBox.ButtonSymbols.UpDownArrows)
    self.assertAnswer(
        other.buttonSymbols(), QAbstractSpinBox.ButtonSymbols.UpDownArrows)

  def test_correction_mode(self) -> None:
    """What 'correctionMode' answers."""
    one, other = self.one, self.other
    #  CorrectionMode QAbstractSpinBox::correctionMode() const
    self.assertAnswer(
        one.correctionMode(),
        QAbstractSpinBox.CorrectionMode.CorrectToPreviousValue)
    self.assertAnswer(
        other.correctionMode(),
        QAbstractSpinBox.CorrectionMode.CorrectToPreviousValue)

  def test_has_acceptable_input(self) -> None:
    """What 'hasAcceptableInput' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::hasAcceptableInput() const
    self.assertAnswer(one.hasAcceptableInput(), True)
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QAbstractSpinBox::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_special_value_text(self) -> None:
    """What 'specialValueText' answers."""
    one, other = self.one, self.other
    #  QString QAbstractSpinBox::specialValueText() const
    self.assertAnswer(one.specialValueText(), '')
    self.assertAnswer(other.specialValueText(), '')

  def test_wrapping(self) -> None:
    """What 'wrapping' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::wrapping() const
    self.assertAnswer(one.wrapping(), False)
    self.assertAnswer(other.wrapping(), False)

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_keyboard_tracking(self) -> None:
    """What 'keyboardTracking' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::keyboardTracking() const
    self.assertAnswer(one.keyboardTracking(), True)
    self.assertAnswer(other.keyboardTracking(), True)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QAbstractSpinBox::alignment() const
    self.assertAnswer(
        one.alignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)
    self.assertAnswer(
        other.alignment(),
        Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)

  def test_has_frame(self) -> None:
    """What 'hasFrame' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::hasFrame() const
    self.assertAnswer(one.hasFrame(), True)
    self.assertAnswer(other.hasFrame(), True)

  def test_is_accelerated(self) -> None:
    """What 'isAccelerated' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::isAccelerated() const
    self.assertAnswer(one.isAccelerated(), False)
    self.assertAnswer(other.isAccelerated(), False)

  def test_is_group_separator_shown(self) -> None:
    """What 'isGroupSeparatorShown' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::isGroupSeparatorShown() const
    self.assertAnswer(one.isGroupSeparatorShown(), False)
    self.assertAnswer(other.isGroupSeparatorShown(), False)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QAbstractSpinBox::inputMethodQuery(Qt::InputMethodQuery a0)
    #      const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_line_edit(self) -> None:
    """What 'lineEdit' answers."""
    one, other = self.one, self.other
    #  QLineEdit *QAbstractSpinBox::lineEdit() const
    self.assertIs(type(one.lineEdit()), QLineEdit)
    self.assertIs(type(other.lineEdit()), QLineEdit)

  def test_step_enabled(self) -> None:
    """What 'stepEnabled' answers."""
    one, other = self.one, self.other
    #  StepEnabled QAbstractSpinBox::stepEnabled() const
    self.assertAnswer(
        one.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)
    self.assertAnswer(
        other.stepEnabled(), QAbstractSpinBox.StepEnabled.StepNone)

  def test_set_button_symbols(self) -> None:
    """What 'setButtonSymbols' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setButtonSymbols(ButtonSymbols bs)
    one.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
    self.assertAnswer(
        one.buttonSymbols(), QAbstractSpinBox.ButtonSymbols.PlusMinus)
    other.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
    self.assertAnswer(
        other.buttonSymbols(), QAbstractSpinBox.ButtonSymbols.NoButtons)

  def test_set_correction_mode(self) -> None:
    """What 'setCorrectionMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setCorrectionMode(CorrectionMode cm)
    one.setCorrectionMode(
        QAbstractSpinBox.CorrectionMode.CorrectToNearestValue)
    self.assertAnswer(
        one.correctionMode(),
        QAbstractSpinBox.CorrectionMode.CorrectToNearestValue)
    other.setCorrectionMode(
        QAbstractSpinBox.CorrectionMode.CorrectToNearestValue)
    self.assertAnswer(
        other.correctionMode(),
        QAbstractSpinBox.CorrectionMode.CorrectToNearestValue)

  def test_set_special_value_text(self) -> None:
    """What 'setSpecialValueText' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setSpecialValueText(const QString &txt)
    one.setSpecialValueText('Hello World')
    self.assertAnswer(one.specialValueText(), 'Hello World')
    other.setSpecialValueText('abcdefgh')
    self.assertAnswer(other.specialValueText(), 'abcdefgh')

  def test_set_wrapping(self) -> None:
    """What 'setWrapping' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setWrapping(bool w)
    one.setWrapping(True)
    self.assertAnswer(one.wrapping(), True)
    other.setWrapping(False)

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setReadOnly(bool r)
    one.setReadOnly(True)
    self.assertAnswer(one.isReadOnly(), True)
    other.setReadOnly(False)

  def test_set_keyboard_tracking(self) -> None:
    """What 'setKeyboardTracking' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setKeyboardTracking(bool kt)
    one.setKeyboardTracking(True)
    other.setKeyboardTracking(False)
    self.assertAnswer(other.keyboardTracking(), False)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setAlignment(Qt::Alignment flag)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_set_frame(self) -> None:
    """What 'setFrame' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setFrame(bool a0)
    one.setFrame(True)
    other.setFrame(False)
    self.assertAnswer(other.hasFrame(), False)

  def test_set_accelerated(self) -> None:
    """What 'setAccelerated' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setAccelerated(bool on)
    one.setAccelerated(True)
    self.assertAnswer(one.isAccelerated(), True)
    other.setAccelerated(False)

  def test_set_group_separator_shown(self) -> None:
    """What 'setGroupSeparatorShown' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setGroupSeparatorShown(bool shown)
    one.setGroupSeparatorShown(True)
    self.assertAnswer(one.isGroupSeparatorShown(), True)
    other.setGroupSeparatorShown(False)

  def test_set_line_edit(self) -> None:
    """What 'setLineEdit' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::setLineEdit(QLineEdit *edit)
    edit = QLineEdit()
    one.setLineEdit(edit)
    edit2 = QLineEdit()
    other.setLineEdit(edit2)

  def test_made(self) -> None:
    """What a new QAbstractSpinBox answers."""
    #  QAbstractSpinBox::QAbstractSpinBox(QWidget *parent)
    parent = QWidget()
    made = QAbstractSpinBox(parent)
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
    made = QAbstractSpinBox(parent2)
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
    made = QAbstractSpinBox()

  def test_interpret_text(self) -> None:
    """What 'interpretText' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::interpretText()
    one.interpretText()
    other.interpretText()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSpinBox::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_step_by(self) -> None:
    """What 'stepBy' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::stepBy(int steps)
    one.stepBy(2)
    other.stepBy(3)

  def test_step_up(self) -> None:
    """What 'stepUp' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::stepUp()
    one.stepUp()
    other.stepUp()

  def test_step_down(self) -> None:
    """What 'stepDown' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::stepDown()
    one.stepDown()
    other.stepDown()

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::selectAll()
    one.selectAll()
    other.selectAll()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::clear()
    one.clear()
    other.clear()

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    self.assertAnswer(one.text(), ' ')
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    self.assertAnswer(one.text(), ' ')
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::closeEvent(QCloseEvent *event)
    event = QCloseEvent()
    one.closeEvent(event)
    event = QCloseEvent()
    other.closeEvent(event)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::hideEvent(QHideEvent *event)
    event = QHideEvent()
    one.hideEvent(event)
    event = QHideEvent()
    other.hideEvent(event)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::initStyleOption(QStyleOptionSpinBox *option)
    #      const
    option = QStyleOptionSpinBox()
    one.initStyleOption(option)
    option = QStyleOptionSpinBox()
    other.initStyleOption(option)

  def test_editing_finished(self) -> None:
    """What 'editingFinished' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::editingFinished()
    self.assertEmits(one.editingFinished, (), ())
    self.assertEmits(other.editingFinished, (), ())

  def test_return_pressed(self) -> None:
    """What 'returnPressed' answers."""
    one, other = self.one, self.other
    #  void QAbstractSpinBox::returnPressed()
    self.assertEmits(one.returnPressed, (), ())
    self.assertEmits(other.returnPressed, (), ())

class TestQAbstractSpinBoxOfQt(TestQAbstractSpinBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
