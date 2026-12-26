"""
TestMethod asks each function of Method what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler import QQmlSA
from cutienator.QtQmlCompiler.QQmlSA import Method, SourceLocation

from tests.charon_test import CharonTest


class TestMethod(CharonTest):
  """The functions of Method."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Method()
    self.other = Method()

  def test_method_name(self) -> None:
    """What 'methodName' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::Method::methodName() const
    self.assertAnswer(one.methodName(), '')
    self.assertAnswer(other.methodName(), '')

  def test_source_location(self) -> None:
    """What 'sourceLocation' answers."""
    one, other = self.one, self.other
    #  QQmlSA::SourceLocation QQmlSA::Method::sourceLocation() const
    given = one.sourceLocation()
    self.assertIs(type(given), SourceLocation)
    given = other.sourceLocation()
    self.assertIs(type(given), SourceLocation)

  def test_method_type(self) -> None:
    """What 'methodType' answers."""
    one, other = self.one, self.other
    #  MethodType QQmlSA::Method::methodType() const
    self.assertAnswer(one.methodType(), QQmlSA.MethodType.Signal)
    self.assertAnswer(other.methodType(), QQmlSA.MethodType.Signal)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const Method &lhs, const Method &rhs)
    self.assertAnswer(one == Method(), True)
    self.assertAnswer(other == Method(), True)
    self.assertAnswer(one == Method(), True)
    self.assertAnswer(other == Method(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const Method &lhs, const Method &rhs)
    self.assertAnswer(one != Method(), False)
    self.assertAnswer(other != Method(), False)
    self.assertAnswer(one != Method(), False)
    self.assertAnswer(other != Method(), False)

  def test_made(self) -> None:
    """What a new Method answers."""
    #  QQmlSA::Method::Method()
    made = Method()
    #  QQmlSA::Method::Method(const Method &a0)
    made = Method(Method())
    made = Method(Method())
