"""
TestQProgressDialog asks each function of QProgressDialog what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QSize, Qt
from cutienator.QtGui import QCloseEvent, QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QLabel, QProgressBar
from cutienator.QtWidgets import QProgressDialog, QPushButton, QWidget

from tests.charon_test import CharonTest


class TestQProgressDialog(CharonTest):
  """The functions of QProgressDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProgressDialog()
    self.other = QProgressDialog()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QProgressDialog::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QProgressDialog.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QProgressDialog.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProgressDialog.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProgressDialog.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QProgressDialog::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_was_canceled(self) -> None:
    """What 'wasCanceled' answers."""
    one, other = self.one, self.other
    #  bool QProgressDialog::wasCanceled() const
    self.assertAnswer(one.wasCanceled(), False)
    self.assertAnswer(other.wasCanceled(), False)

  def test_minimum(self) -> None:
    """What 'minimum' answers."""
    one, other = self.one, self.other
    #  int QProgressDialog::minimum() const
    self.assertAnswer(one.minimum(), 0)
    self.assertAnswer(other.minimum(), 0)

  def test_maximum(self) -> None:
    """What 'maximum' answers."""
    one, other = self.one, self.other
    #  int QProgressDialog::maximum() const
    self.assertAnswer(one.maximum(), 100)
    self.assertAnswer(other.maximum(), 100)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  int QProgressDialog::value() const
    self.assertAnswer(one.value(), -1)
    self.assertAnswer(other.value(), -1)

  def test_label_text(self) -> None:
    """What 'labelText' answers."""
    one, other = self.one, self.other
    #  QString QProgressDialog::labelText() const
    self.assertAnswer(one.labelText(), '')
    self.assertAnswer(other.labelText(), '')

  def test_minimum_duration(self) -> None:
    """What 'minimumDuration' answers."""
    one, other = self.one, self.other
    #  int QProgressDialog::minimumDuration() const
    self.assertAnswer(one.minimumDuration(), 4000)
    self.assertAnswer(other.minimumDuration(), 4000)

  def test_auto_reset(self) -> None:
    """What 'autoReset' answers."""
    one, other = self.one, self.other
    #  bool QProgressDialog::autoReset() const
    self.assertAnswer(one.autoReset(), True)
    self.assertAnswer(other.autoReset(), True)

  def test_auto_close(self) -> None:
    """What 'autoClose' answers."""
    one, other = self.one, self.other
    #  bool QProgressDialog::autoClose() const
    self.assertAnswer(one.autoClose(), True)
    self.assertAnswer(other.autoClose(), True)

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setLabel(QLabel *label)
    label = QLabel()
    one.setLabel(label)
    label2 = QLabel()
    other.setLabel(label2)

  def test_set_cancel_button(self) -> None:
    """What 'setCancelButton' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setCancelButton(QPushButton *button)
    button = QPushButton()
    one.setCancelButton(button)
    self.assertEqual(len(one.children()), 6)
    button2 = QPushButton()
    other.setCancelButton(button2)
    self.assertEqual(len(other.children()), 6)

  def test_set_bar(self) -> None:
    """What 'setBar' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setBar(QProgressBar *bar)
    bar = QProgressBar()
    one.setBar(bar)
    bar2 = QProgressBar()
    other.setBar(bar2)

  def test_set_auto_reset(self) -> None:
    """What 'setAutoReset' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setAutoReset(bool reset)
    one.setAutoReset(True)
    other.setAutoReset(False)
    self.assertAnswer(other.autoReset(), False)

  def test_set_auto_close(self) -> None:
    """What 'setAutoClose' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setAutoClose(bool close)
    one.setAutoClose(True)
    other.setAutoClose(False)
    self.assertAnswer(other.autoClose(), False)

  def test_set_maximum(self) -> None:
    """What 'setMaximum' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setMaximum(int maximum)
    one.setMaximum(2)
    self.assertAnswer(one.maximum(), 2)
    other.setMaximum(3)
    self.assertAnswer(other.maximum(), 3)

  def test_set_minimum(self) -> None:
    """What 'setMinimum' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setMinimum(int minimum)
    one.setMinimum(2)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.value(), 1)
    other.setMinimum(3)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.value(), 2)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setRange(int minimum, int maximum)
    one.setRange(2, 3)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.maximum(), 3)
    self.assertAnswer(one.value(), 1)
    other.setRange(3, 5)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.maximum(), 5)
    self.assertAnswer(other.value(), 2)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setValue(int progress)
    one.setValue(2)
    self.assertAnswer(one.value(), 2)
    other.setValue(3)
    self.assertAnswer(other.value(), 3)

  def test_set_label_text(self) -> None:
    """What 'setLabelText' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setLabelText(const QString &text)
    one.setLabelText('Hello World')
    self.assertAnswer(one.labelText(), 'Hello World')
    other.setLabelText('abcdefgh')
    self.assertAnswer(other.labelText(), 'abcdefgh')

  def test_set_cancel_button_text(self) -> None:
    """What 'setCancelButtonText' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setCancelButtonText(const QString &text)
    one.setCancelButtonText('Hello World')
    other.setCancelButtonText('abcdefgh')

  def test_set_minimum_duration(self) -> None:
    """What 'setMinimumDuration' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::setMinimumDuration(int ms)
    one.setMinimumDuration(2)
    self.assertAnswer(one.minimumDuration(), 2)
    other.setMinimumDuration(3)
    self.assertAnswer(other.minimumDuration(), 3)

  def test_made(self) -> None:
    """What a new QProgressDialog answers."""
    #  QProgressDialog::QProgressDialog(QWidget *parent, Qt::WindowFlags
    #      flags)
    parent = QWidget()
    made = QProgressDialog(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204479))
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    parent2 = QWidget()
    made = QProgressDialog(
        parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013253629))
    made = QProgressDialog()
    parent3 = QWidget()
    made = QProgressDialog(parent3)
    #  QProgressDialog::QProgressDialog(const QString &labelText, const
    #      QString &cancelButtonText, int minimum, int maximum, QWidget
    #      *parent, Qt::WindowFlags flags)
    parent4 = QWidget()
    made = QProgressDialog(
        'Hello World', 'abcdefgh', 2, 3, parent4, Qt.WindowFlags.Window)
    self.assertAnswer(made.minimum(), 2)
    self.assertAnswer(made.maximum(), 3)
    self.assertAnswer(made.value(), 1)
    self.assertAnswer(made.labelText(), 'Hello World')
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204479))
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    parent5 = QWidget()
    made = QProgressDialog(
        'abcdefgh',
        'x=1; y=2',
        3,
        5,
        parent5,
        Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.minimum(), 3)
    self.assertAnswer(made.maximum(), 5)
    self.assertAnswer(made.value(), 2)
    self.assertAnswer(made.labelText(), 'abcdefgh')
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013253629))
    made = QProgressDialog('Hello World', 'abcdefgh', 2, 3)
    self.assertAnswer(made.minimum(), 2)
    self.assertAnswer(made.maximum(), 3)
    self.assertAnswer(made.value(), 1)
    self.assertAnswer(made.labelText(), 'Hello World')
    parent6 = QWidget()
    made = QProgressDialog('Hello World', 'abcdefgh', 2, 3, parent6)
    self.assertAnswer(made.minimum(), 2)
    self.assertAnswer(made.maximum(), 3)
    self.assertAnswer(made.value(), 1)
    self.assertAnswer(made.labelText(), 'Hello World')

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  void QDialog::open()
    one.open()
    self.assertAnswer(one.isModal(), True)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.open()
    self.assertAnswer(other.isModal(), True)
    self.assertAnswer(other.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)

  def test_cancel(self) -> None:
    """What 'cancel' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::cancel()
    one.cancel()
    self.assertAnswer(one.wasCanceled(), True)
    other.cancel()
    self.assertAnswer(other.wasCanceled(), True)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::reset()
    one.reset()
    other.reset()

  def test_canceled(self) -> None:
    """What 'canceled' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::canceled()
    self.assertEmits(one.canceled, (), ())
    self.assertAnswer(one.wasCanceled(), True)
    self.assertEmits(other.canceled, (), ())
    self.assertAnswer(other.wasCanceled(), True)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::closeEvent(QCloseEvent *event)
    event = QCloseEvent()
    one.closeEvent(event)
    self.assertAnswer(one.wasCanceled(), True)
    event = QCloseEvent()
    other.closeEvent(event)
    self.assertAnswer(other.wasCanceled(), True)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_force_show(self) -> None:
    """What 'forceShow' answers."""
    one, other = self.one, self.other
    #  void QProgressDialog::forceShow()
    one.forceShow()
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.forceShow()
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)

class TestQProgressDialogOfQt(TestQProgressDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
