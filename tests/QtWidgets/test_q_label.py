"""
TestQLabel asks each function of QLabel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QPoint, QPointF, QRect
from cutienator.QtCore import QSize, Qt
from cutienator.QtGui import QContextMenuEvent, QFocusEvent, QImage
from cutienator.QtGui import QKeyEvent, QMouseEvent, QPaintEvent, QPicture
from cutienator.QtGui import QPixmap
from cutienator.QtWidgets import QApplication, QLabel, QWidget

from tests.charon_test import CharonTest


class TestQLabel(CharonTest):
  """The functions of QLabel."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLabel()
    self.other = QLabel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLabel::tr(const char *s, const char *c, int n)
    self.assertAnswer(QLabel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLabel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLabel.tr('Hello World'), 'Hello World')
    self.assertAnswer(QLabel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLabel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QLabel::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_pixmap(self) -> None:
    """What 'pixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QLabel::pixmap(Qt::ReturnByValueConstant a0) const
    given = one.pixmap(Qt.ReturnByValueConstant(3))
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(Qt.ReturnByValueConstant(5))
    self.assertIs(type(given), QPixmap)
    #  QPixmap QLabel::pixmap() const
    given = one.pixmap()
    self.assertIs(type(given), QPixmap)
    given = other.pixmap()
    self.assertIs(type(given), QPixmap)

  def test_picture(self) -> None:
    """What 'picture' answers."""
    one, other = self.one, self.other
    #  QPicture QLabel::picture(Qt::ReturnByValueConstant a0) const
    given = one.picture(Qt.ReturnByValueConstant(3))
    self.assertIs(type(given), QPicture)
    given = other.picture(Qt.ReturnByValueConstant(5))
    self.assertIs(type(given), QPicture)
    #  QPicture QLabel::picture() const
    given = one.picture()
    self.assertIs(type(given), QPicture)
    given = other.picture()
    self.assertIs(type(given), QPicture)

  def test_movie(self) -> None:
    """What 'movie' answers."""
    one, other = self.one, self.other
    #  QMovie *QLabel::movie() const
    self.assertIsNone(one.movie())
    self.assertIsNone(other.movie())

  def test_text_format(self) -> None:
    """What 'textFormat' answers."""
    one, other = self.one, self.other
    #  Qt::TextFormat QLabel::textFormat() const
    self.assertAnswer(one.textFormat(), Qt.TextFormat.AutoText)
    self.assertAnswer(other.textFormat(), Qt.TextFormat.AutoText)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QLabel::alignment() const
    self.assertAnswer(
        one.alignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)
    self.assertAnswer(
        other.alignment(),
        Qt.Alignment.AlignLeft | Qt.Alignment.AlignVCenter)

  def test_word_wrap(self) -> None:
    """What 'wordWrap' answers."""
    one, other = self.one, self.other
    #  bool QLabel::wordWrap() const
    self.assertAnswer(one.wordWrap(), False)
    self.assertAnswer(other.wordWrap(), False)

  def test_indent(self) -> None:
    """What 'indent' answers."""
    one, other = self.one, self.other
    #  int QLabel::indent() const
    self.assertAnswer(one.indent(), -1)
    self.assertAnswer(other.indent(), -1)

  def test_margin(self) -> None:
    """What 'margin' answers."""
    one, other = self.one, self.other
    #  int QLabel::margin() const
    self.assertAnswer(one.margin(), 0)
    self.assertAnswer(other.margin(), 0)

  def test_has_scaled_contents(self) -> None:
    """What 'hasScaledContents' answers."""
    one, other = self.one, self.other
    #  bool QLabel::hasScaledContents() const
    self.assertAnswer(one.hasScaledContents(), False)
    self.assertAnswer(other.hasScaledContents(), False)

  def test_buddy(self) -> None:
    """What 'buddy' answers."""
    one, other = self.one, self.other
    #  QWidget *QLabel::buddy() const
    self.assertIsNone(one.buddy())
    self.assertIsNone(other.buddy())

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QLabel::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_open_external_links(self) -> None:
    """What 'openExternalLinks' answers."""
    one, other = self.one, self.other
    #  bool QLabel::openExternalLinks() const
    self.assertAnswer(one.openExternalLinks(), False)
    self.assertAnswer(other.openExternalLinks(), False)

  def test_text_interaction_flags(self) -> None:
    """What 'textInteractionFlags' answers."""
    one, other = self.one, self.other
    #  Qt::TextInteractionFlags QLabel::textInteractionFlags() const
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.LinksAccessibleByMouse)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.LinksAccessibleByMouse)

  def test_has_selected_text(self) -> None:
    """What 'hasSelectedText' answers."""
    one, other = self.one, self.other
    #  bool QLabel::hasSelectedText() const
    self.assertAnswer(one.hasSelectedText(), False)
    self.assertAnswer(other.hasSelectedText(), False)

  def test_selected_text(self) -> None:
    """What 'selectedText' answers."""
    one, other = self.one, self.other
    #  QString QLabel::selectedText() const
    self.assertAnswer(one.selectedText(), '')
    self.assertAnswer(other.selectedText(), '')

  def test_selection_start(self) -> None:
    """What 'selectionStart' answers."""
    one, other = self.one, self.other
    #  int QLabel::selectionStart() const
    self.assertAnswer(one.selectionStart(), -1)
    self.assertAnswer(other.selectionStart(), -1)

  def test_set_text_format(self) -> None:
    """What 'setTextFormat' answers."""
    one, other = self.one, self.other
    #  void QLabel::setTextFormat(Qt::TextFormat a0)
    one.setTextFormat(Qt.TextFormat.RichText)
    self.assertAnswer(one.textFormat(), Qt.TextFormat.RichText)
    other.setTextFormat(Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.textFormat(), Qt.TextFormat.MarkdownText)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QLabel::setAlignment(Qt::Alignment a0)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_set_word_wrap(self) -> None:
    """What 'setWordWrap' answers."""
    one, other = self.one, self.other
    #  void QLabel::setWordWrap(bool on)
    one.setWordWrap(True)
    self.assertAnswer(one.wordWrap(), True)
    other.setWordWrap(False)

  def test_set_indent(self) -> None:
    """What 'setIndent' answers."""
    one, other = self.one, self.other
    #  void QLabel::setIndent(int a0)
    one.setIndent(2)
    self.assertAnswer(one.indent(), 2)
    other.setIndent(3)
    self.assertAnswer(other.indent(), 3)

  def test_set_margin(self) -> None:
    """What 'setMargin' answers."""
    one, other = self.one, self.other
    #  void QLabel::setMargin(int a0)
    one.setMargin(2)
    self.assertAnswer(one.margin(), 2)
    other.setMargin(3)
    self.assertAnswer(other.margin(), 3)

  def test_set_scaled_contents(self) -> None:
    """What 'setScaledContents' answers."""
    one, other = self.one, self.other
    #  void QLabel::setScaledContents(bool a0)
    one.setScaledContents(True)
    self.assertAnswer(one.hasScaledContents(), True)
    other.setScaledContents(False)

  def test_set_buddy(self) -> None:
    """What 'setBuddy' answers."""
    one, other = self.one, self.other
    #  void QLabel::setBuddy(QWidget *a0)
    a0 = QWidget()
    one.setBuddy(a0)
    a02 = QWidget()
    other.setBuddy(a02)

  def test_set_open_external_links(self) -> None:
    """What 'setOpenExternalLinks' answers."""
    one, other = self.one, self.other
    #  void QLabel::setOpenExternalLinks(bool open)
    one.setOpenExternalLinks(True)
    self.assertAnswer(one.openExternalLinks(), True)
    other.setOpenExternalLinks(False)

  def test_set_text_interaction_flags(self) -> None:
    """What 'setTextInteractionFlags' answers."""
    one, other = self.one, self.other
    #  void QLabel::setTextInteractionFlags(Qt::TextInteractionFlags flags)
    one.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextSelectableByMouse)
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextSelectableByMouse)
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.ClickFocus)
    other.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextBrowserInteraction)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.TextBrowserInteraction)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.StrongFocus)

  def test_set_selection(self) -> None:
    """What 'setSelection' answers."""
    one, other = self.one, self.other
    #  void QLabel::setSelection(int a0, int a1)
    one.setSelection(2, 3)
    other.setSelection(3, 5)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QLabel::setText(const QString &a0)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_pixmap(self) -> None:
    """What 'setPixmap' answers."""
    one, other = self.one, self.other
    #  void QLabel::setPixmap(const QPixmap &a0)
    one.setPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(one.sizeHint(), QSize(3, 2))
    self.assertAnswer(one.minimumSizeHint(), QSize(3, 2))
    other.setPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    self.assertAnswer(other.sizeHint(), QSize(2, 2))
    self.assertAnswer(other.minimumSizeHint(), QSize(2, 2))

  def test_set_picture(self) -> None:
    """What 'setPicture' answers."""
    one, other = self.one, self.other
    #  void QLabel::setPicture(const QPicture &a0)
    one.setPicture(QPicture())
    other.setPicture(QPicture())

  def test_set_num(self) -> None:
    """What 'setNum' answers."""
    one, other = self.one, self.other
    #  void QLabel::setNum(int a0)
    one.setNum(2)
    self.assertAnswer(one.text(), '2')
    other.setNum(3)
    self.assertAnswer(other.text(), '3')
    #  void QLabel::setNum(double a0)
    one.setNum(1.5)
    self.assertAnswer(one.text(), '1.5')
    other.setNum(0.25)
    self.assertAnswer(other.text(), '0.25')

  def test_made(self) -> None:
    """What a new QLabel answers."""
    #  QLabel::QLabel(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QLabel(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QLabel(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    made = QLabel()
    parent3 = QWidget()
    made = QLabel(parent3)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    #  QLabel::QLabel(const QString &text, QWidget *parent, Qt::WindowFlags
    #      f)
    parent4 = QWidget()
    made = QLabel('Hello World', parent4, Qt.WindowFlags.Window)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent5 = QWidget()
    made = QLabel(
        'abcdefgh', parent5, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    made = QLabel('Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    parent6 = QWidget()
    made = QLabel('Hello World', parent6)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QLabel::clear()
    one.clear()
    other.clear()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QLabel::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::keyPressEvent(QKeyEvent *ev)
    ev = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(ev)
    ev = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(ev)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::mousePressEvent(QMouseEvent *ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(ev)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::mouseMoveEvent(QMouseEvent *ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(ev)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::mouseReleaseEvent(QMouseEvent *ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(ev)
    ev = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(ev)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::contextMenuEvent(QContextMenuEvent *ev)
    ev = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(ev)
    ev = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(ev)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::focusInEvent(QFocusEvent *ev)
    ev = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(ev)
    ev = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(ev)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QLabel::focusOutEvent(QFocusEvent *ev)
    ev = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(ev)
    ev = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(ev)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QLabel::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

class TestQLabelOfQt(TestQLabel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
