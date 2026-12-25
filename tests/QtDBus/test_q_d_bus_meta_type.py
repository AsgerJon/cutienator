"""
TestQDBusMetaType asks each function of QDBusMetaType what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType
from cutienator.QtDBus import QDBusMetaType

from tests.charon_test import CharonTest


class TestQDBusMetaType(CharonTest):
  """The functions of QDBusMetaType."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusMetaType()
    self.other = QDBusMetaType()

  def test_signature_to_meta_type(self) -> None:
    """What 'signatureToMetaType' answers."""
    #  QMetaType QDBusMetaType::signatureToMetaType(const char *signature)
    self.assertAnswer(
        QDBusMetaType.signatureToMetaType('Hello World'), QMetaType())
    self.assertAnswer(
        QDBusMetaType.signatureToMetaType('abcdefgh'), QMetaType())

  def test_type_to_signature(self) -> None:
    """What 'typeToSignature' answers."""
    #  const char *QDBusMetaType::typeToSignature(QMetaType type)
    self.assertAnswer(
        QDBusMetaType.typeToSignature(QMetaType.fromName(b'QString')), 's')
    self.assertAnswer(
        QDBusMetaType.typeToSignature(QMetaType.fromName(b'int')), 'i')

  def test_made(self) -> None:
    """What a new QDBusMetaType answers."""
    one, other = self.one, self.other
    #  QDBusMetaType::QDBusMetaType()
    made = QDBusMetaType()
    #  QDBusMetaType::QDBusMetaType(const QDBusMetaType &other)
    made = QDBusMetaType(other)
    made = QDBusMetaType(one)
