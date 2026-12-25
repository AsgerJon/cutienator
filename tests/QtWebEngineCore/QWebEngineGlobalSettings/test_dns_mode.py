"""
TestDnsMode asks each function of DnsMode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore.QWebEngineGlobalSettings import DnsMode

from tests.charon_test import CharonTest


class TestDnsMode(CharonTest):
  """The functions of DnsMode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DnsMode()
    self.other = DnsMode()

  def test_made(self) -> None:
    """What a new DnsMode answers."""
    one, other = self.one, self.other
    #  QWebEngineGlobalSettings::DnsMode::DnsMode()
    made = DnsMode()
    #  QWebEngineGlobalSettings::DnsMode::DnsMode(const
    #      QWebEngineGlobalSettings::DnsMode &other)
    made = DnsMode(other)
    made = DnsMode(one)
