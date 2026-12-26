"""
TestQFontComboBox asks each function of QFontComboBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, Qt
from cutienator.QtGui import QFont, QFontDatabase
from cutienator.QtWidgets import QApplication, QFontComboBox, QWidget

from tests.charon_test import CharonTest


class TestQFontComboBox(CharonTest):
  """The functions of QFontComboBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFontComboBox()
    self.other = QFontComboBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QFontComboBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QFontComboBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QFontComboBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFontComboBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFontComboBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QFontComboBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_writing_system(self) -> None:
    """What 'writingSystem' answers."""
    one, other = self.one, self.other
    #  QFontDatabase::WritingSystem QFontComboBox::writingSystem() const
    self.assertAnswer(one.writingSystem(), QFontDatabase.WritingSystem.Any)
    self.assertAnswer(other.writingSystem(), QFontDatabase.WritingSystem.Any)

  def test_font_filters(self) -> None:
    """What 'fontFilters' answers."""
    one, other = self.one, self.other
    #  FontFilters QFontComboBox::fontFilters() const
    self.assertAnswer(one.fontFilters(), QFontComboBox.FontFilters.AllFonts)
    self.assertAnswer(
        other.fontFilters(), QFontComboBox.FontFilters.AllFonts)

  def test_sample_text_for_system(self) -> None:
    """What 'sampleTextForSystem' answers."""
    one, other = self.one, self.other
    #  QString
    #      QFontComboBox::sampleTextForSystem(QFontDatabase::WritingSystem
    #      writingSystem) const
    self.assertAnswer(
        one.sampleTextForSystem(QFontDatabase.WritingSystem.Latin), '')
    self.assertAnswer(
        other.sampleTextForSystem(QFontDatabase.WritingSystem.Nko), '')

  def test_sample_text_for_font(self) -> None:
    """What 'sampleTextForFont' answers."""
    one, other = self.one, self.other
    #  QString QFontComboBox::sampleTextForFont(const QString &fontFamily)
    #      const
    self.assertAnswer(one.sampleTextForFont('Hello World'), '')
    self.assertAnswer(other.sampleTextForFont('abcdefgh'), '')

  def test_set_writing_system(self) -> None:
    """What 'setWritingSystem' answers."""
    one, other = self.one, self.other
    #  void QFontComboBox::setWritingSystem(QFontDatabase::WritingSystem a0)
    one.setWritingSystem(QFontDatabase.WritingSystem.Latin)
    other.setWritingSystem(QFontDatabase.WritingSystem.Nko)
    self.assertAnswer(other.count(), 0)
    self.assertAnswer(other.currentIndex(), -1)

  def test_set_font_filters(self) -> None:
    """What 'setFontFilters' answers."""
    one, other = self.one, self.other
    #  void QFontComboBox::setFontFilters(FontFilters filters)
    one.setFontFilters(QFontComboBox.FontFilters.ScalableFonts)
    self.assertAnswer(
        one.fontFilters(), QFontComboBox.FontFilters.ScalableFonts)
    other.setFontFilters(QFontComboBox.FontFilters.ProportionalFonts)
    self.assertAnswer(
        other.fontFilters(), QFontComboBox.FontFilters.ProportionalFonts)

  def test_set_sample_text_for_system(self) -> None:
    """What 'setSampleTextForSystem' answers."""
    one, other = self.one, self.other
    #  void
    #      QFontComboBox::setSampleTextForSystem(QFontDatabase::WritingSystem
    #      writingSystem, const QString &sampleText)
    one.setSampleTextForSystem(
        QFontDatabase.WritingSystem.Latin, 'Hello World')
    other.setSampleTextForSystem(QFontDatabase.WritingSystem.Nko, 'abcdefgh')

  def test_set_sample_text_for_font(self) -> None:
    """What 'setSampleTextForFont' answers."""
    one, other = self.one, self.other
    #  void QFontComboBox::setSampleTextForFont(const QString &fontFamily,
    #      const QString &sampleText)
    one.setSampleTextForFont('Hello World', 'abcdefgh')
    other.setSampleTextForFont('abcdefgh', 'x=1; y=2')

  def test_set_display_font(self) -> None:
    """What 'setDisplayFont' answers."""
    one, other = self.one, self.other
    #  void QFontComboBox::setDisplayFont(const QString &fontFamily, const
    #      QFont &font)
    one.setDisplayFont('Hello World', QFont('Hello World', 12))
    other.setDisplayFont('abcdefgh', QFont('abcdefgh', 9, 75))

  def test_set_current_font(self) -> None:
    """What 'setCurrentFont' answers."""
    one, other = self.one, self.other
    #  void QFontComboBox::setCurrentFont(const QFont &f)
    one.setCurrentFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.currentFont(), QFont('Hello World', 12, 400, False))
    other.setCurrentFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.currentFont(), QFont('abcdefgh', 9, 75, False))

  def test_made(self) -> None:
    """What a new QFontComboBox answers."""
    #  QFontComboBox::QFontComboBox(QWidget *parent)
    parent = QWidget()
    made = QFontComboBox(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QFontComboBox(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QFontComboBox()

  def test_current_font_changed(self) -> None:
    """What 'currentFontChanged' answers."""
    one, other = self.one, self.other
    #  void QFontComboBox::currentFontChanged(const QFont &f)
    self.assertEmits(
        one.currentFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.currentFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QFontComboBox::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

class TestQFontComboBoxOfQt(TestQFontComboBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
