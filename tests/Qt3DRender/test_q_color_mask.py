"""
TestQColorMask asks each function of QColorMask what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QColorMask
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQColorMask(CharonTest):
  """The functions of QColorMask."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColorMask()
    self.other = QColorMask()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QColorMask::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QColorMask.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QColorMask.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QColorMask.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QColorMask.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QColorMask::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_red_masked(self) -> None:
    """What 'isRedMasked' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QColorMask::isRedMasked() const
    self.assertAnswer(one.isRedMasked(), True)
    self.assertAnswer(other.isRedMasked(), True)

  def test_is_green_masked(self) -> None:
    """What 'isGreenMasked' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QColorMask::isGreenMasked() const
    self.assertAnswer(one.isGreenMasked(), True)
    self.assertAnswer(other.isGreenMasked(), True)

  def test_is_blue_masked(self) -> None:
    """What 'isBlueMasked' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QColorMask::isBlueMasked() const
    self.assertAnswer(one.isBlueMasked(), True)
    self.assertAnswer(other.isBlueMasked(), True)

  def test_is_alpha_masked(self) -> None:
    """What 'isAlphaMasked' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QColorMask::isAlphaMasked() const
    self.assertAnswer(one.isAlphaMasked(), True)
    self.assertAnswer(other.isAlphaMasked(), True)

  def test_set_red_masked(self) -> None:
    """What 'setRedMasked' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::setRedMasked(bool redMasked)
    one.setRedMasked(True)
    other.setRedMasked(False)
    self.assertAnswer(other.isRedMasked(), False)

  def test_set_green_masked(self) -> None:
    """What 'setGreenMasked' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::setGreenMasked(bool greenMasked)
    one.setGreenMasked(True)
    other.setGreenMasked(False)
    self.assertAnswer(other.isGreenMasked(), False)

  def test_set_blue_masked(self) -> None:
    """What 'setBlueMasked' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::setBlueMasked(bool blueMasked)
    one.setBlueMasked(True)
    other.setBlueMasked(False)
    self.assertAnswer(other.isBlueMasked(), False)

  def test_set_alpha_masked(self) -> None:
    """What 'setAlphaMasked' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::setAlphaMasked(bool alphaMasked)
    one.setAlphaMasked(True)
    other.setAlphaMasked(False)
    self.assertAnswer(other.isAlphaMasked(), False)

  def test_made(self) -> None:
    """What a new QColorMask answers."""
    #  Qt3DRender::QColorMask::QColorMask(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QColorMask(parent)
    parent2 = QNode()
    made = QColorMask(parent2)
    made = QColorMask()

  def test_red_masked_changed(self) -> None:
    """What 'redMaskedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::redMaskedChanged(bool redMasked)
    self.assertEmits(one.redMaskedChanged, (True,), (True,))
    self.assertEmits(other.redMaskedChanged, (False,), (False,))

  def test_green_masked_changed(self) -> None:
    """What 'greenMaskedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::greenMaskedChanged(bool greenMasked)
    self.assertEmits(one.greenMaskedChanged, (True,), (True,))
    self.assertEmits(other.greenMaskedChanged, (False,), (False,))

  def test_blue_masked_changed(self) -> None:
    """What 'blueMaskedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::blueMaskedChanged(bool blueMasked)
    self.assertEmits(one.blueMaskedChanged, (True,), (True,))
    self.assertEmits(other.blueMaskedChanged, (False,), (False,))

  def test_alpha_masked_changed(self) -> None:
    """What 'alphaMaskedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QColorMask::alphaMaskedChanged(bool alphaMasked)
    self.assertEmits(one.alphaMaskedChanged, (True,), (True,))
    self.assertEmits(other.alphaMaskedChanged, (False,), (False,))
