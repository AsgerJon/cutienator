"""
TestQFileSystemWatcher asks each function of QFileSystemWatcher what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFileSystemWatcher, QObject, QStringList

from tests.charon_test import CharonTest


class TestQFileSystemWatcher(CharonTest):
  """The functions of QFileSystemWatcher."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFileSystemWatcher()
    self.other = QFileSystemWatcher()

  def test_made(self) -> None:
    """What a new QFileSystemWatcher answers."""
    #  QFileSystemWatcher::QFileSystemWatcher(QObject *parent)
    parent = QObject()
    made = QFileSystemWatcher(parent)
    parent2 = QObject()
    made = QFileSystemWatcher(parent2)
    made = QFileSystemWatcher()
    #  QFileSystemWatcher::QFileSystemWatcher(const QStringList &paths,
    #      QObject *parent)
    parent3 = QObject()
    made = QFileSystemWatcher(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        parent3)
    parent4 = QObject()
    made = QFileSystemWatcher(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']), parent4)
    made = QFileSystemWatcher(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
