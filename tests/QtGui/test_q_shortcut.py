"""
TestQShortcut asks each function of QShortcut what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, Qt
from cutienator.QtGui import QGuiApplication, QKeySequence, QShortcut

from tests.charon_test import CharonTest


class TestQShortcut(CharonTest):
  """The functions of QShortcut."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QShortcut::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QShortcut.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QShortcut.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QShortcut.tr('Hello World'), 'Hello World')
    self.assertAnswer(QShortcut.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_made(self) -> None:
    """What a new QShortcut answers."""
    #  QShortcut::QShortcut(QObject *parent)
    parent7 = QObject()
    QShortcut(parent7)
    parent8 = QObject()
    QShortcut(parent8)
    #  QShortcut::QShortcut(const QKeySequence &key, QObject *parent, const
    #      char *member, const char *ambiguousMember, Qt::ShortcutContext
    #      context)
    parent9 = QObject()
    QShortcut(
        QKeySequence('Ctrl+A'),
        parent9,
        'Hello World',
        'abcdefgh',
        Qt.ShortcutContext.WindowShortcut)
    parent10 = QObject()
    QShortcut(
        QKeySequence('Alt+F4'),
        parent10,
        'abcdefgh',
        'x=1; y=2',
        Qt.ShortcutContext.WidgetWithChildrenShortcut)
    parent11 = QObject()
    QShortcut(QKeySequence('Ctrl+A'), parent11)
    parent12 = QObject()
    QShortcut(QKeySequence('Ctrl+A'), parent12, 'Hello World')
    parent13 = QObject()
    QShortcut(QKeySequence('Ctrl+A'), parent13, 'Hello World', 'abcdefgh')
    #  QShortcut::QShortcut(QKeySequence::StandardKey key, QObject *parent,
    #      const char *member, const char *ambiguousMember,
    #      Qt::ShortcutContext context)
    parent14 = QObject()
    QShortcut(
        QKeySequence.StandardKey.HelpContents,
        parent14,
        'Hello World',
        'abcdefgh',
        Qt.ShortcutContext.WindowShortcut)
    parent15 = QObject()
    QShortcut(
        QKeySequence.StandardKey.Cancel,
        parent15,
        'abcdefgh',
        'x=1; y=2',
        Qt.ShortcutContext.WidgetWithChildrenShortcut)
    parent16 = QObject()
    QShortcut(QKeySequence.StandardKey.HelpContents, parent16)
    parent17 = QObject()
    QShortcut(QKeySequence.StandardKey.HelpContents, parent17, 'Hello World')
    parent18 = QObject()
    QShortcut(
        QKeySequence.StandardKey.HelpContents,
        parent18,
        'Hello World',
        'abcdefgh')
