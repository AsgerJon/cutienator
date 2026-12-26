"""
TestQOpcUaDiagnosticInfo asks each function of QOpcUaDiagnosticInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaDiagnosticInfo

from tests.charon_test import CharonTest


class TestQOpcUaDiagnosticInfo(CharonTest):
  """The functions of QOpcUaDiagnosticInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaDiagnosticInfo()
    self.other = QOpcUaDiagnosticInfo()

  def test_symbolic_id(self) -> None:
    """What 'symbolicId' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaDiagnosticInfo::symbolicId() const
    self.assertAnswer(one.symbolicId(), 0)
    self.assertAnswer(other.symbolicId(), 0)

  def test_has_symbolic_id(self) -> None:
    """What 'hasSymbolicId' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasSymbolicId() const
    self.assertAnswer(one.hasSymbolicId(), False)
    self.assertAnswer(other.hasSymbolicId(), False)

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaDiagnosticInfo::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), 0)
    self.assertAnswer(other.namespaceUri(), 0)

  def test_has_namespace_uri(self) -> None:
    """What 'hasNamespaceUri' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasNamespaceUri() const
    self.assertAnswer(one.hasNamespaceUri(), False)
    self.assertAnswer(other.hasNamespaceUri(), False)

  def test_locale(self) -> None:
    """What 'locale' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaDiagnosticInfo::locale() const
    self.assertAnswer(one.locale(), 0)
    self.assertAnswer(other.locale(), 0)

  def test_has_locale(self) -> None:
    """What 'hasLocale' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasLocale() const
    self.assertAnswer(one.hasLocale(), False)
    self.assertAnswer(other.hasLocale(), False)

  def test_localized_text(self) -> None:
    """What 'localizedText' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaDiagnosticInfo::localizedText() const
    self.assertAnswer(one.localizedText(), 0)
    self.assertAnswer(other.localizedText(), 0)

  def test_has_localized_text(self) -> None:
    """What 'hasLocalizedText' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasLocalizedText() const
    self.assertAnswer(one.hasLocalizedText(), False)
    self.assertAnswer(other.hasLocalizedText(), False)

  def test_additional_info(self) -> None:
    """What 'additionalInfo' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaDiagnosticInfo::additionalInfo() const
    self.assertAnswer(one.additionalInfo(), '')
    self.assertAnswer(other.additionalInfo(), '')

  def test_has_additional_info(self) -> None:
    """What 'hasAdditionalInfo' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasAdditionalInfo() const
    self.assertAnswer(one.hasAdditionalInfo(), False)
    self.assertAnswer(other.hasAdditionalInfo(), False)

  def test_inner_status_code(self) -> None:
    """What 'innerStatusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaDiagnosticInfo::innerStatusCode() const
    self.assertAnswer(one.innerStatusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.innerStatusCode(), QOpcUa.UaStatusCode.Good)

  def test_has_inner_status_code(self) -> None:
    """What 'hasInnerStatusCode' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasInnerStatusCode() const
    self.assertAnswer(one.hasInnerStatusCode(), False)
    self.assertAnswer(other.hasInnerStatusCode(), False)

  def test_inner_diagnostic_info(self) -> None:
    """What 'innerDiagnosticInfo' answers."""
    one, other = self.one, self.other
    #  QOpcUaDiagnosticInfo QOpcUaDiagnosticInfo::innerDiagnosticInfo() const
    given = one.innerDiagnosticInfo()
    self.assertIs(type(given), QOpcUaDiagnosticInfo)
    given = other.innerDiagnosticInfo()
    self.assertIs(type(given), QOpcUaDiagnosticInfo)

  def test_has_inner_diagnostic_info(self) -> None:
    """What 'hasInnerDiagnosticInfo' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDiagnosticInfo::hasInnerDiagnosticInfo() const
    self.assertAnswer(one.hasInnerDiagnosticInfo(), False)
    self.assertAnswer(other.hasInnerDiagnosticInfo(), False)

  def test_set_symbolic_id(self) -> None:
    """What 'setSymbolicId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setSymbolicId(qint32 newSymbolicId)
    one.setSymbolicId(2)
    self.assertAnswer(one.symbolicId(), 2)
    other.setSymbolicId(3)
    self.assertAnswer(other.symbolicId(), 3)

  def test_set_has_symbolic_id(self) -> None:
    """What 'setHasSymbolicId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasSymbolicId(bool newHasSymbolicId)
    one.setHasSymbolicId(True)
    self.assertAnswer(one.hasSymbolicId(), True)
    other.setHasSymbolicId(False)

  def test_set_namespace_uri(self) -> None:
    """What 'setNamespaceUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setNamespaceUri(qint32 newNamespaceUri)
    one.setNamespaceUri(2)
    self.assertAnswer(one.namespaceUri(), 2)
    other.setNamespaceUri(3)
    self.assertAnswer(other.namespaceUri(), 3)

  def test_set_has_namespace_uri(self) -> None:
    """What 'setHasNamespaceUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasNamespaceUri(bool newHasNamespaceUri)
    one.setHasNamespaceUri(True)
    self.assertAnswer(one.hasNamespaceUri(), True)
    other.setHasNamespaceUri(False)

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setLocale(qint32 newLocale)
    one.setLocale(2)
    self.assertAnswer(one.locale(), 2)
    other.setLocale(3)
    self.assertAnswer(other.locale(), 3)

  def test_set_has_locale(self) -> None:
    """What 'setHasLocale' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasLocale(bool newHasLocale)
    one.setHasLocale(True)
    self.assertAnswer(one.hasLocale(), True)
    other.setHasLocale(False)

  def test_set_localized_text(self) -> None:
    """What 'setLocalizedText' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setLocalizedText(qint32 newLocalizedText)
    one.setLocalizedText(2)
    self.assertAnswer(one.localizedText(), 2)
    other.setLocalizedText(3)
    self.assertAnswer(other.localizedText(), 3)

  def test_set_has_localized_text(self) -> None:
    """What 'setHasLocalizedText' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasLocalizedText(bool
    #      newHasLocalizedText)
    one.setHasLocalizedText(True)
    self.assertAnswer(one.hasLocalizedText(), True)
    other.setHasLocalizedText(False)

  def test_set_additional_info(self) -> None:
    """What 'setAdditionalInfo' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setAdditionalInfo(const QString
    #      &newAdditionalInfo)
    one.setAdditionalInfo('Hello World')
    self.assertAnswer(one.additionalInfo(), 'Hello World')
    other.setAdditionalInfo('abcdefgh')
    self.assertAnswer(other.additionalInfo(), 'abcdefgh')

  def test_set_has_additional_info(self) -> None:
    """What 'setHasAdditionalInfo' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasAdditionalInfo(bool
    #      newHasAdditionalInfo)
    one.setHasAdditionalInfo(True)
    self.assertAnswer(one.hasAdditionalInfo(), True)
    other.setHasAdditionalInfo(False)

  def test_set_inner_status_code(self) -> None:
    """What 'setInnerStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setInnerStatusCode(QOpcUa::UaStatusCode
    #      newInnerStatusCode)
    one.setInnerStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.innerStatusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setInnerStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.innerStatusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_has_inner_status_code(self) -> None:
    """What 'setHasInnerStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasInnerStatusCode(bool
    #      newHasInnerStatusCode)
    one.setHasInnerStatusCode(True)
    self.assertAnswer(one.hasInnerStatusCode(), True)
    other.setHasInnerStatusCode(False)

  def test_set_inner_diagnostic_info(self) -> None:
    """What 'setInnerDiagnosticInfo' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setInnerDiagnosticInfo(const
    #      QOpcUaDiagnosticInfo &newInnerDiagnosticInfo)
    one.setInnerDiagnosticInfo(other)
    other.setInnerDiagnosticInfo(one)

  def test_set_has_inner_diagnostic_info(self) -> None:
    """What 'setHasInnerDiagnosticInfo' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::setHasInnerDiagnosticInfo(bool
    #      newHasInnerDiagnosticInfo)
    one.setHasInnerDiagnosticInfo(True)
    self.assertAnswer(one.hasInnerDiagnosticInfo(), True)
    other.setHasInnerDiagnosticInfo(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaDiagnosticInfo &lhs, const
    #      QOpcUaDiagnosticInfo &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaDiagnosticInfo(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaDiagnosticInfo &lhs, const
    #      QOpcUaDiagnosticInfo &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaDiagnosticInfo(), False)

  def test_made(self) -> None:
    """What a new QOpcUaDiagnosticInfo answers."""
    one, other = self.one, self.other
    #  QOpcUaDiagnosticInfo::QOpcUaDiagnosticInfo()
    made = QOpcUaDiagnosticInfo()
    #  QOpcUaDiagnosticInfo::QOpcUaDiagnosticInfo(const QOpcUaDiagnosticInfo
    #      &other)
    made = QOpcUaDiagnosticInfo(other)
    made = QOpcUaDiagnosticInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDiagnosticInfo::swap(QOpcUaDiagnosticInfo &other)
    one.swap(other)
    other.swap(one)

  def test_inner_diagnostic_info_ref(self) -> None:
    """What 'innerDiagnosticInfoRef' answers."""
    one, other = self.one, self.other
    #  QOpcUaDiagnosticInfo &QOpcUaDiagnosticInfo::innerDiagnosticInfoRef()
    given = one.innerDiagnosticInfoRef()
    self.assertIs(type(given), QOpcUaDiagnosticInfo)
    given = other.innerDiagnosticInfoRef()
    self.assertIs(type(given), QOpcUaDiagnosticInfo)
