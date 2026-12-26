"""
TestQInputDialog asks each function of QInputDialog what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize, QStringList, Qt
from cutienator.QtGui import QRegion
from cutienator.QtWidgets import QApplication, QInputDialog, QLineEdit
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQInputDialog(CharonTest):
  """The functions of QInputDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputDialog()
    self.other = QInputDialog()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QInputDialog::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QInputDialog.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QInputDialog.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QInputDialog.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QInputDialog.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QInputDialog::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_input_mode(self) -> None:
    """What 'inputMode' answers."""
    one, other = self.one, self.other
    #  InputMode QInputDialog::inputMode() const
    self.assertAnswer(one.inputMode(), QInputDialog.InputMode.TextInput)
    self.assertAnswer(other.inputMode(), QInputDialog.InputMode.TextInput)

  def test_label_text(self) -> None:
    """What 'labelText' answers."""
    one, other = self.one, self.other
    #  QString QInputDialog::labelText() const
    self.assertAnswer(one.labelText(), 'Enter a value:')
    self.assertAnswer(other.labelText(), 'Enter a value:')

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QInputDialog::testOption(InputDialogOption option) const
    self.assertAnswer(
        one.testOption(QInputDialog.InputDialogOption.NoButtons), False)
    self.assertAnswer(
        other.testOption(
            QInputDialog.InputDialogOption.UsePlainTextEditForTextInput),
        False)
    self.assertAnswer(
        one.testOption(
            QInputDialog.InputDialogOption.UseListViewForComboBoxItems),
        False)
    self.assertAnswer(
        other.testOption(QInputDialog.InputDialogOption.NoButtons), False)

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  InputDialogOptions QInputDialog::options() const
    self.assertAnswer(one.options(), QInputDialog.InputDialogOptions(0))
    self.assertAnswer(other.options(), QInputDialog.InputDialogOptions(0))

  def test_text_value(self) -> None:
    """What 'textValue' answers."""
    one, other = self.one, self.other
    #  QString QInputDialog::textValue() const
    self.assertAnswer(one.textValue(), '')
    self.assertAnswer(other.textValue(), '')

  def test_text_echo_mode(self) -> None:
    """What 'textEchoMode' answers."""
    one, other = self.one, self.other
    #  QLineEdit::EchoMode QInputDialog::textEchoMode() const
    self.assertAnswer(one.textEchoMode(), QLineEdit.EchoMode.Normal)
    self.assertAnswer(other.textEchoMode(), QLineEdit.EchoMode.Normal)

  def test_is_combo_box_editable(self) -> None:
    """What 'isComboBoxEditable' answers."""
    one, other = self.one, self.other
    #  bool QInputDialog::isComboBoxEditable() const
    self.assertAnswer(one.isComboBoxEditable(), False)
    self.assertAnswer(other.isComboBoxEditable(), False)

  def test_combo_box_items(self) -> None:
    """What 'comboBoxItems' answers."""
    one, other = self.one, self.other
    #  QStringList QInputDialog::comboBoxItems() const
    self.assertAnswer(one.comboBoxItems(), QStringList([]))
    self.assertAnswer(other.comboBoxItems(), QStringList([]))

  def test_int_value(self) -> None:
    """What 'intValue' answers."""
    one, other = self.one, self.other
    #  int QInputDialog::intValue() const
    self.assertAnswer(one.intValue(), 0)
    self.assertAnswer(other.intValue(), 0)

  def test_int_minimum(self) -> None:
    """What 'intMinimum' answers."""
    one, other = self.one, self.other
    #  int QInputDialog::intMinimum() const
    self.assertAnswer(one.intMinimum(), 0)
    self.assertAnswer(other.intMinimum(), 0)

  def test_int_maximum(self) -> None:
    """What 'intMaximum' answers."""
    one, other = self.one, self.other
    #  int QInputDialog::intMaximum() const
    self.assertAnswer(one.intMaximum(), 99)
    self.assertAnswer(other.intMaximum(), 99)

  def test_int_step(self) -> None:
    """What 'intStep' answers."""
    one, other = self.one, self.other
    #  int QInputDialog::intStep() const
    self.assertAnswer(one.intStep(), 1)
    self.assertAnswer(other.intStep(), 1)

  def test_double_value(self) -> None:
    """What 'doubleValue' answers."""
    one, other = self.one, self.other
    #  double QInputDialog::doubleValue() const
    self.assertAnswer(one.doubleValue(), 0.0)
    self.assertAnswer(other.doubleValue(), 0.0)

  def test_double_minimum(self) -> None:
    """What 'doubleMinimum' answers."""
    one, other = self.one, self.other
    #  double QInputDialog::doubleMinimum() const
    self.assertAnswer(one.doubleMinimum(), 0.0)
    self.assertAnswer(other.doubleMinimum(), 0.0)

  def test_double_maximum(self) -> None:
    """What 'doubleMaximum' answers."""
    one, other = self.one, self.other
    #  double QInputDialog::doubleMaximum() const
    self.assertAnswer(one.doubleMaximum(), 99.99)
    self.assertAnswer(other.doubleMaximum(), 99.99)

  def test_double_decimals(self) -> None:
    """What 'doubleDecimals' answers."""
    one, other = self.one, self.other
    #  int QInputDialog::doubleDecimals() const
    self.assertAnswer(one.doubleDecimals(), 2)
    self.assertAnswer(other.doubleDecimals(), 2)

  def test_ok_button_text(self) -> None:
    """What 'okButtonText' answers."""
    one, other = self.one, self.other
    #  QString QInputDialog::okButtonText() const
    self.assertAnswer(one.okButtonText(), 'OK')
    self.assertAnswer(other.okButtonText(), 'OK')

  def test_cancel_button_text(self) -> None:
    """What 'cancelButtonText' answers."""
    one, other = self.one, self.other
    #  QString QInputDialog::cancelButtonText() const
    self.assertAnswer(one.cancelButtonText(), 'Cancel')
    self.assertAnswer(other.cancelButtonText(), 'Cancel')

  def test_double_step(self) -> None:
    """What 'doubleStep' answers."""
    one, other = self.one, self.other
    #  double QInputDialog::doubleStep() const
    self.assertAnswer(one.doubleStep(), 1.0)
    self.assertAnswer(other.doubleStep(), 1.0)

  def test_set_input_mode(self) -> None:
    """What 'setInputMode' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setInputMode(InputMode mode)
    one.setInputMode(QInputDialog.InputMode.IntInput)
    self.assertAnswer(one.inputMode(), QInputDialog.InputMode.IntInput)
    self.assertEqual(len(one.children()), 1)
    other.setInputMode(QInputDialog.InputMode.DoubleInput)
    self.assertAnswer(other.inputMode(), QInputDialog.InputMode.DoubleInput)
    self.assertEqual(len(other.children()), 1)

  def test_set_label_text(self) -> None:
    """What 'setLabelText' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setLabelText(const QString &text)
    one.setLabelText('Hello World')
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 1)
    other.setLabelText('abcdefgh')
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 1)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setOption(InputDialogOption option, bool on)
    one.setOption(QInputDialog.InputDialogOption.NoButtons, True)
    self.assertAnswer(
        one.options(), QInputDialog.InputDialogOptions.NoButtons)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 4)
    other.setOption(
        QInputDialog.InputDialogOption.UsePlainTextEditForTextInput, False)
    one.setOption(QInputDialog.InputDialogOption.NoButtons)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setOptions(InputDialogOptions options)
    one.setOptions(QInputDialog.InputDialogOptions.NoButtons)
    self.assertAnswer(
        one.options(), QInputDialog.InputDialogOptions.NoButtons)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 4)
    other.setOptions(
        QInputDialog.InputDialogOptions.UsePlainTextEditForTextInput)
    self.assertAnswer(
        other.options(),
        QInputDialog.InputDialogOptions.UsePlainTextEditForTextInput)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 5)

  def test_set_text_value(self) -> None:
    """What 'setTextValue' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setTextValue(const QString &text)
    one.setTextValue('Hello World')
    self.assertAnswer(one.textValue(), 'Hello World')
    self.assertEqual(len(one.children()), 1)
    other.setTextValue('abcdefgh')
    self.assertAnswer(other.textValue(), 'abcdefgh')
    self.assertEqual(len(other.children()), 1)

  def test_set_text_echo_mode(self) -> None:
    """What 'setTextEchoMode' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setTextEchoMode(QLineEdit::EchoMode mode)
    one.setTextEchoMode(QLineEdit.EchoMode.NoEcho)
    self.assertAnswer(one.textEchoMode(), QLineEdit.EchoMode.NoEcho)
    self.assertEqual(len(one.children()), 1)
    other.setTextEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)
    self.assertAnswer(
        other.textEchoMode(), QLineEdit.EchoMode.PasswordEchoOnEdit)
    self.assertEqual(len(other.children()), 1)

  def test_set_combo_box_editable(self) -> None:
    """What 'setComboBoxEditable' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setComboBoxEditable(bool editable)
    one.setComboBoxEditable(True)
    self.assertAnswer(one.isComboBoxEditable(), True)
    self.assertEqual(len(one.children()), 2)
    other.setComboBoxEditable(False)
    self.assertEqual(len(other.children()), 2)

  def test_set_combo_box_items(self) -> None:
    """What 'setComboBoxItems' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setComboBoxItems(const QStringList &items)
    one.setComboBoxItems(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.textValue(), 'a')
    self.assertAnswer(
        one.comboBoxItems(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertEqual(len(one.children()), 1)
    other.setComboBoxItems(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.textValue(), 'x')
    self.assertAnswer(
        other.comboBoxItems(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertEqual(len(other.children()), 1)

  def test_set_int_value(self) -> None:
    """What 'setIntValue' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setIntValue(int value)
    one.setIntValue(2)
    self.assertAnswer(one.inputMode(), QInputDialog.InputMode.IntInput)
    self.assertAnswer(one.intValue(), 2)
    self.assertEqual(len(one.children()), 1)
    other.setIntValue(3)
    self.assertAnswer(other.inputMode(), QInputDialog.InputMode.IntInput)
    self.assertAnswer(other.intValue(), 3)
    self.assertEqual(len(other.children()), 1)

  def test_set_int_minimum(self) -> None:
    """What 'setIntMinimum' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setIntMinimum(int min)
    one.setIntMinimum(2)
    self.assertAnswer(one.intValue(), 2)
    self.assertAnswer(one.intMinimum(), 2)
    self.assertEqual(len(one.children()), 1)
    other.setIntMinimum(3)
    self.assertAnswer(other.intValue(), 3)
    self.assertAnswer(other.intMinimum(), 3)
    self.assertEqual(len(other.children()), 1)

  def test_set_int_maximum(self) -> None:
    """What 'setIntMaximum' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setIntMaximum(int max)
    one.setIntMaximum(2)
    self.assertAnswer(one.intMaximum(), 2)
    self.assertEqual(len(one.children()), 1)
    other.setIntMaximum(3)
    self.assertAnswer(other.intMaximum(), 3)
    self.assertEqual(len(other.children()), 1)

  def test_set_int_range(self) -> None:
    """What 'setIntRange' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setIntRange(int min, int max)
    one.setIntRange(2, 3)
    self.assertAnswer(one.intValue(), 2)
    self.assertAnswer(one.intMinimum(), 2)
    self.assertAnswer(one.intMaximum(), 3)
    self.assertEqual(len(one.children()), 1)
    other.setIntRange(3, 5)
    self.assertAnswer(other.intValue(), 3)
    self.assertAnswer(other.intMinimum(), 3)
    self.assertAnswer(other.intMaximum(), 5)
    self.assertEqual(len(other.children()), 1)

  def test_set_int_step(self) -> None:
    """What 'setIntStep' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setIntStep(int step)
    one.setIntStep(2)
    self.assertAnswer(one.intStep(), 2)
    self.assertEqual(len(one.children()), 1)
    other.setIntStep(3)
    self.assertAnswer(other.intStep(), 3)
    self.assertEqual(len(other.children()), 1)

  def test_set_double_value(self) -> None:
    """What 'setDoubleValue' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setDoubleValue(double value)
    one.setDoubleValue(1.5)
    self.assertAnswer(one.inputMode(), QInputDialog.InputMode.DoubleInput)
    self.assertAnswer(one.doubleValue(), 1.5)
    self.assertEqual(len(one.children()), 1)
    other.setDoubleValue(0.25)
    self.assertAnswer(other.inputMode(), QInputDialog.InputMode.DoubleInput)
    self.assertAnswer(other.doubleValue(), 0.25)
    self.assertEqual(len(other.children()), 1)

  def test_set_double_minimum(self) -> None:
    """What 'setDoubleMinimum' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setDoubleMinimum(double min)
    one.setDoubleMinimum(1.5)
    self.assertAnswer(one.doubleValue(), 1.5)
    self.assertAnswer(one.doubleMinimum(), 1.5)
    self.assertEqual(len(one.children()), 1)
    other.setDoubleMinimum(0.25)
    self.assertAnswer(other.doubleValue(), 0.25)
    self.assertAnswer(other.doubleMinimum(), 0.25)
    self.assertEqual(len(other.children()), 1)

  def test_set_double_maximum(self) -> None:
    """What 'setDoubleMaximum' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setDoubleMaximum(double max)
    one.setDoubleMaximum(1.5)
    self.assertAnswer(one.doubleMaximum(), 1.5)
    self.assertEqual(len(one.children()), 1)
    other.setDoubleMaximum(0.25)
    self.assertAnswer(other.doubleMaximum(), 0.25)
    self.assertEqual(len(other.children()), 1)

  def test_set_double_range(self) -> None:
    """What 'setDoubleRange' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setDoubleRange(double min, double max)
    one.setDoubleRange(1.5, 0.25)
    self.assertAnswer(one.doubleValue(), 1.5)
    self.assertAnswer(one.doubleMinimum(), 1.5)
    self.assertAnswer(one.doubleMaximum(), 1.5)
    self.assertEqual(len(one.children()), 1)
    other.setDoubleRange(0.25, 3.0)
    self.assertAnswer(other.doubleValue(), 0.25)
    self.assertAnswer(other.doubleMinimum(), 0.25)
    self.assertAnswer(other.doubleMaximum(), 3.0)
    self.assertEqual(len(other.children()), 1)

  def test_set_double_decimals(self) -> None:
    """What 'setDoubleDecimals' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setDoubleDecimals(int decimals)
    one.setDoubleDecimals(2)
    self.assertEqual(len(one.children()), 1)
    other.setDoubleDecimals(3)
    self.assertAnswer(other.doubleDecimals(), 3)
    self.assertEqual(len(other.children()), 1)

  def test_set_ok_button_text(self) -> None:
    """What 'setOkButtonText' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setOkButtonText(const QString &text)
    one.setOkButtonText('Hello World')
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 4)
    other.setOkButtonText('abcdefgh')
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 4)

  def test_set_cancel_button_text(self) -> None:
    """What 'setCancelButtonText' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setCancelButtonText(const QString &text)
    one.setCancelButtonText('Hello World')
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 4)
    other.setCancelButtonText('abcdefgh')
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 4)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertEqual(len(one.children()), 4)
    other.setVisible(False)

  def test_set_double_step(self) -> None:
    """What 'setDoubleStep' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::setDoubleStep(double step)
    one.setDoubleStep(1.5)
    self.assertAnswer(one.doubleStep(), 1.5)
    self.assertEqual(len(one.children()), 1)
    other.setDoubleStep(0.25)
    self.assertAnswer(other.doubleStep(), 0.25)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QInputDialog answers."""
    #  QInputDialog::QInputDialog(QWidget *parent, Qt::WindowFlags flags)
    parent = QWidget()
    made = QInputDialog(parent, Qt.WindowFlags.Window)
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
    made = QInputDialog(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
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
    made = QInputDialog()
    parent3 = QWidget()
    made = QInputDialog(parent3)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  void QDialog::open()
    one.open()
    self.assertAnswer(one.isModal(), True)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertEqual(len(one.children()), 4)
    other.open()
    self.assertAnswer(other.isModal(), True)
    self.assertAnswer(other.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(other.maximumWidth(), 524287)
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertEqual(len(other.children()), 4)

  def test_text_value_changed(self) -> None:
    """What 'textValueChanged' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::textValueChanged(const QString &text)
    self.assertEmits(
        one.textValueChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textValueChanged, ('abcdefgh',), ('abcdefgh',))

  def test_text_value_selected(self) -> None:
    """What 'textValueSelected' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::textValueSelected(const QString &text)
    self.assertEmits(
        one.textValueSelected, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textValueSelected, ('abcdefgh',), ('abcdefgh',))

  def test_int_value_changed(self) -> None:
    """What 'intValueChanged' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::intValueChanged(int value)
    self.assertEmits(one.intValueChanged, (2,), (2,))
    self.assertEmits(other.intValueChanged, (3,), (3,))

  def test_int_value_selected(self) -> None:
    """What 'intValueSelected' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::intValueSelected(int value)
    self.assertEmits(one.intValueSelected, (2,), (2,))
    self.assertEmits(other.intValueSelected, (3,), (3,))

  def test_double_value_changed(self) -> None:
    """What 'doubleValueChanged' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::doubleValueChanged(double value)
    self.assertEmits(one.doubleValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.doubleValueChanged, (0.25,), (0.25,))

  def test_double_value_selected(self) -> None:
    """What 'doubleValueSelected' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::doubleValueSelected(double value)
    self.assertEmits(one.doubleValueSelected, (1.5,), (1.5,))
    self.assertEmits(other.doubleValueSelected, (0.25,), (0.25,))

  def test_done(self) -> None:
    """What 'done' answers."""
    one, other = self.one, self.other
    #  void QInputDialog::done(int result)
    one.done(2)
    self.assertAnswer(one.result(), 2)
    other.done(3)
    self.assertAnswer(other.result(), 3)

class TestQInputDialogOfQt(TestQInputDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
