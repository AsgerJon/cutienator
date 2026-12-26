"""
TestQLineEdit asks each function of QLineEdit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMargins, QMimeData, QPoint, QPointF
from cutienator.QtCore import QRect, QSize, QTimerEvent, QVariant, Qt
from cutienator.QtGui import QAction, QContextMenuEvent, QDragEnterEvent
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QFocusEvent, QIcon, QInputMethodEvent
from cutienator.QtGui import QIntValidator, QKeyEvent, QMouseEvent
from cutienator.QtGui import QPaintEvent, QRegion
from cutienator.QtWidgets import QApplication, QCompleter, QLineEdit, QMenu
from cutienator.QtWidgets import QStyleOptionFrame, QWidget

from tests.charon_test import CharonTest


class TestQLineEdit(CharonTest):
  """The functions of QLineEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLineEdit()
    self.other = QLineEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLineEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLineEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLineEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLineEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(QLineEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLineEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QLineEdit::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_display_text(self) -> None:
    """What 'displayText' answers."""
    one, other = self.one, self.other
    #  QString QLineEdit::displayText() const
    self.assertAnswer(one.displayText(), '')
    self.assertAnswer(other.displayText(), '')

  def test_placeholder_text(self) -> None:
    """What 'placeholderText' answers."""
    one, other = self.one, self.other
    #  QString QLineEdit::placeholderText() const
    self.assertAnswer(one.placeholderText(), '')
    self.assertAnswer(other.placeholderText(), '')

  def test_max_length(self) -> None:
    """What 'maxLength' answers."""
    one, other = self.one, self.other
    #  int QLineEdit::maxLength() const
    self.assertAnswer(one.maxLength(), 32767)
    self.assertAnswer(other.maxLength(), 32767)

  def test_has_frame(self) -> None:
    """What 'hasFrame' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::hasFrame() const
    self.assertAnswer(one.hasFrame(), True)
    self.assertAnswer(other.hasFrame(), True)

  def test_is_clear_button_enabled(self) -> None:
    """What 'isClearButtonEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::isClearButtonEnabled() const
    self.assertAnswer(one.isClearButtonEnabled(), False)
    self.assertAnswer(other.isClearButtonEnabled(), False)

  def test_echo_mode(self) -> None:
    """What 'echoMode' answers."""
    one, other = self.one, self.other
    #  EchoMode QLineEdit::echoMode() const
    self.assertAnswer(one.echoMode(), QLineEdit.EchoMode.Normal)
    self.assertAnswer(other.echoMode(), QLineEdit.EchoMode.Normal)

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_validator(self) -> None:
    """What 'validator' answers."""
    one, other = self.one, self.other
    #  const QValidator *QLineEdit::validator() const
    self.assertIsNone(one.validator())
    self.assertIsNone(other.validator())

  def test_completer(self) -> None:
    """What 'completer' answers."""
    one, other = self.one, self.other
    #  QCompleter *QLineEdit::completer() const
    self.assertIsNone(one.completer())
    self.assertIsNone(other.completer())

  def test_cursor_position(self) -> None:
    """What 'cursorPosition' answers."""
    one, other = self.one, self.other
    #  int QLineEdit::cursorPosition() const
    self.assertAnswer(one.cursorPosition(), 0)
    self.assertAnswer(other.cursorPosition(), 0)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QLineEdit::alignment() const
    self.assertAnswer(
        one.alignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)
    self.assertAnswer(
        other.alignment(),
        Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)

  def test_is_modified(self) -> None:
    """What 'isModified' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::isModified() const
    self.assertAnswer(one.isModified(), False)
    self.assertAnswer(other.isModified(), False)

  def test_has_selected_text(self) -> None:
    """What 'hasSelectedText' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::hasSelectedText() const
    self.assertAnswer(one.hasSelectedText(), False)
    self.assertAnswer(other.hasSelectedText(), False)

  def test_selected_text(self) -> None:
    """What 'selectedText' answers."""
    one, other = self.one, self.other
    #  QString QLineEdit::selectedText() const
    self.assertAnswer(one.selectedText(), '')
    self.assertAnswer(other.selectedText(), '')

  def test_selection_start(self) -> None:
    """What 'selectionStart' answers."""
    one, other = self.one, self.other
    #  int QLineEdit::selectionStart() const
    self.assertAnswer(one.selectionStart(), -1)
    self.assertAnswer(other.selectionStart(), -1)

  def test_selection_end(self) -> None:
    """What 'selectionEnd' answers."""
    one, other = self.one, self.other
    #  int QLineEdit::selectionEnd() const
    self.assertAnswer(one.selectionEnd(), -1)
    self.assertAnswer(other.selectionEnd(), -1)

  def test_selection_length(self) -> None:
    """What 'selectionLength' answers."""
    one, other = self.one, self.other
    #  int QLineEdit::selectionLength() const
    self.assertAnswer(one.selectionLength(), 0)
    self.assertAnswer(other.selectionLength(), 0)

  def test_is_undo_available(self) -> None:
    """What 'isUndoAvailable' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::isUndoAvailable() const
    self.assertAnswer(one.isUndoAvailable(), False)
    self.assertAnswer(other.isUndoAvailable(), False)

  def test_is_redo_available(self) -> None:
    """What 'isRedoAvailable' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::isRedoAvailable() const
    self.assertAnswer(one.isRedoAvailable(), False)
    self.assertAnswer(other.isRedoAvailable(), False)

  def test_drag_enabled(self) -> None:
    """What 'dragEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::dragEnabled() const
    self.assertAnswer(one.dragEnabled(), False)
    self.assertAnswer(other.dragEnabled(), False)

  def test_cursor_move_style(self) -> None:
    """What 'cursorMoveStyle' answers."""
    one, other = self.one, self.other
    #  Qt::CursorMoveStyle QLineEdit::cursorMoveStyle() const
    self.assertAnswer(
        one.cursorMoveStyle(), Qt.CursorMoveStyle.LogicalMoveStyle)
    self.assertAnswer(
        other.cursorMoveStyle(), Qt.CursorMoveStyle.LogicalMoveStyle)

  def test_input_mask(self) -> None:
    """What 'inputMask' answers."""
    one, other = self.one, self.other
    #  QString QLineEdit::inputMask() const
    self.assertAnswer(one.inputMask(), '')
    self.assertAnswer(other.inputMask(), '')

  def test_has_acceptable_input(self) -> None:
    """What 'hasAcceptableInput' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::hasAcceptableInput() const
    self.assertAnswer(one.hasAcceptableInput(), True)
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_text_margins(self) -> None:
    """What 'textMargins' answers."""
    one, other = self.one, self.other
    #  QMargins QLineEdit::textMargins() const
    self.assertAnswer(one.textMargins(), QMargins(0, 0, 0, 0))
    self.assertAnswer(other.textMargins(), QMargins(0, 0, 0, 0))

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QLineEdit::inputMethodQuery(Qt::InputMethodQuery a0) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())
    #  QVariant QLineEdit::inputMethodQuery(Qt::InputMethodQuery property,
    #      QVariant argument) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled, QVariant(5)),
        QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(
            Qt.InputMethodQuery.ImQueryAll, QVariant('12')),
        QVariant())

  def test_set_placeholder_text(self) -> None:
    """What 'setPlaceholderText' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setPlaceholderText(const QString &a0)
    one.setPlaceholderText('Hello World')
    self.assertAnswer(one.placeholderText(), 'Hello World')
    other.setPlaceholderText('abcdefgh')
    self.assertAnswer(other.placeholderText(), 'abcdefgh')

  def test_set_max_length(self) -> None:
    """What 'setMaxLength' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setMaxLength(int a0)
    one.setMaxLength(2)
    self.assertAnswer(one.maxLength(), 2)
    other.setMaxLength(3)
    self.assertAnswer(other.maxLength(), 3)

  def test_set_frame(self) -> None:
    """What 'setFrame' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setFrame(bool a0)
    one.setFrame(True)
    other.setFrame(False)
    self.assertAnswer(other.hasFrame(), False)
    self.assertAnswer(other.cursorRect(), QRect(-3, 0, 9, 13))

  def test_set_clear_button_enabled(self) -> None:
    """What 'setClearButtonEnabled' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setClearButtonEnabled(bool enable)
    one.setClearButtonEnabled(True)
    self.assertAnswer(one.isClearButtonEnabled(), True)
    self.assertEqual(len(one.children()), 3)
    other.setClearButtonEnabled(False)

  def test_set_echo_mode(self) -> None:
    """What 'setEchoMode' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setEchoMode(EchoMode a0)
    one.setEchoMode(QLineEdit.EchoMode.NoEcho)
    self.assertAnswer(one.echoMode(), QLineEdit.EchoMode.NoEcho)
    self.assertAnswer(
        one.inputMethodHints(),
        Qt.InputMethodHints.ImhHiddenText |
        Qt.InputMethodHints.ImhSensitiveData |
        Qt.InputMethodHints.ImhNoAutoUppercase |
        Qt.InputMethodHints.ImhNoPredictiveText)
    other.setEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)
    self.assertAnswer(
        other.echoMode(), QLineEdit.EchoMode.PasswordEchoOnEdit)
    self.assertAnswer(
        other.inputMethodHints(),
        Qt.InputMethodHints.ImhSensitiveData |
        Qt.InputMethodHints.ImhNoAutoUppercase |
        Qt.InputMethodHints.ImhNoPredictiveText)

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setReadOnly(bool a0)
    one.setReadOnly(True)
    self.assertAnswer(one.isReadOnly(), True)
    other.setReadOnly(False)

  def test_set_validator(self) -> None:
    """What 'setValidator' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setValidator(const QValidator *a0)
    a0 = QIntValidator(2, 40)
    one.setValidator(a0)
    self.assertAnswer(one.hasAcceptableInput(), False)
    a02 = QIntValidator(-3, 7)
    other.setValidator(a02)
    self.assertAnswer(other.hasAcceptableInput(), False)

  def test_set_completer(self) -> None:
    """What 'setCompleter' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setCompleter(QCompleter *completer)
    completer = QCompleter()
    one.setCompleter(completer)
    completer2 = QCompleter()
    other.setCompleter(completer2)

  def test_set_cursor_position(self) -> None:
    """What 'setCursorPosition' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setCursorPosition(int a0)
    one.setCursorPosition(2)
    other.setCursorPosition(3)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setAlignment(Qt::Alignment flag)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_set_modified(self) -> None:
    """What 'setModified' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setModified(bool a0)
    one.setModified(True)
    self.assertAnswer(one.isModified(), True)
    other.setModified(False)

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setSelection(int a0, int a1)
    one.setSelection(2, 3)
    other.setSelection(3, 5)

  def test_set_drag_enabled(self) -> None:
    """What 'setDragEnabled' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setDragEnabled(bool b)
    one.setDragEnabled(True)
    self.assertAnswer(one.dragEnabled(), True)
    other.setDragEnabled(False)

  def test_set_cursor_move_style(self) -> None:
    """What 'setCursorMoveStyle' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setCursorMoveStyle(Qt::CursorMoveStyle style)
    one.setCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
    self.assertAnswer(
        one.cursorMoveStyle(), Qt.CursorMoveStyle.VisualMoveStyle)
    other.setCursorMoveStyle(Qt.CursorMoveStyle.VisualMoveStyle)
    self.assertAnswer(
        other.cursorMoveStyle(), Qt.CursorMoveStyle.VisualMoveStyle)

  def test_set_input_mask(self) -> None:
    """What 'setInputMask' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setInputMask(const QString &inputMask)
    one.setInputMask('Hello World')
    self.assertAnswer(one.text(), 'ello Worl')
    self.assertAnswer(one.displayText(), ' ello Worl ')
    self.assertAnswer(one.maxLength(), 11)
    self.assertAnswer(one.inputMask(), 'Hello World')
    self.assertAnswer(one.hasAcceptableInput(), False)
    other.setInputMask('abcdefgh')
    self.assertAnswer(other.text(), 'cefg')
    self.assertAnswer(other.displayText(), '  c efg ')
    self.assertAnswer(other.maxLength(), 8)
    self.assertAnswer(other.inputMask(), 'abcdefgh')

  def test_set_text_margins(self) -> None:
    """What 'setTextMargins' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setTextMargins(int left, int top, int right, int
    #      bottom)
    one.setTextMargins(2, 3, 5, 7)
    self.assertAnswer(one.textMargins(), QMargins(2, 3, 5, 7))
    other.setTextMargins(3, 5, 7, 2)
    self.assertAnswer(other.textMargins(), QMargins(3, 5, 7, 2))
    #  void QLineEdit::setTextMargins(const QMargins &margins)
    one.setTextMargins(QMargins(1, 2, 3, 4))
    self.assertAnswer(one.textMargins(), QMargins(1, 2, 3, 4))
    other.setTextMargins(QMargins(9, 7, 5, 6))
    self.assertAnswer(other.textMargins(), QMargins(9, 7, 5, 6))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::setText(const QString &a0)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.displayText(), 'Hello World')
    self.assertAnswer(one.cursorPosition(), 11)
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.displayText(), 'abcdefgh')
    self.assertAnswer(other.cursorPosition(), 8)

  def test_made(self) -> None:
    """What a new QLineEdit answers."""
    #  QLineEdit::QLineEdit(QWidget *parent)
    parent = QWidget()
    made = QLineEdit(parent)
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
    made = QLineEdit(parent2)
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
    made = QLineEdit()
    #  QLineEdit::QLineEdit(const QString &a0, QWidget *parent)
    parent3 = QWidget()
    made = QLineEdit('Hello World', parent3)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.displayText(), 'Hello World')
    self.assertAnswer(made.cursorPosition(), 11)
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
    made = QLineEdit('abcdefgh', parent4)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.displayText(), 'abcdefgh')
    self.assertAnswer(made.cursorPosition(), 8)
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
    made = QLineEdit('Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.displayText(), 'Hello World')
    self.assertAnswer(made.cursorPosition(), 11)

  def test_cursor_position_at(self) -> None:
    """What 'cursorPositionAt' answers."""
    one, other = self.one, self.other
    #  int QLineEdit::cursorPositionAt(const QPoint &pos)
    self.assertAnswer(one.cursorPositionAt(QPoint(3, -4)), 0)
    self.assertAnswer(other.cursorPositionAt(QPoint(-7, 5)), 0)

  def test_cursor_forward(self) -> None:
    """What 'cursorForward' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::cursorForward(bool mark, int steps)
    one.cursorForward(True, 2)
    other.cursorForward(False, 3)
    one.cursorForward(True)

  def test_cursor_backward(self) -> None:
    """What 'cursorBackward' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::cursorBackward(bool mark, int steps)
    one.cursorBackward(True, 2)
    other.cursorBackward(False, 3)
    one.cursorBackward(True)

  def test_cursor_word_forward(self) -> None:
    """What 'cursorWordForward' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::cursorWordForward(bool mark)
    one.cursorWordForward(True)
    other.cursorWordForward(False)

  def test_cursor_word_backward(self) -> None:
    """What 'cursorWordBackward' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::cursorWordBackward(bool mark)
    one.cursorWordBackward(True)
    other.cursorWordBackward(False)

  def test_backspace(self) -> None:
    """What 'backspace' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::backspace()
    one.backspace()
    other.backspace()

  def test_del(self) -> None:
    """What 'del_' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::del()
    one.del_()
    other.del_()

  def test_home(self) -> None:
    """What 'home' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::home(bool mark)
    one.home(True)
    other.home(False)

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::end(bool mark)
    one.end(True)
    other.end(False)

  def test_add_action(self) -> None:
    """What 'addAction' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::addAction(QAction *action, ActionPosition position)
    action = QAction('Hello World')
    one.addAction(action, QLineEdit.ActionPosition.TrailingPosition)
    self.assertAnswer(one.childrenRect(), QRect(614, 231, 22, 18))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(614, 231, 22, 18)))
    self.assertEqual(len(one.actions()), 1)
    self.assertEqual(len(one.children()), 2)
    action2 = QAction('abcdefgh')
    other.addAction(action2, QLineEdit.ActionPosition.TrailingPosition)
    self.assertAnswer(other.childrenRect(), QRect(614, 231, 22, 18))
    self.assertAnswer(
        other.childrenRegion(), QRegion(QRect(614, 231, 22, 18)))
    self.assertEqual(len(other.actions()), 1)
    self.assertEqual(len(other.children()), 2)
    #  QAction *QLineEdit::addAction(const QIcon &icon, ActionPosition
    #      position)
    self.assertIs(
        type(
            one.addAction(
                QIcon(), QLineEdit.ActionPosition.TrailingPosition)),
        QAction)
    self.assertAnswer(one.childrenRect(), QRect(588, 231, 48, 18))
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 4)
    self.assertIs(
        type(
            other.addAction(
                QIcon(), QLineEdit.ActionPosition.TrailingPosition)),
        QAction)
    self.assertAnswer(other.childrenRect(), QRect(588, 231, 48, 18))
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 4)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::clear()
    one.clear()
    other.clear()

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::selectAll()
    one.selectAll()
    other.selectAll()

  def test_undo(self) -> None:
    """What 'undo' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::undo()
    one.undo()
    other.undo()

  def test_redo(self) -> None:
    """What 'redo' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::redo()
    one.redo()
    other.redo()

  def test_cut(self) -> None:
    """What 'cut' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::cut()
    one.cut()
    other.cut()

  def test_copy(self) -> None:
    """What 'copy' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::copy() const
    one.copy()
    other.copy()

  def test_paste(self) -> None:
    """What 'paste' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::paste()
    one.paste()
    other.paste()

  def test_deselect(self) -> None:
    """What 'deselect' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::deselect()
    one.deselect()
    other.deselect()

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::insert(const QString &a0)
    one.insert('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.displayText(), 'Hello World')
    self.assertAnswer(one.cursorPosition(), 11)
    self.assertAnswer(one.isModified(), True)
    self.assertAnswer(one.isUndoAvailable(), True)
    other.insert('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.displayText(), 'abcdefgh')
    self.assertAnswer(other.cursorPosition(), 8)
    self.assertAnswer(other.isModified(), True)
    self.assertAnswer(other.isUndoAvailable(), True)

  def test_create_standard_context_menu(self) -> None:
    """What 'createStandardContextMenu' answers."""
    one, other = self.one, self.other
    #  QMenu *QLineEdit::createStandardContextMenu()
    self.assertIs(type(one.createStandardContextMenu()), QMenu)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.createStandardContextMenu()), QMenu)
    self.assertEqual(len(other.children()), 2)

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::textChanged(const QString &a0)
    self.assertEmits(one.textChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textChanged, ('abcdefgh',), ('abcdefgh',))

  def test_text_edited(self) -> None:
    """What 'textEdited' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::textEdited(const QString &a0)
    self.assertEmits(one.textEdited, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textEdited, ('abcdefgh',), ('abcdefgh',))

  def test_cursor_position_changed(self) -> None:
    """What 'cursorPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::cursorPositionChanged(int a0, int a1)
    self.assertEmits(one.cursorPositionChanged, (2, 3), (2, 3))
    self.assertEmits(other.cursorPositionChanged, (3, 5), (3, 5))

  def test_return_pressed(self) -> None:
    """What 'returnPressed' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::returnPressed()
    self.assertEmits(one.returnPressed, (), ())
    self.assertEmits(other.returnPressed, (), ())

  def test_editing_finished(self) -> None:
    """What 'editingFinished' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::editingFinished()
    self.assertEmits(one.editingFinished, (), ())
    self.assertEmits(other.editingFinished, (), ())

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_input_rejected(self) -> None:
    """What 'inputRejected' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::inputRejected()
    self.assertEmits(one.inputRejected, (), ())
    self.assertEmits(other.inputRejected, (), ())

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::mousePressEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(a0)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::mouseMoveEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(a0)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::mouseReleaseEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(a0)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::mouseDoubleClickEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(a0)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    self.assertAnswer(one.text(), ' ')
    self.assertAnswer(one.displayText(), ' ')
    self.assertAnswer(one.cursorPosition(), 1)
    self.assertAnswer(one.isModified(), True)
    self.assertAnswer(one.isUndoAvailable(), True)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)
    self.assertAnswer(other.text(), 'A')
    self.assertAnswer(other.displayText(), 'A')
    self.assertAnswer(other.cursorPosition(), 1)
    self.assertAnswer(other.isModified(), True)
    self.assertAnswer(other.isUndoAvailable(), True)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::keyReleaseEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(a0)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::focusInEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(a0)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::focusOutEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(a0)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::dragEnterEvent(QDragEnterEvent *a0)
    a0 = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragEnterEvent(a0)
    a0 = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragEnterEvent(a0)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::dragMoveEvent(QDragMoveEvent *e)
    e = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(e)
    e = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(e)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::dragLeaveEvent(QDragLeaveEvent *e)
    e = QDragLeaveEvent()
    one.dragLeaveEvent(e)
    e = QDragLeaveEvent()
    other.dragLeaveEvent(e)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::dropEvent(QDropEvent *a0)
    a0 = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(a0)
    a0 = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::contextMenuEvent(QContextMenuEvent *a0)
    a0 = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(a0)
    self.assertEqual(len(one.children()), 2)
    a0 = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(a0)
    self.assertEqual(len(other.children()), 2)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::inputMethodEvent(QInputMethodEvent *a0)
    a0 = QInputMethodEvent()
    one.inputMethodEvent(a0)
    a0 = QInputMethodEvent()
    other.inputMethodEvent(a0)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::initStyleOption(QStyleOptionFrame *option) const
    option = QStyleOptionFrame()
    one.initStyleOption(option)
    option = QStyleOptionFrame()
    other.initStyleOption(option)

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QLineEdit::timerEvent(QTimerEvent *a0)
    a0 = QTimerEvent(3)
    one.timerEvent(a0)
    a0 = QTimerEvent(5)
    other.timerEvent(a0)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QLineEdit::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

class TestQLineEditOfQt(TestQLineEdit):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
