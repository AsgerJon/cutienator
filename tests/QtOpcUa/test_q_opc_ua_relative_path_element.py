"""
TestQOpcUaRelativePathElement asks each function of QOpcUaRelativePathElement
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaQualifiedName
from cutienator.QtOpcUa import QOpcUaRelativePathElement

from tests.charon_test import CharonTest


class TestQOpcUaRelativePathElement(CharonTest):
  """The functions of QOpcUaRelativePathElement."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaRelativePathElement()
    self.other = QOpcUaRelativePathElement()

  def test_reference_type_id(self) -> None:
    """What 'referenceTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaRelativePathElement::referenceTypeId() const
    self.assertAnswer(one.referenceTypeId(), '')
    self.assertAnswer(other.referenceTypeId(), '')

  def test_is_inverse(self) -> None:
    """What 'isInverse' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaRelativePathElement::isInverse() const
    self.assertAnswer(one.isInverse(), False)
    self.assertAnswer(other.isInverse(), False)

  def test_include_subtypes(self) -> None:
    """What 'includeSubtypes' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaRelativePathElement::includeSubtypes() const
    self.assertAnswer(one.includeSubtypes(), False)
    self.assertAnswer(other.includeSubtypes(), False)

  def test_target_name(self) -> None:
    """What 'targetName' answers."""
    one, other = self.one, self.other
    #  QOpcUaQualifiedName QOpcUaRelativePathElement::targetName() const
    given = one.targetName()
    self.assertIs(type(given), QOpcUaQualifiedName)
    given = other.targetName()
    self.assertIs(type(given), QOpcUaQualifiedName)

  def test_set_reference_type_id(self) -> None:
    """What 'setReferenceTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaRelativePathElement::setReferenceTypeId(const QString
    #      &referenceTypeId)
    one.setReferenceTypeId('Hello World')
    self.assertAnswer(one.referenceTypeId(), 'Hello World')
    other.setReferenceTypeId('abcdefgh')
    self.assertAnswer(other.referenceTypeId(), 'abcdefgh')
    #  void
    #      QOpcUaRelativePathElement::setReferenceTypeId(QOpcUa::ReferenceTyp
    #      eId referenceTypeId)
    one.setReferenceTypeId(QOpcUa.ReferenceTypeId.References)
    self.assertAnswer(one.referenceTypeId(), 'ns=0;i=31')
    other.setReferenceTypeId(QOpcUa.ReferenceTypeId.HasReferenceDescription)
    self.assertAnswer(other.referenceTypeId(), 'ns=0;i=32679')

  def test_set_is_inverse(self) -> None:
    """What 'setIsInverse' answers."""
    one, other = self.one, self.other
    #  void QOpcUaRelativePathElement::setIsInverse(bool isInverse)
    one.setIsInverse(True)
    self.assertAnswer(one.isInverse(), True)
    other.setIsInverse(False)

  def test_set_include_subtypes(self) -> None:
    """What 'setIncludeSubtypes' answers."""
    one, other = self.one, self.other
    #  void QOpcUaRelativePathElement::setIncludeSubtypes(bool
    #      includeSubtypes)
    one.setIncludeSubtypes(True)
    self.assertAnswer(one.includeSubtypes(), True)
    other.setIncludeSubtypes(False)

  def test_set_target_name(self) -> None:
    """What 'setTargetName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaRelativePathElement::setTargetName(const
    #      QOpcUaQualifiedName &targetName)
    one.setTargetName(QOpcUaQualifiedName(2, 'Hello World'))
    other.setTargetName(QOpcUaQualifiedName())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaRelativePathElement &lhs, const
    #      QOpcUaRelativePathElement &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaRelativePathElement(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaRelativePathElement &lhs, const
    #      QOpcUaRelativePathElement &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaRelativePathElement(), False)

  def test_made(self) -> None:
    """What a new QOpcUaRelativePathElement answers."""
    one, other = self.one, self.other
    #  QOpcUaRelativePathElement::QOpcUaRelativePathElement()
    made = QOpcUaRelativePathElement()
    #  QOpcUaRelativePathElement::QOpcUaRelativePathElement(const
    #      QOpcUaQualifiedName &target, const QString &refType)
    made = QOpcUaRelativePathElement(
        QOpcUaQualifiedName(2, 'Hello World'), 'Hello World')
    self.assertAnswer(made.referenceTypeId(), 'Hello World')
    made = QOpcUaRelativePathElement(QOpcUaQualifiedName(), 'abcdefgh')
    self.assertAnswer(made.referenceTypeId(), 'abcdefgh')
    #  QOpcUaRelativePathElement::QOpcUaRelativePathElement(const
    #      QOpcUaQualifiedName &target, QOpcUa::ReferenceTypeId refType)
    made = QOpcUaRelativePathElement(
        QOpcUaQualifiedName(2, 'Hello World'),
        QOpcUa.ReferenceTypeId.References)
    self.assertAnswer(made.referenceTypeId(), 'ns=0;i=31')
    made = QOpcUaRelativePathElement(
        QOpcUaQualifiedName(),
        QOpcUa.ReferenceTypeId.HasReferenceDescription)
    self.assertAnswer(made.referenceTypeId(), 'ns=0;i=32679')
    #  QOpcUaRelativePathElement::QOpcUaRelativePathElement(const
    #      QOpcUaRelativePathElement &a0)
    made = QOpcUaRelativePathElement(other)
    made = QOpcUaRelativePathElement(one)
