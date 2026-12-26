"""
TestQRenderPass asks each function of QRenderPass what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAlphaCoverage, QFilterKey, QParameter
from cutienator.Qt3DRender import QRenderPass, QShaderProgram
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderPass(CharonTest):
  """The functions of QRenderPass."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderPass()
    self.other = QRenderPass()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderPass::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QRenderPass.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QRenderPass.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderPass.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderPass.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderPass::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shader_program(self) -> None:
    """What 'shaderProgram' answers."""
    one, other = self.one, self.other
    #  QShaderProgram *Qt3DRender::QRenderPass::shaderProgram() const
    self.assertIsNone(one.shaderProgram())
    self.assertIsNone(other.shaderProgram())

  def test_filter_keys(self) -> None:
    """What 'filterKeys' answers."""
    one, other = self.one, self.other
    #  QList<QFilterKey *> Qt3DRender::QRenderPass::filterKeys() const
    self.assertEqual(len(one.filterKeys()), 0)
    self.assertEqual(len(other.filterKeys()), 0)

  def test_render_states(self) -> None:
    """What 'renderStates' answers."""
    one, other = self.one, self.other
    #  QList<QRenderState *> Qt3DRender::QRenderPass::renderStates() const
    self.assertEqual(len(one.renderStates()), 0)
    self.assertEqual(len(other.renderStates()), 0)

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QList<QParameter *> Qt3DRender::QRenderPass::parameters() const
    self.assertEqual(len(one.parameters()), 0)
    self.assertEqual(len(other.parameters()), 0)

  def test_set_shader_program(self) -> None:
    """What 'setShaderProgram' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::setShaderProgram(QShaderProgram
    #      *shaderProgram)
    shaderProgram = QShaderProgram()
    one.setShaderProgram(shaderProgram)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    shaderProgram2 = QShaderProgram()
    other.setShaderProgram(shaderProgram2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QRenderPass answers."""
    #  Qt3DRender::QRenderPass::QRenderPass(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRenderPass(parent)
    parent2 = QNode()
    made = QRenderPass(parent2)
    made = QRenderPass()

  def test_add_filter_key(self) -> None:
    """What 'addFilterKey' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::addFilterKey(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.addFilterKey(filterKey)
    self.assertEqual(len(one.filterKeys()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    filterKey2 = QFilterKey()
    other.addFilterKey(filterKey2)
    self.assertEqual(len(other.filterKeys()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_filter_key(self) -> None:
    """What 'removeFilterKey' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::removeFilterKey(QFilterKey *filterKey)
    filterKey = QFilterKey()
    one.removeFilterKey(filterKey)
    filterKey2 = QFilterKey()
    other.removeFilterKey(filterKey2)

  def test_add_render_state(self) -> None:
    """What 'addRenderState' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::addRenderState(QRenderState *state)
    state = QAlphaCoverage()
    one.addRenderState(state)
    self.assertEqual(len(one.renderStates()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    state2 = QAlphaCoverage()
    other.addRenderState(state2)
    self.assertEqual(len(other.renderStates()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_render_state(self) -> None:
    """What 'removeRenderState' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::removeRenderState(QRenderState *state)
    state = QAlphaCoverage()
    one.removeRenderState(state)
    state2 = QAlphaCoverage()
    other.removeRenderState(state2)

  def test_add_parameter(self) -> None:
    """What 'addParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::addParameter(QParameter *p)
    p = QParameter()
    one.addParameter(p)
    self.assertEqual(len(one.parameters()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    p2 = QParameter()
    other.addParameter(p2)
    self.assertEqual(len(other.parameters()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_parameter(self) -> None:
    """What 'removeParameter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::removeParameter(QParameter *p)
    p = QParameter()
    one.removeParameter(p)
    p2 = QParameter()
    other.removeParameter(p2)

  def test_shader_program_changed(self) -> None:
    """What 'shaderProgramChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderPass::shaderProgramChanged(QShaderProgram
    #      *shaderProgram)
    shaderProgram = QShaderProgram()
    self.assertEmits(
        one.shaderProgramChanged, (shaderProgram,), (shaderProgram,))
    shaderProgram2 = QShaderProgram()
    self.assertEmits(
        other.shaderProgramChanged, (shaderProgram2,), (shaderProgram2,))
