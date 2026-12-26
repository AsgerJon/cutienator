"""
TestQRemoteObjectRegistryHost asks each function of QRemoteObjectRegistryHost
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtRemoteObjects import QRemoteObjectRegistryHost

from tests.charon_test import CharonTest


class TestQRemoteObjectRegistryHost(CharonTest):
  """The functions of QRemoteObjectRegistryHost."""


  def test_made(self) -> None:
    """What a new QRemoteObjectRegistryHost answers."""
    #  QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(const QUrl
    #      &registryAddress, QObject *parent)
    parent = QObject()
    QRemoteObjectRegistryHost(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent)
    parent2 = QObject()
    QRemoteObjectRegistryHost(QUrl('file:///home/me/notes.txt'), parent2)
