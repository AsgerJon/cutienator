"""
TestQQmlFile asks each function of QQmlFile what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QUrl
from cutienator.QtQml import QQmlEngine, QQmlFile

from tests.charon_test import CharonTest


class TestQQmlFile(CharonTest):
  """The functions of QQmlFile."""

  __needed_application__ = QCoreApplication


  def test_made(self) -> None:
    """What a new QQmlFile answers."""
    #  QQmlFile::QQmlFile(QQmlEngine *engine, const QUrl &url)
    engine5 = QQmlEngine()
    QQmlFile(
        engine5, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    engine6 = QQmlEngine()
    QQmlFile(engine6, QUrl('file:///home/me/notes.txt'))
    #  QQmlFile::QQmlFile(QQmlEngine *engine, const QString &url)
    engine7 = QQmlEngine()
    QQmlFile(engine7, 'Hello World')
    engine8 = QQmlEngine()
    QQmlFile(engine8, 'abcdefgh')
