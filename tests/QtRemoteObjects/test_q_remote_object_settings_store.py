"""
TestQRemoteObjectSettingsStore asks each function of
QRemoteObjectSettingsStore what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtRemoteObjects import QRemoteObjectSettingsStore

from tests.charon_test import CharonTest


class TestQRemoteObjectSettingsStore(CharonTest):
  """The functions of QRemoteObjectSettingsStore."""


  def test_made(self) -> None:
    """What a new QRemoteObjectSettingsStore answers."""
    #  QRemoteObjectSettingsStore::QRemoteObjectSettingsStore(QObject
    #      *parent)
    parent = QObject()
    QRemoteObjectSettingsStore(parent)
    parent2 = QObject()
    QRemoteObjectSettingsStore(parent2)
