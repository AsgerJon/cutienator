"""
TestQShaderCode asks each function of QShaderCode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QShaderCode

from tests.charon_test import CharonTest


class TestQShaderCode(CharonTest):
  """The functions of QShaderCode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderCode(
        QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    self.other = QShaderCode()

  def test_shader(self) -> None:
    """What 'shader' answers."""
    one, other = self.one, self.other
    #  QByteArray QShaderCode::shader() const
    self.assertAnswer(one.shader(), QByteArray(b'Hello World'))
    self.assertAnswer(other.shader(), QByteArray(b''))

  def test_entry_point(self) -> None:
    """What 'entryPoint' answers."""
    one, other = self.one, self.other
    #  QByteArray QShaderCode::entryPoint() const
    self.assertAnswer(one.entryPoint(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.entryPoint(), QByteArray(b''))

  def test_set_shader(self) -> None:
    """What 'setShader' answers."""
    one, other = self.one, self.other
    #  void QShaderCode::setShader(const QByteArray &code)
    one.setShader(QByteArray(b'Hello World'))
    other.setShader(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.shader(), QByteArray(b'abcdefgh'))

  def test_set_entry_point(self) -> None:
    """What 'setEntryPoint' answers."""
    one, other = self.one, self.other
    #  void QShaderCode::setEntryPoint(const QByteArray &entry)
    one.setEntryPoint(QByteArray(b'Hello World'))
    self.assertAnswer(one.entryPoint(), QByteArray(b'Hello World'))
    other.setEntryPoint(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.entryPoint(), QByteArray(b'abcdefgh'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QShaderCode &lhs, const QShaderCode &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QShaderCode(
            QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QShaderCode &lhs, const QShaderCode &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QShaderCode(
            QByteArray(b'Hello World'), QByteArray(b'abcdefgh')),
        True)

  def test_made(self) -> None:
    """What a new QShaderCode answers."""
    one, other = self.one, self.other
    #  QShaderCode::QShaderCode()
    made = QShaderCode()
    self.assertAnswer(made.shader(), QByteArray(b''))
    self.assertAnswer(made.entryPoint(), QByteArray(b''))
    #  QShaderCode::QShaderCode(const QByteArray &code, const QByteArray
    #      &entry)
    made = QShaderCode(QByteArray(b'Hello World'), QByteArray(b'abcdefgh'))
    made = QShaderCode(QByteArray(b'abcdefgh'), QByteArray(b'x=1; y=2'))
    self.assertAnswer(made.shader(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.entryPoint(), QByteArray(b'x=1; y=2'))
    #  QShaderCode::QShaderCode(const QShaderCode &other)
    made = QShaderCode(other)
    self.assertAnswer(made.shader(), QByteArray(b''))
    self.assertAnswer(made.entryPoint(), QByteArray(b''))
    made = QShaderCode(one)
