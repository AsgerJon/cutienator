"""
TestQDesignerFormWindowInterface asks each function of
QDesignerFormWindowInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QDesignerFormWindowInterface
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQDesignerFormWindowInterface(CharonTest):
  """The functions of QDesignerFormWindowInterface."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerFormWindowInterface::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QDesignerFormWindowInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerFormWindowInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerFormWindowInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerFormWindowInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_find_form_window(self) -> None:
    """What 'findFormWindow' answers."""
    #  QDesignerFormWindowInterface
    #      *QDesignerFormWindowInterface::findFormWindow(QWidget *w)
    w = QWidget()
    self.assertIsNone(QDesignerFormWindowInterface.findFormWindow(w))
    w2 = QWidget()
    self.assertIsNone(QDesignerFormWindowInterface.findFormWindow(w2))
    #  QDesignerFormWindowInterface
    #      *QDesignerFormWindowInterface::findFormWindow(QObject *obj)
    obj = QObject()
    self.assertIsNone(QDesignerFormWindowInterface.findFormWindow(obj))
    obj2 = QObject()
    self.assertIsNone(QDesignerFormWindowInterface.findFormWindow(obj2))
