"""
TestQPlatformBackingStoreRhiConfig asks each function of
QPlatformBackingStoreRhiConfig what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPlatformBackingStoreRhiConfig

from tests.charon_test import CharonTest


class TestQPlatformBackingStoreRhiConfig(CharonTest):
  """The functions of QPlatformBackingStoreRhiConfig."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlatformBackingStoreRhiConfig(
        QPlatformBackingStoreRhiConfig.Api.Metal)
    self.other = QPlatformBackingStoreRhiConfig()

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPlatformBackingStoreRhiConfig::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), False)

  def test_api(self) -> None:
    """What 'api' answers."""
    one, other = self.one, self.other
    #  Api QPlatformBackingStoreRhiConfig::api() const
    self.assertAnswer(one.api(), QPlatformBackingStoreRhiConfig.Api.Metal)
    self.assertAnswer(other.api(), QPlatformBackingStoreRhiConfig.Api.Null)

  def test_is_debug_layer_enabled(self) -> None:
    """What 'isDebugLayerEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPlatformBackingStoreRhiConfig::isDebugLayerEnabled() const
    self.assertAnswer(one.isDebugLayerEnabled(), False)
    self.assertAnswer(other.isDebugLayerEnabled(), False)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QPlatformBackingStoreRhiConfig::setEnabled(bool enable)
    one.setEnabled(True)
    other.setEnabled(False)

  def test_set_api(self) -> None:
    """What 'setApi' answers."""
    one, other = self.one, self.other
    #  void QPlatformBackingStoreRhiConfig::setApi(Api api)
    one.setApi(QPlatformBackingStoreRhiConfig.Api.Metal)
    other.setApi(QPlatformBackingStoreRhiConfig.Api.Null)

  def test_set_debug_layer(self) -> None:
    """What 'setDebugLayer' answers."""
    one, other = self.one, self.other
    #  void QPlatformBackingStoreRhiConfig::setDebugLayer(bool enable)
    one.setDebugLayer(True)
    self.assertAnswer(one.isDebugLayerEnabled(), True)
    other.setDebugLayer(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlatformBackingStoreRhiConfig &a, const
    #      QPlatformBackingStoreRhiConfig &b)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QPlatformBackingStoreRhiConfig(
            QPlatformBackingStoreRhiConfig.Api.Metal),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlatformBackingStoreRhiConfig &a, const
    #      QPlatformBackingStoreRhiConfig &b)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QPlatformBackingStoreRhiConfig(
            QPlatformBackingStoreRhiConfig.Api.Metal),
        True)

  def test_made(self) -> None:
    """What a new QPlatformBackingStoreRhiConfig answers."""
    one, other = self.one, self.other
    #  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig()
    made = QPlatformBackingStoreRhiConfig()
    self.assertAnswer(made.isEnabled(), False)
    self.assertAnswer(made.api(), QPlatformBackingStoreRhiConfig.Api.Null)
    #  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(Api
    #      api)
    made = QPlatformBackingStoreRhiConfig(
        QPlatformBackingStoreRhiConfig.Api.Metal)
    made = QPlatformBackingStoreRhiConfig(
        QPlatformBackingStoreRhiConfig.Api.Null)
    self.assertAnswer(made.api(), QPlatformBackingStoreRhiConfig.Api.Null)
    #  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(const
    #      QPlatformBackingStoreRhiConfig &other)
    made = QPlatformBackingStoreRhiConfig(other)
    self.assertAnswer(made.isEnabled(), False)
    self.assertAnswer(made.api(), QPlatformBackingStoreRhiConfig.Api.Null)
    made = QPlatformBackingStoreRhiConfig(one)
