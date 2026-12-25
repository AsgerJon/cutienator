"""
TestQCullFace asks each function of QCullFace what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QCullFace
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCullFace(CharonTest):
  """The functions of QCullFace."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCullFace()
    self.other = QCullFace()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QCullFace::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCullFace.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCullFace.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCullFace.tr('Hello World'), 'Hello World')
    self.assertAnswer(QCullFace.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QCullFace::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_mode(self) -> None:
    """What 'mode' answers."""
    one, other = self.one, self.other
    #  CullingMode Qt3DRender::QCullFace::mode() const
    self.assertAnswer(one.mode(), QCullFace.CullingMode.Back)
    self.assertAnswer(other.mode(), QCullFace.CullingMode.Back)

  def test_set_mode(self) -> None:
    """What 'setMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCullFace::setMode(CullingMode mode)
    one.setMode(QCullFace.CullingMode.Front)
    self.assertAnswer(one.mode(), QCullFace.CullingMode.Front)
    other.setMode(QCullFace.CullingMode.FrontAndBack)
    self.assertAnswer(other.mode(), QCullFace.CullingMode.FrontAndBack)

  def test_made(self) -> None:
    """What a new QCullFace answers."""
    #  Qt3DRender::QCullFace::QCullFace(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QCullFace(parent)
    parent2 = QNode()
    made = QCullFace(parent2)
    made = QCullFace()

  def test_mode_changed(self) -> None:
    """What 'modeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QCullFace::modeChanged(CullingMode mode)
    self.assertEmits(
        one.modeChanged,
        (QCullFace.CullingMode.Front,),
        (QCullFace.CullingMode.Front,))
    self.assertEmits(
        other.modeChanged,
        (QCullFace.CullingMode.FrontAndBack,),
        (QCullFace.CullingMode.FrontAndBack,))
