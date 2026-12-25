"""
TestQBlendEquationArguments asks each function of QBlendEquationArguments
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QBlendEquationArguments
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBlendEquationArguments(CharonTest):
  """The functions of QBlendEquationArguments."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBlendEquationArguments()
    self.other = QBlendEquationArguments()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QBlendEquationArguments::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QBlendEquationArguments.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QBlendEquationArguments.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QBlendEquationArguments.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBlendEquationArguments.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QBlendEquationArguments::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_rgb(self) -> None:
    """What 'sourceRgb' answers."""
    one, other = self.one, self.other
    #  Blending Qt3DRender::QBlendEquationArguments::sourceRgb() const
    self.assertAnswer(one.sourceRgb(), QBlendEquationArguments.Blending.Zero)
    self.assertAnswer(
        other.sourceRgb(), QBlendEquationArguments.Blending.Zero)

  def test_destination_rgb(self) -> None:
    """What 'destinationRgb' answers."""
    one, other = self.one, self.other
    #  Blending Qt3DRender::QBlendEquationArguments::destinationRgb() const
    self.assertAnswer(
        one.destinationRgb(), QBlendEquationArguments.Blending.Zero)
    self.assertAnswer(
        other.destinationRgb(), QBlendEquationArguments.Blending.Zero)

  def test_source_alpha(self) -> None:
    """What 'sourceAlpha' answers."""
    one, other = self.one, self.other
    #  Blending Qt3DRender::QBlendEquationArguments::sourceAlpha() const
    self.assertAnswer(
        one.sourceAlpha(), QBlendEquationArguments.Blending.One)
    self.assertAnswer(
        other.sourceAlpha(), QBlendEquationArguments.Blending.One)

  def test_destination_alpha(self) -> None:
    """What 'destinationAlpha' answers."""
    one, other = self.one, self.other
    #  Blending Qt3DRender::QBlendEquationArguments::destinationAlpha() const
    self.assertAnswer(
        one.destinationAlpha(), QBlendEquationArguments.Blending.Zero)
    self.assertAnswer(
        other.destinationAlpha(), QBlendEquationArguments.Blending.Zero)

  def test_buffer_index(self) -> None:
    """What 'bufferIndex' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QBlendEquationArguments::bufferIndex() const
    self.assertAnswer(one.bufferIndex(), -1)
    self.assertAnswer(other.bufferIndex(), -1)

  def test_set_source_rgb(self) -> None:
    """What 'setSourceRgb' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setSourceRgb(Blending
    #      sourceRgb)
    one.setSourceRgb(QBlendEquationArguments.Blending.One)
    self.assertAnswer(one.sourceRgb(), QBlendEquationArguments.Blending.One)
    other.setSourceRgb(
        QBlendEquationArguments.Blending.OneMinusSource1Color0)
    self.assertAnswer(
        other.sourceRgb(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)

  def test_set_destination_rgb(self) -> None:
    """What 'setDestinationRgb' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setDestinationRgb(Blending
    #      destinationRgb)
    one.setDestinationRgb(QBlendEquationArguments.Blending.One)
    self.assertAnswer(
        one.destinationRgb(), QBlendEquationArguments.Blending.One)
    other.setDestinationRgb(
        QBlendEquationArguments.Blending.OneMinusSource1Color0)
    self.assertAnswer(
        other.destinationRgb(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)

  def test_set_source_alpha(self) -> None:
    """What 'setSourceAlpha' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setSourceAlpha(Blending
    #      sourceAlpha)
    one.setSourceAlpha(QBlendEquationArguments.Blending.One)
    other.setSourceAlpha(
        QBlendEquationArguments.Blending.OneMinusSource1Color0)
    self.assertAnswer(
        other.sourceAlpha(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)

  def test_set_destination_alpha(self) -> None:
    """What 'setDestinationAlpha' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setDestinationAlpha(Blending
    #      destinationAlpha)
    one.setDestinationAlpha(QBlendEquationArguments.Blending.One)
    self.assertAnswer(
        one.destinationAlpha(), QBlendEquationArguments.Blending.One)
    other.setDestinationAlpha(
        QBlendEquationArguments.Blending.OneMinusSource1Color0)
    self.assertAnswer(
        other.destinationAlpha(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)

  def test_set_source_rgba(self) -> None:
    """What 'setSourceRgba' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setSourceRgba(Blending
    #      sourceRgba)
    one.setSourceRgba(QBlendEquationArguments.Blending.One)
    self.assertAnswer(one.sourceRgb(), QBlendEquationArguments.Blending.One)
    other.setSourceRgba(
        QBlendEquationArguments.Blending.OneMinusSource1Color0)
    self.assertAnswer(
        other.sourceRgb(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)
    self.assertAnswer(
        other.sourceAlpha(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)

  def test_set_destination_rgba(self) -> None:
    """What 'setDestinationRgba' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setDestinationRgba(Blending
    #      destinationRgba)
    one.setDestinationRgba(QBlendEquationArguments.Blending.One)
    self.assertAnswer(
        one.destinationRgb(), QBlendEquationArguments.Blending.One)
    self.assertAnswer(
        one.destinationAlpha(), QBlendEquationArguments.Blending.One)
    other.setDestinationRgba(
        QBlendEquationArguments.Blending.OneMinusSource1Color0)
    self.assertAnswer(
        other.destinationRgb(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)
    self.assertAnswer(
        other.destinationAlpha(),
        QBlendEquationArguments.Blending.OneMinusSource1Color)

  def test_set_buffer_index(self) -> None:
    """What 'setBufferIndex' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::setBufferIndex(int index)
    one.setBufferIndex(2)
    self.assertAnswer(one.bufferIndex(), 2)
    other.setBufferIndex(3)
    self.assertAnswer(other.bufferIndex(), 3)

  def test_made(self) -> None:
    """What a new QBlendEquationArguments answers."""
    #  Qt3DRender::QBlendEquationArguments::QBlendEquationArguments(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QBlendEquationArguments(parent)
    parent2 = QNode()
    made = QBlendEquationArguments(parent2)
    made = QBlendEquationArguments()

  def test_source_rgb_changed(self) -> None:
    """What 'sourceRgbChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::sourceRgbChanged(Blending
    #      sourceRgb)
    self.assertEmits(
        one.sourceRgbChanged,
        (QBlendEquationArguments.Blending.One,),
        (QBlendEquationArguments.Blending.One,))
    self.assertEmits(
        other.sourceRgbChanged,
        (QBlendEquationArguments.Blending.OneMinusSource1Color0,),
        (QBlendEquationArguments.Blending.OneMinusSource1Color,))

  def test_source_alpha_changed(self) -> None:
    """What 'sourceAlphaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::sourceAlphaChanged(Blending
    #      sourceAlpha)
    self.assertEmits(
        one.sourceAlphaChanged,
        (QBlendEquationArguments.Blending.One,),
        (QBlendEquationArguments.Blending.One,))
    self.assertEmits(
        other.sourceAlphaChanged,
        (QBlendEquationArguments.Blending.OneMinusSource1Color0,),
        (QBlendEquationArguments.Blending.OneMinusSource1Color,))

  def test_destination_rgb_changed(self) -> None:
    """What 'destinationRgbChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::destinationRgbChanged(
    #      Blending destinationRgb)
    self.assertEmits(
        one.destinationRgbChanged,
        (QBlendEquationArguments.Blending.One,),
        (QBlendEquationArguments.Blending.One,))
    self.assertEmits(
        other.destinationRgbChanged,
        (QBlendEquationArguments.Blending.OneMinusSource1Color0,),
        (QBlendEquationArguments.Blending.OneMinusSource1Color,))

  def test_destination_alpha_changed(self) -> None:
    """What 'destinationAlphaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::destinationAlphaChanged(
    #      Blending destinationAlpha)
    self.assertEmits(
        one.destinationAlphaChanged,
        (QBlendEquationArguments.Blending.One,),
        (QBlendEquationArguments.Blending.One,))
    self.assertEmits(
        other.destinationAlphaChanged,
        (QBlendEquationArguments.Blending.OneMinusSource1Color0,),
        (QBlendEquationArguments.Blending.OneMinusSource1Color,))

  def test_source_rgba_changed(self) -> None:
    """What 'sourceRgbaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::sourceRgbaChanged(Blending
    #      sourceRgba)
    self.assertEmits(
        one.sourceRgbaChanged,
        (QBlendEquationArguments.Blending.One,),
        (QBlendEquationArguments.Blending.One,))
    self.assertEmits(
        other.sourceRgbaChanged,
        (QBlendEquationArguments.Blending.OneMinusSource1Color0,),
        (QBlendEquationArguments.Blending.OneMinusSource1Color,))

  def test_destination_rgba_changed(self) -> None:
    """What 'destinationRgbaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::destinationRgbaChanged(
    #      Blending destinationRgba)
    self.assertEmits(
        one.destinationRgbaChanged,
        (QBlendEquationArguments.Blending.One,),
        (QBlendEquationArguments.Blending.One,))
    self.assertEmits(
        other.destinationRgbaChanged,
        (QBlendEquationArguments.Blending.OneMinusSource1Color0,),
        (QBlendEquationArguments.Blending.OneMinusSource1Color,))

  def test_buffer_index_changed(self) -> None:
    """What 'bufferIndexChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquationArguments::bufferIndexChanged(int
    #      index)
    self.assertEmits(one.bufferIndexChanged, (2,), (2,))
    self.assertEmits(other.bufferIndexChanged, (3,), (3,))
