"""
TestQMaterial asks each function of QMaterial what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QEffect, QMaterial, QParameter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMaterial(CharonTest):
  """The functions of QMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMaterial()
    self.other = QMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QMaterial::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMaterial.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(QMaterial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_effect(self) -> None:
    """What 'effect' answers."""
    one, other = self.one, self.other
    #  QEffect *Qt3DRender::QMaterial::effect() const
    self.assertIsNone(one.effect())
    self.assertIsNone(other.effect())

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QList<QParameter *> Qt3DRender::QMaterial::parameters() const
    self.assertEqual(len(one.parameters()), 0)
    self.assertEqual(len(other.parameters()), 0)

  def test_set_effect(self) -> None:
    """What 'setEffect' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMaterial::setEffect(QEffect *effect)
    effect = QEffect()
    one.setEffect(effect)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    effect2 = QEffect()
    other.setEffect(effect2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QMaterial answers."""
    #  Qt3DRender::QMaterial::QMaterial(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QMaterial(parent)
    parent2 = QNode()
    made = QMaterial(parent2)
    made = QMaterial()

  def test_add_parameter(self) -> None:
    """What 'addParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMaterial::addParameter(QParameter *parameter)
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
    #  void Qt3DRender::QMaterial::removeParameter(QParameter *parameter)
    parameter = QParameter()
    one.removeParameter(parameter)
    parameter2 = QParameter()
    other.removeParameter(parameter2)

  def test_effect_changed(self) -> None:
    """What 'effectChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMaterial::effectChanged(QEffect *effect)
    effect = QEffect()
    self.assertEmits(one.effectChanged, (effect,), (effect,))
    effect2 = QEffect()
    self.assertEmits(other.effectChanged, (effect2,), (effect2,))
