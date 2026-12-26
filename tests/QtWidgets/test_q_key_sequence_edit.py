"""
TestQKeySequenceEdit asks each function of QKeySequenceEdit what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QKeyCombination, QList, QRect, QSize
from cutienator.QtCore import QTimerEvent, Qt
from cutienator.QtGui import QFocusEvent, QKeyEvent, QKeySequence
from cutienator.QtWidgets import QApplication, QKeySequenceEdit, QWidget

from tests.charon_test import CharonTest


class TestQKeySequenceEdit(CharonTest):
  """The functions of QKeySequenceEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeySequenceEdit()
    self.other = QKeySequenceEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QKeySequenceEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QKeySequenceEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QKeySequenceEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QKeySequenceEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QKeySequenceEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QKeySequenceEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_key_sequence(self) -> None:
    """What 'keySequence' answers."""
    one, other = self.one, self.other
    #  QKeySequence QKeySequenceEdit::keySequence() const
    self.assertAnswer(one.keySequence(), QKeySequence())
    self.assertAnswer(other.keySequence(), QKeySequence())

  def test_maximum_sequence_length(self) -> None:
    """What 'maximumSequenceLength' answers."""
    one, other = self.one, self.other
    #  qsizetype QKeySequenceEdit::maximumSequenceLength() const
    self.assertAnswer(one.maximumSequenceLength(), 4)
    self.assertAnswer(other.maximumSequenceLength(), 4)

  def test_is_clear_button_enabled(self) -> None:
    """What 'isClearButtonEnabled' answers."""
    one, other = self.one, self.other
    #  bool QKeySequenceEdit::isClearButtonEnabled() const
    self.assertAnswer(one.isClearButtonEnabled(), False)
    self.assertAnswer(other.isClearButtonEnabled(), False)

  def test_finishing_key_combinations(self) -> None:
    """What 'finishingKeyCombinations' answers."""
    one, other = self.one, self.other
    #  QList<QKeyCombination> QKeySequenceEdit::finishingKeyCombinations()
    #      const
    self.assertAnswer(
        one.finishingKeyCombinations(),
        QList[QKeyCombination](
            [
                QKeyCombination.fromCombined(16777217),
                QKeyCombination.fromCombined(16777218)]))
    self.assertAnswer(
        other.finishingKeyCombinations(),
        QList[QKeyCombination](
            [
                QKeyCombination.fromCombined(16777217),
                QKeyCombination.fromCombined(16777218)]))

  def test_set_clear_button_enabled(self) -> None:
    """What 'setClearButtonEnabled' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::setClearButtonEnabled(bool enable)
    one.setClearButtonEnabled(True)
    self.assertAnswer(one.isClearButtonEnabled(), True)
    other.setClearButtonEnabled(False)

  def test_set_finishing_key_combinations(self) -> None:
    """What 'setFinishingKeyCombinations' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::setFinishingKeyCombinations(const
    #      QList<QKeyCombination> &finishingKeyCombinations)
    one.setFinishingKeyCombinations(
        QList[QKeyCombination](
            [
                QKeyCombination(
                    Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
                QKeyCombination(
                    Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5),
                QKeyCombination(
                    Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)]))
    self.assertAnswer(
        one.finishingKeyCombinations(),
        QList[QKeyCombination](
            [
                QKeyCombination.fromCombined(67108929),
                QKeyCombination.fromCombined(50331700),
                QKeyCombination.fromCombined(67108929)]))
    other.setFinishingKeyCombinations(
        QList[QKeyCombination](
            [
                QKeyCombination(
                    Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5),
                QKeyCombination(
                    Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
                QKeyCombination(
                    Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5)]))
    self.assertAnswer(
        other.finishingKeyCombinations(),
        QList[QKeyCombination](
            [
                QKeyCombination.fromCombined(50331700),
                QKeyCombination.fromCombined(67108929),
                QKeyCombination.fromCombined(50331700)]))

  def test_set_key_sequence(self) -> None:
    """What 'setKeySequence' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::setKeySequence(const QKeySequence &keySequence)
    one.setKeySequence(QKeySequence('Ctrl+A'))
    self.assertAnswer(one.keySequence(), QKeySequence('Ctrl+A'))
    other.setKeySequence(QKeySequence('Alt+F4'))
    self.assertAnswer(other.keySequence(), QKeySequence('Alt+F4'))

  def test_set_maximum_sequence_length(self) -> None:
    """What 'setMaximumSequenceLength' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::setMaximumSequenceLength(qsizetype count)
    one.setMaximumSequenceLength(2)
    self.assertAnswer(one.maximumSequenceLength(), 2)
    other.setMaximumSequenceLength(3)
    self.assertAnswer(other.maximumSequenceLength(), 3)

  def test_made(self) -> None:
    """What a new QKeySequenceEdit answers."""
    #  QKeySequenceEdit::QKeySequenceEdit(QWidget *parent)
    parent = QWidget()
    made = QKeySequenceEdit(parent)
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
    made = QKeySequenceEdit(parent2)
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
    made = QKeySequenceEdit()
    #  QKeySequenceEdit::QKeySequenceEdit(const QKeySequence &keySequence,
    #      QWidget *parent)
    parent3 = QWidget()
    made = QKeySequenceEdit(QKeySequence('Ctrl+A'), parent3)
    self.assertAnswer(made.keySequence(), QKeySequence('Ctrl+A'))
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
    parent4 = QWidget()
    made = QKeySequenceEdit(QKeySequence('Alt+F4'), parent4)
    self.assertAnswer(made.keySequence(), QKeySequence('Alt+F4'))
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
    made = QKeySequenceEdit(QKeySequence('Ctrl+A'))
    self.assertAnswer(made.keySequence(), QKeySequence('Ctrl+A'))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::clear()
    one.clear()
    other.clear()

  def test_editing_finished(self) -> None:
    """What 'editingFinished' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::editingFinished()
    self.assertEmits(one.editingFinished, (), ())
    self.assertEmits(other.editingFinished, (), ())

  def test_key_sequence_changed(self) -> None:
    """What 'keySequenceChanged' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::keySequenceChanged(const QKeySequence
    #      &keySequence)
    self.assertEmits(
        one.keySequenceChanged,
        (QKeySequence('Ctrl+A'),),
        (QKeySequence('Ctrl+A'),))
    self.assertEmits(
        other.keySequenceChanged,
        (QKeySequence('Alt+F4'),),
        (QKeySequence('Alt+F4'),))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QKeySequenceEdit::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    self.assertAnswer(one.keySequence(), QKeySequence('Space'))
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)
    self.assertAnswer(other.keySequence(), QKeySequence('Shift+A'))

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::keyReleaseEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(a0)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QKeySequenceEdit::focusOutEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(a0)

class TestQKeySequenceEditOfQt(TestQKeySequenceEdit):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
