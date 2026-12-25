"""
TestQVirtualKeyboardInputContext asks each function of
QVirtualKeyboardInputContext what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, QRectF, Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardInputContext
from cutienator.QtVirtualKeyboard import QVirtualKeyboardInputEngine

from tests.charon_test import CharonTest


class TestQVirtualKeyboardInputContext(CharonTest):
  """The functions of QVirtualKeyboardInputContext."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVirtualKeyboardInputContext()
    self.other = QVirtualKeyboardInputContext()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardInputContext::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QVirtualKeyboardInputContext.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardInputContext.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QVirtualKeyboardInputContext.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardInputContext.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVirtualKeyboardInputContext::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_shift_active(self) -> None:
    """What 'isShiftActive' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::isShiftActive() const
    self.assertAnswer(one.isShiftActive(), False)
    self.assertAnswer(other.isShiftActive(), False)

  def test_is_caps_lock_active(self) -> None:
    """What 'isCapsLockActive' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::isCapsLockActive() const
    self.assertAnswer(one.isCapsLockActive(), False)
    self.assertAnswer(other.isCapsLockActive(), False)

  def test_is_uppercase(self) -> None:
    """What 'isUppercase' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::isUppercase() const
    self.assertAnswer(one.isUppercase(), False)
    self.assertAnswer(other.isUppercase(), False)

  def test_anchor_position(self) -> None:
    """What 'anchorPosition' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardInputContext::anchorPosition() const
    self.assertAnswer(one.anchorPosition(), 0)
    self.assertAnswer(other.anchorPosition(), 0)

  def test_cursor_position(self) -> None:
    """What 'cursorPosition' answers."""
    one, other = self.one, self.other
    #  int QVirtualKeyboardInputContext::cursorPosition() const
    self.assertAnswer(one.cursorPosition(), 0)
    self.assertAnswer(other.cursorPosition(), 0)

  def test_input_method_hints(self) -> None:
    """What 'inputMethodHints' answers."""
    one, other = self.one, self.other
    #  Qt::InputMethodHints QVirtualKeyboardInputContext::inputMethodHints()
    #      const
    self.assertAnswer(one.inputMethodHints(), Qt.InputMethodHints.ImhNone)
    self.assertAnswer(other.inputMethodHints(), Qt.InputMethodHints.ImhNone)

  def test_preedit_text(self) -> None:
    """What 'preeditText' answers."""
    one, other = self.one, self.other
    #  QString QVirtualKeyboardInputContext::preeditText() const
    self.assertAnswer(one.preeditText(), '')
    self.assertAnswer(other.preeditText(), '')

  def test_preedit_text_attributes(self) -> None:
    """What 'preeditTextAttributes' answers."""
    one, other = self.one, self.other
    #  QList<QInputMethodEvent::Attribute>
    #      QVirtualKeyboardInputContext::preeditTextAttributes() const
    self.assertEqual(len(one.preeditTextAttributes()), 0)
    self.assertEqual(len(other.preeditTextAttributes()), 0)

  def test_surrounding_text(self) -> None:
    """What 'surroundingText' answers."""
    one, other = self.one, self.other
    #  QString QVirtualKeyboardInputContext::surroundingText() const
    self.assertAnswer(one.surroundingText(), '')
    self.assertAnswer(other.surroundingText(), '')

  def test_selected_text(self) -> None:
    """What 'selectedText' answers."""
    one, other = self.one, self.other
    #  QString QVirtualKeyboardInputContext::selectedText() const
    self.assertAnswer(one.selectedText(), '')
    self.assertAnswer(other.selectedText(), '')

  def test_anchor_rectangle(self) -> None:
    """What 'anchorRectangle' answers."""
    one, other = self.one, self.other
    #  QRectF QVirtualKeyboardInputContext::anchorRectangle() const
    self.assertAnswer(one.anchorRectangle(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.anchorRectangle(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_cursor_rectangle(self) -> None:
    """What 'cursorRectangle' answers."""
    one, other = self.one, self.other
    #  QRectF QVirtualKeyboardInputContext::cursorRectangle() const
    self.assertAnswer(one.cursorRectangle(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.cursorRectangle(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_is_animating(self) -> None:
    """What 'isAnimating' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::isAnimating() const
    self.assertAnswer(one.isAnimating(), False)
    self.assertAnswer(other.isAnimating(), False)

  def test_locale(self) -> None:
    """What 'locale' answers."""
    one, other = self.one, self.other
    #  QString QVirtualKeyboardInputContext::locale() const
    self.assertAnswer(one.locale(), '')
    self.assertAnswer(other.locale(), '')

  def test_input_item(self) -> None:
    """What 'inputItem' answers."""
    one, other = self.one, self.other
    #  QObject *QVirtualKeyboardInputContext::inputItem() const
    self.assertIsNone(one.inputItem())
    self.assertIsNone(other.inputItem())

  def test_input_engine(self) -> None:
    """What 'inputEngine' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardInputEngine
    #      *QVirtualKeyboardInputContext::inputEngine() const
    self.assertIs(type(one.inputEngine()), QVirtualKeyboardInputEngine)
    self.assertIs(type(other.inputEngine()), QVirtualKeyboardInputEngine)

  def test_is_selection_control_visible(self) -> None:
    """What 'isSelectionControlVisible' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::isSelectionControlVisible() const
    self.assertAnswer(one.isSelectionControlVisible(), False)
    self.assertAnswer(other.isSelectionControlVisible(), False)

  def test_anchor_rect_intersects_clip_rect(self) -> None:
    """What 'anchorRectIntersectsClipRect' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::anchorRectIntersectsClipRect()
    #      const
    self.assertAnswer(one.anchorRectIntersectsClipRect(), False)
    self.assertAnswer(other.anchorRectIntersectsClipRect(), False)

  def test_cursor_rect_intersects_clip_rect(self) -> None:
    """What 'cursorRectIntersectsClipRect' answers."""
    one, other = self.one, self.other
    #  bool QVirtualKeyboardInputContext::cursorRectIntersectsClipRect()
    #      const
    self.assertAnswer(one.cursorRectIntersectsClipRect(), False)
    self.assertAnswer(other.cursorRectIntersectsClipRect(), False)

  def test_keyboard_observer(self) -> None:
    """What 'keyboardObserver' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardObserver
    #      *QVirtualKeyboardInputContext::keyboardObserver() const
    self.assertIsNone(one.keyboardObserver())
    self.assertIsNone(other.keyboardObserver())

  def test_set_animating(self) -> None:
    """What 'setAnimating' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::setAnimating(bool isAnimating)
    one.setAnimating(True)
    self.assertAnswer(one.isAnimating(), True)
    other.setAnimating(False)

  def test_set_selection_on_focus_object(self) -> None:
    """What 'setSelectionOnFocusObject' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::setSelectionOnFocusObject(const
    #      QPointF &anchorPos, const QPointF &cursorPos)
    one.setSelectionOnFocusObject(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    other.setSelectionOnFocusObject(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))

  def test_made(self) -> None:
    """What a new QVirtualKeyboardInputContext answers."""
    #  QVirtualKeyboardInputContext::QVirtualKeyboardInputContext(QObject
    #      *parent)
    parent = QObject()
    made = QVirtualKeyboardInputContext(parent)
    parent2 = QObject()
    made = QVirtualKeyboardInputContext(parent2)
    made = QVirtualKeyboardInputContext()

  def test_send_key_click(self) -> None:
    """What 'sendKeyClick' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::sendKeyClick(int key, const QString
    #      &text, int modifiers)
    one.sendKeyClick(2, 'Hello World', 3)
    other.sendKeyClick(3, 'abcdefgh', 5)
    one.sendKeyClick(2, 'Hello World')

  def test_commit(self) -> None:
    """What 'commit' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::commit()
    one.commit()
    other.commit()
    #  void QVirtualKeyboardInputContext::commit(const QString &text, int
    #      replaceFrom, int replaceLength)
    one.commit('Hello World', 2, 3)
    other.commit('abcdefgh', 3, 5)
    one.commit('Hello World')
    one.commit('Hello World', 2)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::clear()
    one.clear()
    other.clear()

  def test_preedit_text_changed(self) -> None:
    """What 'preeditTextChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::preeditTextChanged()
    self.assertEmits(one.preeditTextChanged, (), ())
    self.assertEmits(other.preeditTextChanged, (), ())

  def test_input_method_hints_changed(self) -> None:
    """What 'inputMethodHintsChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::inputMethodHintsChanged()
    self.assertEmits(one.inputMethodHintsChanged, (), ())
    self.assertEmits(other.inputMethodHintsChanged, (), ())

  def test_surrounding_text_changed(self) -> None:
    """What 'surroundingTextChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::surroundingTextChanged()
    self.assertEmits(one.surroundingTextChanged, (), ())
    self.assertEmits(other.surroundingTextChanged, (), ())

  def test_selected_text_changed(self) -> None:
    """What 'selectedTextChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::selectedTextChanged()
    self.assertEmits(one.selectedTextChanged, (), ())
    self.assertEmits(other.selectedTextChanged, (), ())

  def test_anchor_position_changed(self) -> None:
    """What 'anchorPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::anchorPositionChanged()
    self.assertEmits(one.anchorPositionChanged, (), ())
    self.assertEmits(other.anchorPositionChanged, (), ())

  def test_cursor_position_changed(self) -> None:
    """What 'cursorPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::cursorPositionChanged()
    self.assertEmits(one.cursorPositionChanged, (), ())
    self.assertEmits(other.cursorPositionChanged, (), ())

  def test_anchor_rectangle_changed(self) -> None:
    """What 'anchorRectangleChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::anchorRectangleChanged()
    self.assertEmits(one.anchorRectangleChanged, (), ())
    self.assertEmits(other.anchorRectangleChanged, (), ())

  def test_cursor_rectangle_changed(self) -> None:
    """What 'cursorRectangleChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::cursorRectangleChanged()
    self.assertEmits(one.cursorRectangleChanged, (), ())
    self.assertEmits(other.cursorRectangleChanged, (), ())

  def test_shift_active_changed(self) -> None:
    """What 'shiftActiveChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::shiftActiveChanged()
    self.assertEmits(one.shiftActiveChanged, (), ())
    self.assertEmits(other.shiftActiveChanged, (), ())

  def test_caps_lock_active_changed(self) -> None:
    """What 'capsLockActiveChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::capsLockActiveChanged()
    self.assertEmits(one.capsLockActiveChanged, (), ())
    self.assertEmits(other.capsLockActiveChanged, (), ())

  def test_uppercase_changed(self) -> None:
    """What 'uppercaseChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::uppercaseChanged()
    self.assertEmits(one.uppercaseChanged, (), ())
    self.assertEmits(other.uppercaseChanged, (), ())

  def test_animating_changed(self) -> None:
    """What 'animatingChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::animatingChanged()
    self.assertEmits(one.animatingChanged, (), ())
    self.assertEmits(other.animatingChanged, (), ())

  def test_locale_changed(self) -> None:
    """What 'localeChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::localeChanged()
    self.assertEmits(one.localeChanged, (), ())
    self.assertEmits(other.localeChanged, (), ())

  def test_input_item_changed(self) -> None:
    """What 'inputItemChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::inputItemChanged()
    self.assertEmits(one.inputItemChanged, (), ())
    self.assertEmits(other.inputItemChanged, (), ())

  def test_selection_control_visible_changed(self) -> None:
    """What 'selectionControlVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardInputContext::selectionControlVisibleChanged()
    self.assertEmits(one.selectionControlVisibleChanged, (), ())
    self.assertEmits(other.selectionControlVisibleChanged, (), ())

  def test_anchor_rect_intersects_clip_rect_changed(self) -> None:
    """What 'anchorRectIntersectsClipRectChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QVirtualKeyboardInputContext::anchorRectIntersectsClipRectChanged(
    #      )
    self.assertEmits(one.anchorRectIntersectsClipRectChanged, (), ())
    self.assertEmits(other.anchorRectIntersectsClipRectChanged, (), ())

  def test_cursor_rect_intersects_clip_rect_changed(self) -> None:
    """What 'cursorRectIntersectsClipRectChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QVirtualKeyboardInputContext::cursorRectIntersectsClipRectChanged(
    #      )
    self.assertEmits(one.cursorRectIntersectsClipRectChanged, (), ())
    self.assertEmits(other.cursorRectIntersectsClipRectChanged, (), ())
