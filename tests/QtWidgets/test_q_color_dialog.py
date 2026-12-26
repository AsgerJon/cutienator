"""
TestQColorDialog asks each function of QColorDialog what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication, QColorDialog, QWidget

from tests.charon_test import CharonTest


class TestQColorDialog(CharonTest):
  """The functions of QColorDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColorDialog()
    self.other = QColorDialog()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QColorDialog::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QColorDialog.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QColorDialog.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QColorDialog.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QColorDialog.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_custom_count(self) -> None:
    """What 'customCount' answers."""
    #  int QColorDialog::customCount()
    self.assertAnswer(QColorDialog.customCount(), 16)

  def test_custom_color(self) -> None:
    """What 'customColor' answers."""
    #  QColor QColorDialog::customColor(int index)
    self.assertAnswer(
        QColorDialog.customColor(2), QColor(255, 255, 255, 255))
    self.assertAnswer(
        QColorDialog.customColor(3), QColor(255, 255, 255, 255))

  def test_standard_color(self) -> None:
    """What 'standardColor' answers."""
    #  QColor QColorDialog::standardColor(int index)
    self.assertAnswer(QColorDialog.standardColor(2), QColor(0, 0, 255, 255))
    self.assertAnswer(QColorDialog.standardColor(3), QColor(85, 0, 0, 255))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QColorDialog::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_color(self) -> None:
    """What 'currentColor' answers."""
    one, other = self.one, self.other
    #  QColor QColorDialog::currentColor() const
    self.assertAnswer(one.currentColor(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.currentColor(), QColor(255, 255, 255, 255))

  def test_selected_color(self) -> None:
    """What 'selectedColor' answers."""
    one, other = self.one, self.other
    #  QColor QColorDialog::selectedColor() const
    self.assertAnswer(one.selectedColor(), QColor())
    self.assertAnswer(other.selectedColor(), QColor())

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QColorDialog::testOption(ColorDialogOption option) const
    self.assertAnswer(
        one.testOption(QColorDialog.ColorDialogOption.ShowAlphaChannel),
        False)
    self.assertAnswer(
        other.testOption(QColorDialog.ColorDialogOption.NoEyeDropperButton),
        False)
    self.assertAnswer(
        one.testOption(QColorDialog.ColorDialogOption.DontUseNativeDialog),
        False)
    self.assertAnswer(
        other.testOption(QColorDialog.ColorDialogOption.NoButtons), False)

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  ColorDialogOptions QColorDialog::options() const
    self.assertAnswer(one.options(), QColorDialog.ColorDialogOptions(0))
    self.assertAnswer(other.options(), QColorDialog.ColorDialogOptions(0))

  def test_set_current_color(self) -> None:
    """What 'setCurrentColor' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::setCurrentColor(const QColor &color)
    one.setCurrentColor(QColor(12, 34, 56))
    self.assertAnswer(one.currentColor(), QColor(12, 34, 56, 255))
    other.setCurrentColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.currentColor(), QColor(200, 100, 50, 255))

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::setOption(ColorDialogOption option, bool on)
    one.setOption(QColorDialog.ColorDialogOption.ShowAlphaChannel, True)
    self.assertAnswer(
        one.options(), QColorDialog.ColorDialogOptions.ShowAlphaChannel)
    other.setOption(QColorDialog.ColorDialogOption.NoEyeDropperButton, False)
    one.setOption(QColorDialog.ColorDialogOption.ShowAlphaChannel)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::setOptions(ColorDialogOptions options)
    one.setOptions(QColorDialog.ColorDialogOptions.ShowAlphaChannel)
    self.assertAnswer(
        one.options(), QColorDialog.ColorDialogOptions.ShowAlphaChannel)
    other.setOptions(QColorDialog.ColorDialogOptions.NoEyeDropperButton)
    self.assertAnswer(
        other.options(), QColorDialog.ColorDialogOptions.NoEyeDropperButton)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.setVisible(False)

  def test_made(self) -> None:
    """What a new QColorDialog answers."""
    #  QColorDialog::QColorDialog(QWidget *parent)
    parent = QWidget()
    made = QColorDialog(parent)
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
    made = QColorDialog(parent2)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    made = QColorDialog()
    #  QColorDialog::QColorDialog(const QColor &initial, QWidget *parent)
    parent3 = QWidget()
    made = QColorDialog(QColor(12, 34, 56), parent3)
    self.assertAnswer(made.currentColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertEqual(len(made.children()), 13)
    parent4 = QWidget()
    made = QColorDialog(QColor(200, 100, 50, 128), parent4)
    self.assertAnswer(made.currentColor(), QColor(200, 100, 50, 255))
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertEqual(len(made.children()), 13)
    made = QColorDialog(QColor(12, 34, 56))
    self.assertAnswer(made.currentColor(), QColor(12, 34, 56, 255))
    self.assertEqual(len(made.children()), 13)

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

  def test_current_color_changed(self) -> None:
    """What 'currentColorChanged' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::currentColorChanged(const QColor &color)
    self.assertEmits(
        one.currentColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.currentColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_color_selected(self) -> None:
    """What 'colorSelected' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::colorSelected(const QColor &color)
    self.assertEmits(
        one.colorSelected, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorSelected,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_done(self) -> None:
    """What 'done' answers."""
    one, other = self.one, self.other
    #  void QColorDialog::done(int result)
    one.done(2)
    self.assertAnswer(one.result(), 2)
    other.done(3)
    self.assertAnswer(other.result(), 3)

class TestQColorDialogOfQt(TestQColorDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
