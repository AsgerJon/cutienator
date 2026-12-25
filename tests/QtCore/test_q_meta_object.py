"""
TestQMetaObject asks each function of QMetaObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QMetaObject

from tests.charon_test import CharonTest


class TestQMetaObject(CharonTest):
  """The functions of QMetaObject."""


  def test_normalized_signature(self) -> None:
    """What 'normalizedSignature' answers."""
    #  QByteArray QMetaObject::normalizedSignature(const char *method)
    self.assertAnswer(
        QMetaObject.normalizedSignature('Hello World'),
        QByteArray(b'Hello World'))
    self.assertAnswer(
        QMetaObject.normalizedSignature('abcdefgh'), QByteArray(b'abcdefgh'))

  def test_normalized_type(self) -> None:
    """What 'normalizedType' answers."""
    #  QByteArray QMetaObject::normalizedType(const char *type)
    self.assertAnswer(
        QMetaObject.normalizedType('Hello World'),
        QByteArray(b'Hello World'))
    self.assertAnswer(
        QMetaObject.normalizedType('abcdefgh'), QByteArray(b'abcdefgh'))
