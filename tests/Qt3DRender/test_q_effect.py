"""
TestQEffect asks each function of QEffect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QEffect, QParameter, QTechnique
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQEffect(CharonTest):
  """The functions of QEffect."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEffect()
    self.other = QEffect()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QEffect::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QEffect.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QEffect.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QEffect.tr('Hello World'), 'Hello World')
    self.assertAnswer(QEffect.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QEffect::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QList<QParameter *> Qt3DRender::QEffect::parameters() const
    self.assertEqual(len(one.parameters()), 0)
    self.assertEqual(len(other.parameters()), 0)

  def test_techniques(self) -> None:
    """What 'techniques' answers."""
    one, other = self.one, self.other
    #  QList<QTechnique *> Qt3DRender::QEffect::techniques() const
    self.assertEqual(len(one.techniques()), 0)
    self.assertEqual(len(other.techniques()), 0)

  def test_made(self) -> None:
    """What a new QEffect answers."""
    #  Qt3DRender::QEffect::QEffect(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QEffect(parent)
    parent2 = QNode()
    made = QEffect(parent2)
    made = QEffect()

  def test_add_parameter(self) -> None:
    """What 'addParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEffect::addParameter(QParameter *parameter)
    parameter = QParameter()
    one.addParameter(parameter)
    self.assertEqual(len(one.parameters()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    parameter2 = QParameter()
    other.addParameter(parameter2)
    self.assertEqual(len(other.parameters()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_parameter(self) -> None:
    """What 'removeParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEffect::removeParameter(QParameter *parameter)
    parameter = QParameter()
    one.removeParameter(parameter)
    parameter2 = QParameter()
    other.removeParameter(parameter2)

  def test_add_technique(self) -> None:
    """What 'addTechnique' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEffect::addTechnique(QTechnique *t)
    t = QTechnique()
    one.addTechnique(t)
    self.assertEqual(len(one.techniques()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    t2 = QTechnique()
    other.addTechnique(t2)
    self.assertEqual(len(other.techniques()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_technique(self) -> None:
    """What 'removeTechnique' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEffect::removeTechnique(QTechnique *t)
    t = QTechnique()
    one.removeTechnique(t)
    t2 = QTechnique()
    other.removeTechnique(t2)
