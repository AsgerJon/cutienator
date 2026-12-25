"""
TestQScxmlDataModel asks each function of QScxmlDataModel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml import QScxmlDataModel

from tests.charon_test import CharonTest


class TestQScxmlDataModel(CharonTest):
  """The functions of QScxmlDataModel."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScxmlDataModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScxmlDataModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScxmlDataModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScxmlDataModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScxmlDataModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_create_scxml_data_model(self) -> None:
    """What 'createScxmlDataModel' answers."""
    #  QScxmlDataModel *QScxmlDataModel::createScxmlDataModel(const QString
    #      &pluginKey)
    self.assertIsNone(QScxmlDataModel.createScxmlDataModel('Hello World'))
    self.assertIsNone(QScxmlDataModel.createScxmlDataModel('abcdefgh'))
