"""
TestQWebEngineSettings asks each function of QWebEngineSettings what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineProfile, QWebEngineSettings

from tests.charon_test import CharonTest


class TestQWebEngineSettings(CharonTest):
  """The functions of QWebEngineSettings."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWebEngineProfile()
    otherHolder = self.otherHolder = QWebEngineProfile()
    self.one = oneHolder.settings()
    self.other = otherHolder.settings()

  def test_font_size(self) -> None:
    """What 'fontSize' answers."""
    one, other = self.one, self.other
    #  int QWebEngineSettings::fontSize(FontSize type) const
    self.assertAnswer(
        one.fontSize(QWebEngineSettings.FontSize.MinimumLogicalFontSize), 6)
    self.assertAnswer(
        other.fontSize(QWebEngineSettings.FontSize.DefaultFixedFontSize), 13)

  def test_test_attribute(self) -> None:
    """What 'testAttribute' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineSettings::testAttribute(WebAttribute attr) const
    self.assertAnswer(
        one.testAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled),
        True)
    self.assertAnswer(
        other.testAttribute(
            QWebEngineSettings.WebAttribute.TrimAccessibilityIdentifiers),
        False)
    self.assertAnswer(
        one.testAttribute(
            QWebEngineSettings.WebAttribute.FocusOnNavigationEnabled),
        False)
    self.assertAnswer(
        other.testAttribute(QWebEngineSettings.WebAttribute.PluginsEnabled),
        False)

  def test_default_text_encoding(self) -> None:
    """What 'defaultTextEncoding' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineSettings::defaultTextEncoding() const
    self.assertAnswer(one.defaultTextEncoding(), 'ISO-8859-1')
    self.assertAnswer(other.defaultTextEncoding(), 'ISO-8859-1')

  def test_unknown_url_scheme_policy(self) -> None:
    """What 'unknownUrlSchemePolicy' answers."""
    one, other = self.one, self.other
    #  UnknownUrlSchemePolicy QWebEngineSettings::unknownUrlSchemePolicy()
    #      const
    self.assertAnswer(
        one.unknownUrlSchemePolicy(),
        QWebEngineSettings.UnknownUrlSchemePolicy
        .AllowUnknownUrlSchemesFromUserInteraction)
    self.assertAnswer(
        other.unknownUrlSchemePolicy(),
        QWebEngineSettings.UnknownUrlSchemePolicy
        .AllowUnknownUrlSchemesFromUserInteraction)

  def test_image_animation_policy(self) -> None:
    """What 'imageAnimationPolicy' answers."""
    one, other = self.one, self.other
    #  ImageAnimationPolicy QWebEngineSettings::imageAnimationPolicy() const
    self.assertAnswer(
        one.imageAnimationPolicy(),
        QWebEngineSettings.ImageAnimationPolicy.Allow)
    self.assertAnswer(
        other.imageAnimationPolicy(),
        QWebEngineSettings.ImageAnimationPolicy.Allow)

  def test_set_font_family(self) -> None:
    """What 'setFontFamily' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::setFontFamily(FontFamily which, const QString
    #      &family)
    one.setFontFamily(QWebEngineSettings.FontFamily.FixedFont, 'Hello World')
    other.setFontFamily(
        QWebEngineSettings.FontFamily.PictographFont, 'abcdefgh')

  def test_set_font_size(self) -> None:
    """What 'setFontSize' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::setFontSize(FontSize type, int size)
    one.setFontSize(QWebEngineSettings.FontSize.MinimumLogicalFontSize, 2)
    other.setFontSize(QWebEngineSettings.FontSize.DefaultFixedFontSize, 3)

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::setAttribute(WebAttribute attr, bool on)
    one.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
    other.setAttribute(
        QWebEngineSettings.WebAttribute.TrimAccessibilityIdentifiers, False)

  def test_set_default_text_encoding(self) -> None:
    """What 'setDefaultTextEncoding' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::setDefaultTextEncoding(const QString
    #      &encoding)
    one.setDefaultTextEncoding('Hello World')
    self.assertAnswer(one.defaultTextEncoding(), 'Hello World')
    other.setDefaultTextEncoding('abcdefgh')
    self.assertAnswer(other.defaultTextEncoding(), 'abcdefgh')

  def test_set_unknown_url_scheme_policy(self) -> None:
    """What 'setUnknownUrlSchemePolicy' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::setUnknownUrlSchemePolicy(
    #      UnknownUrlSchemePolicy policy)
    one.setUnknownUrlSchemePolicy(
        QWebEngineSettings.UnknownUrlSchemePolicy.DisallowUnknownUrlSchemes)
    self.assertAnswer(
        one.unknownUrlSchemePolicy(),
        QWebEngineSettings.UnknownUrlSchemePolicy.DisallowUnknownUrlSchemes)
    other.setUnknownUrlSchemePolicy(
        QWebEngineSettings.UnknownUrlSchemePolicy.AllowAllUnknownUrlSchemes)
    self.assertAnswer(
        other.unknownUrlSchemePolicy(),
        QWebEngineSettings.UnknownUrlSchemePolicy.AllowAllUnknownUrlSchemes)

  def test_set_image_animation_policy(self) -> None:
    """What 'setImageAnimationPolicy' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::setImageAnimationPolicy(ImageAnimationPolicy
    #      policy)
    one.setImageAnimationPolicy(
        QWebEngineSettings.ImageAnimationPolicy.Allow)
    other.setImageAnimationPolicy(
        QWebEngineSettings.ImageAnimationPolicy.Disallow)
    self.assertAnswer(
        other.imageAnimationPolicy(),
        QWebEngineSettings.ImageAnimationPolicy.Disallow)

  def test_reset_font_family(self) -> None:
    """What 'resetFontFamily' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::resetFontFamily(FontFamily which)
    one.resetFontFamily(QWebEngineSettings.FontFamily.FixedFont)
    other.resetFontFamily(QWebEngineSettings.FontFamily.PictographFont)

  def test_reset_font_size(self) -> None:
    """What 'resetFontSize' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::resetFontSize(FontSize type)
    one.resetFontSize(QWebEngineSettings.FontSize.MinimumLogicalFontSize)
    other.resetFontSize(QWebEngineSettings.FontSize.DefaultFixedFontSize)

  def test_reset_attribute(self) -> None:
    """What 'resetAttribute' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::resetAttribute(WebAttribute attr)
    one.resetAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled)
    other.resetAttribute(
        QWebEngineSettings.WebAttribute.TrimAccessibilityIdentifiers)

  def test_reset_unknown_url_scheme_policy(self) -> None:
    """What 'resetUnknownUrlSchemePolicy' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::resetUnknownUrlSchemePolicy()
    one.resetUnknownUrlSchemePolicy()
    other.resetUnknownUrlSchemePolicy()

  def test_reset_image_animation_policy(self) -> None:
    """What 'resetImageAnimationPolicy' answers."""
    one, other = self.one, self.other
    #  void QWebEngineSettings::resetImageAnimationPolicy()
    one.resetImageAnimationPolicy()
    other.resetImageAnimationPolicy()
