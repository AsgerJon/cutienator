"""
TestQDialog asks each function of QDialog what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPoint, QRect, QSize, Qt
from cutienator.QtGui import QCloseEvent, QContextMenuEvent, QKeyEvent
from cutienator.QtGui import QRegion, QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QDialog, QWidget

from tests.charon_test import CharonTest


class TestQDialog(CharonTest):
  """The functions of QDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDialog()
    self.other = QDialog()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDialog::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDialog.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QDialog.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDialog.tr('Hello World'), 'Hello World')
    self.assertAnswer(QDialog.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDialog::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_result(self) -> None:
    """What 'result' answers."""
    one, other = self.one, self.other
    #  int QDialog::result() const
    self.assertAnswer(one.result(), 0)
    self.assertAnswer(other.result(), 0)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QDialog::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(), QSize(-1, -1))

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QDialog::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(-1, -1))
    self.assertAnswer(other.minimumSizeHint(), QSize(-1, -1))

  def test_is_size_grip_enabled(self) -> None:
    """What 'isSizeGripEnabled' answers."""
    one, other = self.one, self.other
    #  bool QDialog::isSizeGripEnabled() const
    self.assertAnswer(one.isSizeGripEnabled(), False)
    self.assertAnswer(other.isSizeGripEnabled(), False)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QDialog::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setVisible(False)

  def test_set_size_grip_enabled(self) -> None:
    """What 'setSizeGripEnabled' answers."""
    one, other = self.one, self.other
    #  void QDialog::setSizeGripEnabled(bool a0)
    one.setSizeGripEnabled(True)
    self.assertAnswer(one.isSizeGripEnabled(), True)
    self.assertEqual(len(one.children()), 1)
    other.setSizeGripEnabled(False)

  def test_set_modal(self) -> None:
    """What 'setModal' answers."""
    one, other = self.one, self.other
    #  void QDialog::setModal(bool modal)
    one.setModal(True)
    self.assertAnswer(one.isModal(), True)
    self.assertAnswer(
        one.windowModality(), Qt.WindowModality.ApplicationModal)
    other.setModal(False)

  def test_set_result(self) -> None:
    """What 'setResult' answers."""
    one, other = self.one, self.other
    #  void QDialog::setResult(int r)
    one.setResult(2)
    self.assertAnswer(one.result(), 2)
    other.setResult(3)
    self.assertAnswer(other.result(), 3)

  def test_made(self) -> None:
    """What a new QDialog answers."""
    #  QDialog::QDialog(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QDialog(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204479))
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    parent2 = QWidget()
    made = QDialog(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013253629))
    made = QDialog()
    parent3 = QWidget()
    made = QDialog(parent3)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QDialog::finished(int result)
    self.assertEmits(one.finished, (2,), (2,))
    self.assertEmits(other.finished, (3,), (3,))

  def test_accepted(self) -> None:
    """What 'accepted' answers."""
    one, other = self.one, self.other
    #  void QDialog::accepted()
    self.assertEmits(one.accepted, (), ())
    self.assertEmits(other.accepted, (), ())

  def test_rejected(self) -> None:
    """What 'rejected' answers."""
    one, other = self.one, self.other
    #  void QDialog::rejected()
    self.assertEmits(one.rejected, (), ())
    self.assertEmits(other.rejected, (), ())

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  void QDialog::open()
    one.open()
    self.assertAnswer(one.isModal(), True)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.open()
    self.assertAnswer(other.isModal(), True)
    self.assertAnswer(other.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_done(self) -> None:
    """What 'done' answers."""
    one, other = self.one, self.other
    #  void QDialog::done(int a0)
    one.done(2)
    self.assertAnswer(one.result(), 2)
    other.done(3)
    self.assertAnswer(other.result(), 3)

  def test_accept(self) -> None:
    """What 'accept' answers."""
    one, other = self.one, self.other
    #  void QDialog::accept()
    one.accept()
    self.assertAnswer(one.result(), 1)
    other.accept()
    self.assertAnswer(other.result(), 1)

  def test_reject(self) -> None:
    """What 'reject' answers."""
    one, other = self.one, self.other
    #  void QDialog::reject()
    one.reject()
    other.reject()

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QDialog::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QDialog::closeEvent(QCloseEvent *a0)
    a0 = QCloseEvent()
    one.closeEvent(a0)
    a0 = QCloseEvent()
    other.closeEvent(a0)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QDialog::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    a0 = QShowEvent()
    other.showEvent(a0)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QDialog::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QDialog::contextMenuEvent(QContextMenuEvent *a0)
    a0 = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(a0)
    a0 = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(a0)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QDialog::eventFilter(QObject *a0, QEvent *a1)
    a0 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a0, a1), False)
    a02 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a02, a1), False)
    a03 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a03, a1), False)
    a04 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a04, a1), False)

  def test_adjust_position(self) -> None:
    """What 'adjustPosition' answers."""
    one, other = self.one, self.other
    #  void QDialog::adjustPosition(QWidget *a0)
    a0 = QWidget()
    one.adjustPosition(a0)
    a02 = QWidget()
    other.adjustPosition(a02)

class TestQDialogOfQt(TestQDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
