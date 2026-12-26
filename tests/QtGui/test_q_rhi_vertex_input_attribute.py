"""
TestQRhiVertexInputAttribute asks each function of QRhiVertexInputAttribute
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiVertexInputAttribute

from tests.charon_test import CharonTest


class TestQRhiVertexInputAttribute(CharonTest):
  """The functions of QRhiVertexInputAttribute."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiVertexInputAttribute()
    self.other = QRhiVertexInputAttribute()

  def test_binding(self) -> None:
    """What 'binding' answers."""
    one, other = self.one, self.other
    #  int QRhiVertexInputAttribute::binding() const
    self.assertAnswer(one.binding(), 0)
    self.assertAnswer(other.binding(), 0)

  def test_location(self) -> None:
    """What 'location' answers."""
    one, other = self.one, self.other
    #  int QRhiVertexInputAttribute::location() const
    self.assertAnswer(one.location(), 0)
    self.assertAnswer(other.location(), 0)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  Format QRhiVertexInputAttribute::format() const
    self.assertAnswer(one.format(), QRhiVertexInputAttribute.Format.Float4)
    self.assertAnswer(other.format(), QRhiVertexInputAttribute.Format.Float4)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  quint32 QRhiVertexInputAttribute::offset() const
    self.assertAnswer(one.offset(), 0)
    self.assertAnswer(other.offset(), 0)

  def test_matrix_slice(self) -> None:
    """What 'matrixSlice' answers."""
    one, other = self.one, self.other
    #  int QRhiVertexInputAttribute::matrixSlice() const
    self.assertAnswer(one.matrixSlice(), -1)
    self.assertAnswer(other.matrixSlice(), -1)

  def test_set_binding(self) -> None:
    """What 'setBinding' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputAttribute::setBinding(int b)
    one.setBinding(2)
    self.assertAnswer(one.binding(), 2)
    other.setBinding(3)
    self.assertAnswer(other.binding(), 3)

  def test_set_location(self) -> None:
    """What 'setLocation' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputAttribute::setLocation(int loc)
    one.setLocation(2)
    self.assertAnswer(one.location(), 2)
    other.setLocation(3)
    self.assertAnswer(other.location(), 3)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputAttribute::setFormat(Format f)
    one.setFormat(QRhiVertexInputAttribute.Format.Float3)
    self.assertAnswer(one.format(), QRhiVertexInputAttribute.Format.Float3)
    other.setFormat(QRhiVertexInputAttribute.Format.SShort)
    self.assertAnswer(other.format(), QRhiVertexInputAttribute.Format.SShort)

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputAttribute::setOffset(quint32 ofs)
    one.setOffset(2)
    self.assertAnswer(one.offset(), 2)
    other.setOffset(3)
    self.assertAnswer(other.offset(), 3)

  def test_set_matrix_slice(self) -> None:
    """What 'setMatrixSlice' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputAttribute::setMatrixSlice(int slice)
    one.setMatrixSlice(2)
    self.assertAnswer(one.matrixSlice(), 2)
    other.setMatrixSlice(3)
    self.assertAnswer(other.matrixSlice(), 3)

  def test_made(self) -> None:
    """What a new QRhiVertexInputAttribute answers."""
    one, other = self.one, self.other
    #  QRhiVertexInputAttribute::QRhiVertexInputAttribute()
    made = QRhiVertexInputAttribute()
    #  QRhiVertexInputAttribute::QRhiVertexInputAttribute(int binding, int
    #      location, Format format, quint32 offset, int matrixSlice)
    made = QRhiVertexInputAttribute(
        2, 3, QRhiVertexInputAttribute.Format.Float3, 2, 5)
    self.assertAnswer(made.binding(), 2)
    self.assertAnswer(made.location(), 3)
    self.assertAnswer(made.format(), QRhiVertexInputAttribute.Format.Float3)
    self.assertAnswer(made.offset(), 2)
    self.assertAnswer(made.matrixSlice(), 5)
    made = QRhiVertexInputAttribute(
        3, 5, QRhiVertexInputAttribute.Format.SShort, 3, 7)
    self.assertAnswer(made.binding(), 3)
    self.assertAnswer(made.location(), 5)
    self.assertAnswer(made.format(), QRhiVertexInputAttribute.Format.SShort)
    self.assertAnswer(made.offset(), 3)
    self.assertAnswer(made.matrixSlice(), 7)
    made = QRhiVertexInputAttribute(
        2, 3, QRhiVertexInputAttribute.Format.Float3, 2)
    self.assertAnswer(made.binding(), 2)
    self.assertAnswer(made.location(), 3)
    self.assertAnswer(made.format(), QRhiVertexInputAttribute.Format.Float3)
    self.assertAnswer(made.offset(), 2)
    #  QRhiVertexInputAttribute::QRhiVertexInputAttribute(const
    #      QRhiVertexInputAttribute &other)
    made = QRhiVertexInputAttribute(other)
    made = QRhiVertexInputAttribute(one)
