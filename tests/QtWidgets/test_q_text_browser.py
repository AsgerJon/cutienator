"""
TestQTextBrowser asks each function of QTextBrowser what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, QRect, QSize, QStringList
from cutienator.QtCore import QUrl, Qt
from cutienator.QtGui import QFocusEvent, QKeyEvent, QMouseEvent, QPaintEvent
from cutienator.QtGui import QTextDocument
from cutienator.QtWidgets import QApplication, QTextBrowser, QWidget

from tests.charon_test import CharonTest


class TestQTextBrowser(CharonTest):
  """The functions of QTextBrowser."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBrowser()
    self.other = QTextBrowser()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextBrowser::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextBrowser.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextBrowser.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextBrowser.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextBrowser.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextBrowser::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QTextBrowser::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_source_type(self) -> None:
    """What 'sourceType' answers."""
    one, other = self.one, self.other
    #  QTextDocument::ResourceType QTextBrowser::sourceType() const
    self.assertAnswer(
        one.sourceType(), QTextDocument.ResourceType.UnknownResource)
    self.assertAnswer(
        other.sourceType(), QTextDocument.ResourceType.UnknownResource)

  def test_search_paths(self) -> None:
    """What 'searchPaths' answers."""
    one, other = self.one, self.other
    #  QStringList QTextBrowser::searchPaths() const
    self.assertAnswer(one.searchPaths(), QStringList([]))
    self.assertAnswer(other.searchPaths(), QStringList([]))

  def test_is_backward_available(self) -> None:
    """What 'isBackwardAvailable' answers."""
    one, other = self.one, self.other
    #  bool QTextBrowser::isBackwardAvailable() const
    self.assertAnswer(one.isBackwardAvailable(), False)
    self.assertAnswer(other.isBackwardAvailable(), False)

  def test_is_forward_available(self) -> None:
    """What 'isForwardAvailable' answers."""
    one, other = self.one, self.other
    #  bool QTextBrowser::isForwardAvailable() const
    self.assertAnswer(one.isForwardAvailable(), False)
    self.assertAnswer(other.isForwardAvailable(), False)

  def test_history_title(self) -> None:
    """What 'historyTitle' answers."""
    one, other = self.one, self.other
    #  QString QTextBrowser::historyTitle(int a0) const
    self.assertAnswer(one.historyTitle(2), '')
    self.assertAnswer(other.historyTitle(3), '')

  def test_history_url(self) -> None:
    """What 'historyUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QTextBrowser::historyUrl(int a0) const
    self.assertAnswer(one.historyUrl(2), QUrl())
    self.assertAnswer(other.historyUrl(3), QUrl())

  def test_backward_history_count(self) -> None:
    """What 'backwardHistoryCount' answers."""
    one, other = self.one, self.other
    #  int QTextBrowser::backwardHistoryCount() const
    self.assertAnswer(one.backwardHistoryCount(), -1)
    self.assertAnswer(other.backwardHistoryCount(), -1)

  def test_forward_history_count(self) -> None:
    """What 'forwardHistoryCount' answers."""
    one, other = self.one, self.other
    #  int QTextBrowser::forwardHistoryCount() const
    self.assertAnswer(one.forwardHistoryCount(), 0)
    self.assertAnswer(other.forwardHistoryCount(), 0)

  def test_open_external_links(self) -> None:
    """What 'openExternalLinks' answers."""
    one, other = self.one, self.other
    #  bool QTextBrowser::openExternalLinks() const
    self.assertAnswer(one.openExternalLinks(), False)
    self.assertAnswer(other.openExternalLinks(), False)

  def test_open_links(self) -> None:
    """What 'openLinks' answers."""
    one, other = self.one, self.other
    #  bool QTextBrowser::openLinks() const
    self.assertAnswer(one.openLinks(), True)
    self.assertAnswer(other.openLinks(), True)

  def test_set_search_paths(self) -> None:
    """What 'setSearchPaths' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::setSearchPaths(const QStringList &paths)
    one.setSearchPaths(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.searchPaths(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSearchPaths(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.searchPaths(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_open_external_links(self) -> None:
    """What 'setOpenExternalLinks' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::setOpenExternalLinks(bool open)
    one.setOpenExternalLinks(True)
    self.assertAnswer(one.openExternalLinks(), True)
    other.setOpenExternalLinks(False)

  def test_set_open_links(self) -> None:
    """What 'setOpenLinks' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::setOpenLinks(bool open)
    one.setOpenLinks(True)
    other.setOpenLinks(False)
    self.assertAnswer(other.openLinks(), False)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::setSource(const QUrl &name,
    #      QTextDocument::ResourceType type)
    one.setSource(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QTextDocument.ResourceType.HtmlResource)
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.backwardHistoryCount(), 0)
    other.setSource(
        QUrl('file:///home/me/notes.txt'),
        QTextDocument.ResourceType.UserResource)
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.backwardHistoryCount(), 0)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_made(self) -> None:
    """What a new QTextBrowser answers."""
    #  QTextBrowser::QTextBrowser(QWidget *parent)
    parent = QWidget()
    made = QTextBrowser(parent)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QTextBrowser(parent2)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QTextBrowser()

  def test_clear_history(self) -> None:
    """What 'clearHistory' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::clearHistory()
    one.clearHistory()
    other.clearHistory()

  def test_backward(self) -> None:
    """What 'backward' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::backward()
    one.backward()
    other.backward()

  def test_forward(self) -> None:
    """What 'forward' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::forward()
    one.forward()
    other.forward()

  def test_home(self) -> None:
    """What 'home' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::home()
    one.home()
    other.home()

  def test_reload(self) -> None:
    """What 'reload' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::reload()
    one.reload()
    other.reload()

  def test_backward_available(self) -> None:
    """What 'backwardAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::backwardAvailable(bool a0)
    self.assertEmits(one.backwardAvailable, (True,), (True,))
    self.assertEmits(other.backwardAvailable, (False,), (False,))

  def test_forward_available(self) -> None:
    """What 'forwardAvailable' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::forwardAvailable(bool a0)
    self.assertEmits(one.forwardAvailable, (True,), (True,))
    self.assertEmits(other.forwardAvailable, (False,), (False,))

  def test_history_changed(self) -> None:
    """What 'historyChanged' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::historyChanged()
    self.assertEmits(one.historyChanged, (), ())
    self.assertEmits(other.historyChanged, (), ())

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::sourceChanged(const QUrl &a0)
    self.assertEmits(
        one.sourceChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.sourceChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_highlighted(self) -> None:
    """What 'highlighted' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::highlighted(const QUrl &a0)
    self.assertEmits(
        one.highlighted,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.highlighted,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_anchor_clicked(self) -> None:
    """What 'anchorClicked' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::anchorClicked(const QUrl &a0)
    self.assertEmits(
        one.anchorClicked,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.anchorClicked,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QTextBrowser::event(QEvent *e)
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
    #  void QTextBrowser::keyPressEvent(QKeyEvent *ev)
    ev = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(ev)
    ev = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(ev)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::mouseMoveEvent(QMouseEvent *ev)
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

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::mousePressEvent(QMouseEvent *ev)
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

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::mouseReleaseEvent(QMouseEvent *ev)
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

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::focusOutEvent(QFocusEvent *ev)
    ev = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(ev)
    ev = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(ev)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QTextBrowser::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)

  def test_do_set_source(self) -> None:
    """What 'doSetSource' answers."""
    one, other = self.one, self.other
    #  void QTextBrowser::doSetSource(const QUrl &name,
    #      QTextDocument::ResourceType type)
    one.doSetSource(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QTextDocument.ResourceType.HtmlResource)
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.backwardHistoryCount(), 0)
    other.doSetSource(
        QUrl('file:///home/me/notes.txt'),
        QTextDocument.ResourceType.UserResource)
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.backwardHistoryCount(), 0)
    one.doSetSource(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

class TestQTextBrowserOfQt(TestQTextBrowser):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
