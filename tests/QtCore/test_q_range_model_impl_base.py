"""
TestQRangeModelImplBase asks each function of QRangeModelImplBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QRangeModelImplBase
from cutienator.QtCore import QVariant, Qt

from tests.charon_test import CharonTest


class TestQRangeModelImplBase(CharonTest):
  """The functions of QRangeModelImplBase."""


  def test_role_names_for_simple_type(self) -> None:
    """What 'roleNamesForSimpleType' answers."""
    #  QHash<int, QByteArray> QRangeModelImplBase::roleNamesForSimpleType()
    self.assertAnswer(
        QRangeModelImplBase.roleNamesForSimpleType(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                2: QByteArray(b'edit'),
                40: QByteArray(b'modelData')}))

  def test_convert_match_value(self) -> None:
    """What 'convertMatchValue' answers."""
    #  QVariant QRangeModelImplBase::convertMatchValue(const QVariant &value,
    #      Qt::MatchFlags flags)
    self.assertAnswer(
        QRangeModelImplBase.convertMatchValue(
            QVariant(5), Qt.MatchFlags.MatchContains),
        QVariant('5'))
    self.assertAnswer(
        QRangeModelImplBase.convertMatchValue(
            QVariant('12'), Qt.MatchFlags.MatchRecursive),
        QVariant('12'))

  def test_match_value(self) -> None:
    """What 'matchValue' answers."""
    #  bool QRangeModelImplBase::matchValue(const QString &itemData, const
    #      QVariant &value, Qt::MatchFlags flags)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            'Hello World', QVariant(5), Qt.MatchFlags.MatchContains),
        False)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            'abcdefgh', QVariant('12'), Qt.MatchFlags.MatchRecursive),
        False)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            'x=1; y=2', QVariant(2.5), Qt.MatchFlags.MatchFixedString),
        False)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            'Hello World',
            QVariant(5),
            Qt.MatchFlags.MatchRegularExpression),
        True)
    #  bool QRangeModelImplBase::matchValue(const QVariant &itemData, const
    #      QVariant &value, Qt::MatchFlags flags)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            QVariant(5), QVariant('12'), Qt.MatchFlags.MatchContains),
        False)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            QVariant('12'), QVariant(2.5), Qt.MatchFlags.MatchRecursive),
        False)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            QVariant(2.5), QVariant(5), Qt.MatchFlags.MatchFixedString),
        False)
    self.assertAnswer(
        QRangeModelImplBase.matchValue(
            QVariant(5),
            QVariant('12'),
            Qt.MatchFlags.MatchRegularExpression),
        True)
