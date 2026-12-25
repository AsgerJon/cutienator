"""
TestQStencilTestArguments asks each function of QStencilTestArguments what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QStencilTestArguments
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQStencilTestArguments(CharonTest):
  """The functions of QStencilTestArguments."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QStencilTestArguments::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QStencilTestArguments.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QStencilTestArguments.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStencilTestArguments.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStencilTestArguments.tr('Hello World', 'abcdefgh'), 'Hello World')
