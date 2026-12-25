"""
TestQCompass asks each function of QCompass what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QCompass

from tests.charon_test import CharonTest


class TestQCompass(CharonTest):
  """The functions of QCompass."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCompass()
    self.other = QCompass()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCompass::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCompass.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCompass.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCompass.tr('Hello World'), 'Hello World')
    self.assertAnswer(QCompass.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCompass::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QCompassReading *QCompass::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_made(self) -> None:
    """What a new QCompass answers."""
    #  QCompass::QCompass(QObject *parent)
    parent = QObject()
    made = QCompass(parent)
    parent2 = QObject()
    made = QCompass(parent2)
    made = QCompass()
