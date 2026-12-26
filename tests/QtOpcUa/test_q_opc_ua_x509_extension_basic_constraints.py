"""
TestQOpcUaX509ExtensionBasicConstraints asks each function of
QOpcUaX509ExtensionBasicConstraints what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509ExtensionBasicConstraints

from tests.charon_test import CharonTest


class TestQOpcUaX509ExtensionBasicConstraints(CharonTest):
  """The functions of QOpcUaX509ExtensionBasicConstraints."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509ExtensionBasicConstraints()
    self.other = QOpcUaX509ExtensionBasicConstraints()

  def test_ca(self) -> None:
    """What 'ca' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionBasicConstraints::ca() const
    self.assertAnswer(one.ca(), False)
    self.assertAnswer(other.ca(), False)

  def test_path_length(self) -> None:
    """What 'pathLength' answers."""
    one, other = self.one, self.other
    #  int QOpcUaX509ExtensionBasicConstraints::pathLength() const
    self.assertAnswer(one.pathLength(), -1)
    self.assertAnswer(other.pathLength(), -1)

  def test_set_ca(self) -> None:
    """What 'setCa' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509ExtensionBasicConstraints::setCa(bool value)
    one.setCa(True)
    self.assertAnswer(one.ca(), True)
    other.setCa(False)

  def test_set_path_length(self) -> None:
    """What 'setPathLength' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509ExtensionBasicConstraints::setPathLength(int length)
    one.setPathLength(2)
    self.assertAnswer(one.pathLength(), 2)
    other.setPathLength(3)
    self.assertAnswer(other.pathLength(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionBasicConstraints::operator==(const
    #      QOpcUaX509ExtensionBasicConstraints &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaX509ExtensionBasicConstraints(), True)

  def test_made(self) -> None:
    """What a new QOpcUaX509ExtensionBasicConstraints answers."""
    one, other = self.one, self.other
    #  QOpcUaX509ExtensionBasicConstraints::QOpcUaX509ExtensionBasicConstrain
    #      ts()
    made = QOpcUaX509ExtensionBasicConstraints()
    #  QOpcUaX509ExtensionBasicConstraints::QOpcUaX509ExtensionBasicConstrain
    #      ts(const QOpcUaX509ExtensionBasicConstraints &a0)
    made = QOpcUaX509ExtensionBasicConstraints(other)
    made = QOpcUaX509ExtensionBasicConstraints(one)
