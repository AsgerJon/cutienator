"""
TestQMultiSampleAntiAliasing asks each function of QMultiSampleAntiAliasing
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QMultiSampleAntiAliasing
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMultiSampleAntiAliasing(CharonTest):
  """The functions of QMultiSampleAntiAliasing."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMultiSampleAntiAliasing()
    self.other = QMultiSampleAntiAliasing()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QMultiSampleAntiAliasing::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QMultiSampleAntiAliasing.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QMultiSampleAntiAliasing.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QMultiSampleAntiAliasing.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMultiSampleAntiAliasing.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QMultiSampleAntiAliasing::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QMultiSampleAntiAliasing answers."""
    #  Qt3DRender::QMultiSampleAntiAliasing::QMultiSampleAntiAliasing(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QMultiSampleAntiAliasing(parent)
    parent2 = QNode()
    made = QMultiSampleAntiAliasing(parent2)
    made = QMultiSampleAntiAliasing()
