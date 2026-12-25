"""
TestQPalette asks each function of QPalette what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QPalette

from tests.charon_test import CharonTest


class TestQPalette(CharonTest):
  """The functions of QPalette."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPalette(QColor(12, 34, 56))
    self.other = QPalette(QColor(200, 100, 50))

  def test_current_color_group(self) -> None:
    """What 'currentColorGroup' answers."""
    one, other = self.one, self.other
    #  ColorGroup QPalette::currentColorGroup() const
    self.assertAnswer(one.currentColorGroup(), QPalette.ColorGroup.Active)
    self.assertAnswer(other.currentColorGroup(), QPalette.ColorGroup.Active)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  const QColor &QPalette::color(ColorGroup cg, ColorRole cr) const
    self.assertAnswer(
        one.color(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button),
        QColor(12, 34, 56, 255))
    self.assertAnswer(
        other.color(QPalette.ColorGroup.All, QPalette.ColorRole.Accent),
        QColor(255, 255, 255, 255))
    #  const QColor &QPalette::color(ColorRole cr) const
    self.assertAnswer(
        one.color(QPalette.ColorRole.Button), QColor(12, 34, 56, 255))
    self.assertAnswer(
        other.color(QPalette.ColorRole.Accent), QColor(255, 255, 255, 255))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::brush(ColorGroup cg, ColorRole cr) const
    self.assertAnswer(
        one.brush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.brush(QPalette.ColorGroup.All, QPalette.ColorRole.Accent),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    #  const QBrush &QPalette::brush(ColorRole cr) const
    self.assertAnswer(
        one.brush(QPalette.ColorRole.Button),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.brush(QPalette.ColorRole.Accent),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))

  def test_is_brush_set(self) -> None:
    """What 'isBrushSet' answers."""
    one, other = self.one, self.other
    #  bool QPalette::isBrushSet(ColorGroup cg, ColorRole cr) const
    self.assertAnswer(
        one.isBrushSet(
            QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button),
        True)
    self.assertAnswer(
        other.isBrushSet(QPalette.ColorGroup.All, QPalette.ColorRole.Accent),
        False)
    self.assertAnswer(
        one.isBrushSet(
            QPalette.ColorGroup.Current, QPalette.ColorRole.Shadow),
        True)
    self.assertAnswer(
        other.isBrushSet(
            QPalette.ColorGroup.Inactive, QPalette.ColorRole.ButtonText),
        True)

  def test_is_equal(self) -> None:
    """What 'isEqual' answers."""
    one, other = self.one, self.other
    #  bool QPalette::isEqual(ColorGroup cr1, ColorGroup cr2) const
    self.assertAnswer(
        one.isEqual(QPalette.ColorGroup.Disabled, QPalette.ColorGroup.All),
        False)
    self.assertAnswer(
        other.isEqual(QPalette.ColorGroup.All, QPalette.ColorGroup.Current),
        True)
    self.assertAnswer(
        one.isEqual(
            QPalette.ColorGroup.Current, QPalette.ColorGroup.Inactive),
        True)
    self.assertAnswer(
        other.isEqual(
            QPalette.ColorGroup.Inactive, QPalette.ColorGroup.Disabled),
        False)

  def test_window_text(self) -> None:
    """What 'windowText' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::windowText() const
    self.assertAnswer(
        one.windowText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.windowText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::button() const
    self.assertAnswer(
        one.button(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.button(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))

  def test_light(self) -> None:
    """What 'light' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::light() const
    self.assertAnswer(
        one.light(), QBrush(QColor(18, 51, 84, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.light(),
        QBrush(
            QColor.fromRgba64(65535, 40478, 27949, 65535), Qt.BrushStyle(1)))

  def test_dark(self) -> None:
    """What 'dark' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::dark() const
    self.assertAnswer(
        one.dark(), QBrush(QColor(6, 17, 28, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.dark(), QBrush(QColor(100, 50, 25, 255), Qt.BrushStyle(1)))

  def test_mid(self) -> None:
    """What 'mid' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::mid() const
    self.assertAnswer(
        one.mid(),
        QBrush(QColor.fromRgba64(2056, 5825, 9594, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.mid(),
        QBrush(
            QColor.fromRgba64(34266, 17133, 8567, 65535), Qt.BrushStyle(1)))

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::text() const
    self.assertAnswer(
        one.text(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.text(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_base(self) -> None:
    """What 'base' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::base() const
    self.assertAnswer(
        one.base(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.base(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))

  def test_alternate_base(self) -> None:
    """What 'alternateBase' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::alternateBase() const
    self.assertAnswer(
        one.alternateBase(),
        QBrush(QColor(6, 17, 28, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.alternateBase(),
        QBrush(QColor(227, 177, 152, 255), Qt.BrushStyle(1)))

  def test_tool_tip_base(self) -> None:
    """What 'toolTipBase' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::toolTipBase() const
    self.assertAnswer(
        one.toolTipBase(),
        QBrush(QColor(255, 255, 220, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.toolTipBase(),
        QBrush(QColor(255, 255, 220, 255), Qt.BrushStyle(1)))

  def test_tool_tip_text(self) -> None:
    """What 'toolTipText' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::toolTipText() const
    self.assertAnswer(
        one.toolTipText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.toolTipText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::window() const
    self.assertAnswer(
        one.window(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.window(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))

  def test_midlight(self) -> None:
    """What 'midlight' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::midlight() const
    self.assertAnswer(
        one.midlight(), QBrush(QColor(15, 42, 70, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.midlight(),
        QBrush(QColor(227, 129, 79, 255), Qt.BrushStyle(1)))

  def test_bright_text(self) -> None:
    """What 'brightText' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::brightText() const
    self.assertAnswer(
        one.brightText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.brightText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))

  def test_button_text(self) -> None:
    """What 'buttonText' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::buttonText() const
    self.assertAnswer(
        one.buttonText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.buttonText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_shadow(self) -> None:
    """What 'shadow' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::shadow() const
    self.assertAnswer(
        one.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_highlight(self) -> None:
    """What 'highlight' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::highlight() const
    self.assertAnswer(
        one.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))

  def test_highlighted_text(self) -> None:
    """What 'highlightedText' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::highlightedText() const
    self.assertAnswer(
        one.highlightedText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.highlightedText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))

  def test_link(self) -> None:
    """What 'link' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::link() const
    self.assertAnswer(
        one.link(), QBrush(QColor(0, 0, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.link(), QBrush(QColor(0, 0, 255, 255), Qt.BrushStyle(1)))

  def test_link_visited(self) -> None:
    """What 'linkVisited' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::linkVisited() const
    self.assertAnswer(
        one.linkVisited(),
        QBrush(QColor(255, 0, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.linkVisited(),
        QBrush(QColor(255, 0, 255, 255), Qt.BrushStyle(1)))

  def test_placeholder_text(self) -> None:
    """What 'placeholderText' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::placeholderText() const
    self.assertAnswer(
        one.placeholderText(),
        QBrush(QColor(255, 255, 255, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.placeholderText(),
        QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))

  def test_accent(self) -> None:
    """What 'accent' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPalette::accent() const
    self.assertAnswer(
        one.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.accent(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))

  def test_is_copy_of(self) -> None:
    """What 'isCopyOf' answers."""
    one, other = self.one, self.other
    #  bool QPalette::isCopyOf(const QPalette &p) const
    self.assertAnswer(one.isCopyOf(other), False)
    self.assertAnswer(other.isCopyOf(one), False)
    self.assertAnswer(one.isCopyOf(one), True)
    self.assertAnswer(other.isCopyOf(QPalette(QColor(12, 34, 56))), False)

  def test_resolve(self) -> None:
    """What 'resolve' answers."""
    one, other = self.one, self.other
    #  QPalette QPalette::resolve(const QPalette &other) const
    given = one.resolve(other)
    self.assertIs(type(given), QPalette)
    self.assertAnswer(
        given.windowText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.button(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.light(), QBrush(QColor(18, 51, 84, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.dark(), QBrush(QColor(6, 17, 28, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.mid(),
        QBrush(QColor.fromRgba64(2056, 5825, 9594, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.text(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.base(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.alternateBase(),
        QBrush(QColor(6, 17, 28, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.window(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.midlight(), QBrush(QColor(15, 42, 70, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.buttonText(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.placeholderText(),
        QBrush(QColor(255, 255, 255, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(given.resolveMask(), 8953155930363465727)
    given = other.resolve(one)
    self.assertIs(type(given), QPalette)
    self.assertAnswer(
        given.button(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.light(),
        QBrush(
            QColor.fromRgba64(65535, 40478, 27949, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.dark(), QBrush(QColor(100, 50, 25, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.mid(),
        QBrush(
            QColor.fromRgba64(34266, 17133, 8567, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.alternateBase(),
        QBrush(QColor(227, 177, 152, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.window(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.midlight(),
        QBrush(QColor(227, 129, 79, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.placeholderText(),
        QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.accent(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(given.resolveMask(), 8953155930363465727)

  def test_resolve_mask(self) -> None:
    """What 'resolveMask' answers."""
    one, other = self.one, self.other
    #  ResolveMask QPalette::resolveMask() const
    self.assertAnswer(one.resolveMask(), 8953155930363465727)
    self.assertAnswer(other.resolveMask(), 8953155930363465727)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QPalette::setColor(ColorGroup cg, ColorRole cr, const QColor
    #      &color)
    one.setColor(
        QPalette.ColorGroup.Disabled,
        QPalette.ColorRole.Button,
        QColor(12, 34, 56))
    other.setColor(
        QPalette.ColorGroup.All,
        QPalette.ColorRole.Accent,
        QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.accent(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    #  void QPalette::setColor(ColorRole cr, const QColor &color)
    one.setColor(QPalette.ColorRole.Button, QColor(12, 34, 56))
    other.setColor(QPalette.ColorRole.Accent, QColor(200, 100, 50, 128))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QPalette::setBrush(ColorRole cr, const QBrush &brush)
    one.setBrush(QPalette.ColorRole.Button, QBrush(QColor(12, 34, 56)))
    other.setBrush(
        QPalette.ColorRole.Accent,
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.accent(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    #  void QPalette::setBrush(ColorGroup cg, ColorRole cr, const QBrush
    #      &brush)
    one.setBrush(
        QPalette.ColorGroup.Disabled,
        QPalette.ColorRole.Button,
        QBrush(QColor(12, 34, 56)))
    other.setBrush(
        QPalette.ColorGroup.All,
        QPalette.ColorRole.Accent,
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))

  def test_set_color_group(self) -> None:
    """What 'setColorGroup' answers."""
    one, other = self.one, self.other
    #  void QPalette::setColorGroup(ColorGroup cr, const QBrush &windowText,
    #      const QBrush &button, const QBrush &light, const QBrush &dark,
    #      const QBrush &mid, const QBrush &text, const QBrush &bright_text,
    #      const QBrush &base, const QBrush &window)
    one.setColorGroup(
        QPalette.ColorGroup.Disabled,
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)))
    other.setColorGroup(
        QPalette.ColorGroup.All,
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.windowText(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.button(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.light(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.dark(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.mid(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.text(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.base(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.alternateBase(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.window(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.midlight(), QBrush(QColor(106, 67, 53, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.brightText(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        other.buttonText(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QPalette::operator==(const QPalette &p) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPalette(QColor(12, 34, 56)), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QPalette::operator!=(const QPalette &p) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPalette(QColor(12, 34, 56)), True)

  def test_made(self) -> None:
    """What a new QPalette answers."""
    one, other = self.one, self.other
    #  QPalette::QPalette()
    made = QPalette()
    self.assertAnswer(
        made.windowText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(239, 239, 239, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(),
        QBrush(
            QColor.fromRgba64(40948, 40948, 40948, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(),
        QBrush(
            QColor.fromRgba64(47248, 47248, 47248, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(247, 247, 247, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(239, 239, 239, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(),
        QBrush(
            QColor.fromRgba64(51972, 51972, 51972, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.shadow(),
        QBrush(
            QColor.fromRgba64(30331, 30331, 30331, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.highlight(),
        QBrush(QColor(48, 140, 198, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(48, 140, 198, 255), Qt.BrushStyle(1)))
    self.assertAnswer(made.cacheKey(), 4294967443)
    self.assertAnswer(made.resolveMask(), 0)
    #  QPalette::QPalette(const QColor &button)
    made = QPalette(QColor(12, 34, 56))
    made = QPalette(QColor(200, 100, 50, 128))
    self.assertAnswer(
        made.windowText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(),
        QBrush(
            QColor.fromRgba64(65535, 40478, 27949, 32896), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(100, 50, 25, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(),
        QBrush(
            QColor.fromRgba64(34266, 17133, 8567, 32896), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(227, 177, 152, 191), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(227, 129, 79, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    #  QPalette::QPalette(Qt::GlobalColor button)
    made = QPalette(Qt.GlobalColor.color1)
    self.assertAnswer(
        made.button(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    made = QPalette(Qt.GlobalColor.transparent)
    self.assertAnswer(
        made.button(), QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(), QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(), QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(), QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(0, 0, 0, 0), Qt.BrushStyle(1)))
    #  QPalette::QPalette(const QColor &button, const QColor &window)
    made = QPalette(QColor(12, 34, 56), QColor(200, 100, 50, 128))
    self.assertAnswer(
        made.windowText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(133, 144, 155, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    made = QPalette(QColor(200, 100, 50, 128), QColor(0, 255, 127))
    self.assertAnswer(
        made.windowText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(),
        QBrush(
            QColor.fromRgba64(65535, 40478, 27949, 32896), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(100, 50, 25, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(),
        QBrush(
            QColor.fromRgba64(34266, 17133, 8567, 32896), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(227, 177, 152, 191), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(227, 129, 79, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    #  QPalette::QPalette(const QBrush &windowText, const QBrush &button,
    #      const QBrush &light, const QBrush &dark, const QBrush &mid, const
    #      QBrush &text, const QBrush &bright_text, const QBrush &base, const
    #      QBrush &window)
    made = QPalette(
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        made.windowText(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.light(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.mid(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.base(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(106, 67, 53, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.brightText(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(200, 100, 50, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(),
        QBrush(
            QColor.fromRgba64(36197, 18099, 9049, 65535), Qt.BrushStyle(1)))
    made = QPalette(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
        QBrush(QColor(12, 34, 56)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        made.windowText(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.light(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.text(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(106, 67, 53, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.brightText(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(12, 34, 56, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(),
        QBrush(
            QColor.fromRgba64(2172, 6153, 10135, 65535), Qt.BrushStyle(1)))
    #  QPalette::QPalette(const QColor &windowText, const QColor &window,
    #      const QColor &light, const QColor &dark, const QColor &mid, const
    #      QColor &text, const QColor &base)
    made = QPalette(
        QColor(12, 34, 56),
        QColor(200, 100, 50, 128),
        QColor(0, 255, 127),
        QColor(12, 34, 56),
        QColor(200, 100, 50, 128),
        QColor(0, 255, 127),
        QColor(12, 34, 56))
    self.assertAnswer(
        made.windowText(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(), QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(106, 67, 53, 191), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(100, 177, 88, 191), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.brightText(),
        QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(),
        QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(made.resolveMask(), 3765006685730312191)
    made = QPalette(
        QColor(200, 100, 50, 128),
        QColor(0, 255, 127),
        QColor(12, 34, 56),
        QColor(200, 100, 50, 128),
        QColor(0, 255, 127),
        QColor(12, 34, 56),
        QColor(200, 100, 50, 128))
    self.assertAnswer(
        made.windowText(),
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(), QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(100, 177, 88, 191), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(0, 255, 127, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(6, 144, 91, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.brightText(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(made.resolveMask(), 3765006685730312191)
    #  QPalette::QPalette(const QPalette &palette)
    made = QPalette(other)
    self.assertAnswer(
        made.windowText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.button(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.light(),
        QBrush(
            QColor.fromRgba64(65535, 40478, 27949, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.dark(), QBrush(QColor(100, 50, 25, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.mid(),
        QBrush(
            QColor.fromRgba64(34266, 17133, 8567, 65535), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.text(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.base(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.alternateBase(),
        QBrush(QColor(227, 177, 152, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.window(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.midlight(), QBrush(QColor(227, 129, 79, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.buttonText(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.placeholderText(),
        QBrush(QColor(0, 0, 0, 127), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.accent(), QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    made = QPalette(one)
