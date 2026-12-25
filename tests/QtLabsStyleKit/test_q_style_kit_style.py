"""
TestQStyleKitStyle asks each function of QStyleKitStyle what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QStringList, Qt
from cutienator.QtGui import QBrush, QColor, QPalette
from cutienator.QtLabsStyleKit import QStyleKitStyle
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQStyleKitStyle(CharonTest):
  """The functions of QStyleKitStyle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleKitStyle()
    self.other = QStyleKitStyle()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStyleKitStyle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStyleKitStyle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStyleKitStyle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStyleKitStyle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStyleKitStyle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStyleKitStyle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_style_path(self) -> None:
    """What 'stylePath' answers."""
    one, other = self.one, self.other
    #  QString QStyleKitStyle::stylePath() const
    self.assertAnswer(one.stylePath(), '')
    self.assertAnswer(other.stylePath(), '')

  def test_theme_name(self) -> None:
    """What 'themeName' answers."""
    one, other = self.one, self.other
    #  QString QStyleKitStyle::themeName() const
    self.assertAnswer(one.themeName(), '')
    self.assertAnswer(other.themeName(), '')

  def test_available_theme_names(self) -> None:
    """What 'availableThemeNames' answers."""
    one, other = self.one, self.other
    #  QStringList QStyleKitStyle::availableThemeNames() const
    self.assertAnswer(one.availableThemeNames(), QStringList([]))
    self.assertAnswer(other.availableThemeNames(), QStringList([]))

  def test_custom_theme_names(self) -> None:
    """What 'customThemeNames' answers."""
    one, other = self.one, self.other
    #  QStringList QStyleKitStyle::customThemeNames() const
    self.assertAnswer(one.customThemeNames(), QStringList([]))
    self.assertAnswer(other.customThemeNames(), QStringList([]))

  def test_standard_palette(self) -> None:
    """What 'standardPalette' answers."""
    one, other = self.one, self.other
    #  QPalette QStyleKitStyle::standardPalette() const
    given = one.standardPalette()
    self.assertIs(type(given), QPalette)
    self.assertAnswer(
        given.button(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.dark(), QBrush(QColor(106, 104, 100, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.mid(), QBrush(QColor(160, 160, 164, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.alternateBase(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.window(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.midlight(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.placeholderText(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(given.resolveMask(), 3765006685730312191)
    given = other.standardPalette()
    self.assertIs(type(given), QPalette)
    self.assertAnswer(
        given.button(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.dark(), QBrush(QColor(106, 104, 100, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.mid(), QBrush(QColor(160, 160, 164, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.alternateBase(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.window(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.midlight(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.placeholderText(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(given.resolveMask(), 3765006685730312191)

  def test_set_style_path(self) -> None:
    """What 'setStylePath' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::setStylePath(const QString &filePath)
    one.setStylePath('Hello World')
    self.assertAnswer(one.stylePath(), 'Hello World')
    self.assertEqual(len(one.children()), 1)
    other.setStylePath('abcdefgh')
    self.assertAnswer(other.stylePath(), 'abcdefgh')
    self.assertEqual(len(other.children()), 1)

  def test_set_theme_name(self) -> None:
    """What 'setThemeName' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::setThemeName(const QString &themeName)
    one.setThemeName('Hello World')
    other.setThemeName('abcdefgh')

  def test_made(self) -> None:
    """What a new QStyleKitStyle answers."""
    #  QStyleKitStyle::QStyleKitStyle()
    made = QStyleKitStyle()
    #  QStyleKitStyle::QStyleKitStyle(const QString &filePath)
    made = QStyleKitStyle('Hello World')
    self.assertAnswer(made.stylePath(), 'Hello World')
    self.assertEqual(len(made.children()), 1)
    made = QStyleKitStyle('abcdefgh')
    self.assertAnswer(made.stylePath(), 'abcdefgh')
    self.assertEqual(len(made.children()), 1)

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::polish(QWidget *widget)
    widget = QWidget()
    one.polish(widget)
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    other.polish(widget2)
    self.assertEqual(len(other.children()), 3)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    widget2 = QWidget()
    other.unpolish(widget2)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QStyleKitStyle::eventFilter(QObject *watched, QEvent *event)
    watched = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched, event), False)
    watched2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched2, event), False)
    watched3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched3, event), False)
    watched4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched4, event), False)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QStyleKitStyle::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_style_path_changed(self) -> None:
    """What 'stylePathChanged' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::stylePathChanged(const QString &stylePath)
    self.assertEmits(
        one.stylePathChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.stylePathChanged, ('abcdefgh',), ('abcdefgh',))

  def test_theme_name_changed(self) -> None:
    """What 'themeNameChanged' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::themeNameChanged(const QString &themeName)
    self.assertEmits(
        one.themeNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.themeNameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_available_theme_names_changed(self) -> None:
    """What 'availableThemeNamesChanged' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::availableThemeNamesChanged(const QStringList
    #      &availableThemeNames)
    self.assertEmits(
        one.availableThemeNamesChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.availableThemeNamesChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_custom_theme_names_changed(self) -> None:
    """What 'customThemeNamesChanged' answers."""
    one, other = self.one, self.other
    #  void QStyleKitStyle::customThemeNamesChanged(const QStringList
    #      &customThemeNames)
    self.assertEmits(
        one.customThemeNamesChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.customThemeNamesChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))
