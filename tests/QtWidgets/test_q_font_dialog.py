"""
TestQFontDialog asks each function of QFontDialog what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QRect, Qt
from cutienator.QtGui import QFont, QRegion
from cutienator.QtWidgets import QApplication, QFontDialog, QWidget

from tests.charon_test import CharonTest


class TestQFontDialog(CharonTest):
  """The functions of QFontDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFontDialog()
    self.other = QFontDialog()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QFontDialog::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QFontDialog.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFontDialog.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFontDialog.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFontDialog.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QFontDialog::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QFontDialog::testOption(FontDialogOption option) const
    self.assertAnswer(
        one.testOption(QFontDialog.FontDialogOption.NoButtons), False)
    self.assertAnswer(
        other.testOption(QFontDialog.FontDialogOption.ProportionalFonts),
        False)
    self.assertAnswer(
        one.testOption(QFontDialog.FontDialogOption.NonScalableFonts), False)
    self.assertAnswer(
        other.testOption(QFontDialog.FontDialogOption.ScalableFonts), False)

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  FontDialogOptions QFontDialog::options() const
    self.assertAnswer(one.options(), QFontDialog.FontDialogOptions(0))
    self.assertAnswer(other.options(), QFontDialog.FontDialogOptions(0))

  def test_set_current_font(self) -> None:
    """What 'setCurrentFont' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::setCurrentFont(const QFont &font)
    one.setCurrentFont(QFont('Hello World', 12))
    other.setCurrentFont(QFont('abcdefgh', 9, 75))

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::setOption(FontDialogOption option, bool on)
    one.setOption(QFontDialog.FontDialogOption.NoButtons, True)
    self.assertAnswer(one.options(), QFontDialog.FontDialogOptions.NoButtons)
    other.setOption(QFontDialog.FontDialogOption.ProportionalFonts, False)
    one.setOption(QFontDialog.FontDialogOption.NoButtons)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::setOptions(FontDialogOptions options)
    one.setOptions(QFontDialog.FontDialogOptions.NoButtons)
    self.assertAnswer(one.options(), QFontDialog.FontDialogOptions.NoButtons)
    other.setOptions(QFontDialog.FontDialogOptions.ProportionalFonts)
    self.assertAnswer(
        other.options(), QFontDialog.FontDialogOptions.ProportionalFonts)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.childrenRect(), QRect(11, 11, 489, 349))
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.setVisible(False)

  def test_made(self) -> None:
    """What a new QFontDialog answers."""
    #  QFontDialog::QFontDialog(QWidget *parent)
    parent = QWidget()
    made = QFontDialog(parent)
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    parent2 = QWidget()
    made = QFontDialog(parent2)
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    made = QFontDialog()
    #  QFontDialog::QFontDialog(const QFont &initial, QWidget *parent)
    parent3 = QWidget()
    made = QFontDialog(QFont('Hello World', 12), parent3)
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(made.children()), 22)
    parent4 = QWidget()
    made = QFontDialog(QFont('abcdefgh', 9, 75), parent4)
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(made.children()), 22)
    made = QFontDialog(QFont('Hello World', 12))
    self.assertEqual(len(made.children()), 22)

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  void QDialog::open()
    one.open()
    self.assertAnswer(one.isModal(), True)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(one.childrenRect(), QRect(11, 11, 489, 349))
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.open()
    self.assertAnswer(other.isModal(), True)
    self.assertAnswer(other.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(other.childrenRect(), QRect(11, 11, 489, 349))
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)

  def test_current_font_changed(self) -> None:
    """What 'currentFontChanged' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::currentFontChanged(const QFont &font)
    self.assertEmits(
        one.currentFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.currentFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_font_selected(self) -> None:
    """What 'fontSelected' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::fontSelected(const QFont &font)
    self.assertEmits(
        one.fontSelected,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.fontSelected,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_done(self) -> None:
    """What 'done' answers."""
    one, other = self.one, self.other
    #  void QFontDialog::done(int result)
    one.done(2)
    self.assertAnswer(one.result(), 2)
    other.done(3)
    self.assertAnswer(other.result(), 3)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QFontDialog::eventFilter(QObject *object, QEvent *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object4, event), False)

class TestQFontDialogOfQt(TestQFontDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
