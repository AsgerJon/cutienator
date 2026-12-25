"""
TestQShaderDescription asks each function of QShaderDescription what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QShaderDescription

from tests.charon_test import CharonTest


class TestQShaderDescription(CharonTest):
  """The functions of QShaderDescription."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderDescription()
    self.other = QShaderDescription()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QShaderDescription::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_input_variables(self) -> None:
    """What 'inputVariables' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::inputVariables() const
    self.assertEqual(len(one.inputVariables()), 0)
    self.assertEqual(len(other.inputVariables()), 0)

  def test_output_variables(self) -> None:
    """What 'outputVariables' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::outputVariables() const
    self.assertEqual(len(one.outputVariables()), 0)
    self.assertEqual(len(other.outputVariables()), 0)

  def test_uniform_blocks(self) -> None:
    """What 'uniformBlocks' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::UniformBlock>
    #      QShaderDescription::uniformBlocks() const
    self.assertEqual(len(one.uniformBlocks()), 0)
    self.assertEqual(len(other.uniformBlocks()), 0)

  def test_push_constant_blocks(self) -> None:
    """What 'pushConstantBlocks' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::PushConstantBlock>
    #      QShaderDescription::pushConstantBlocks() const
    self.assertEqual(len(one.pushConstantBlocks()), 0)
    self.assertEqual(len(other.pushConstantBlocks()), 0)

  def test_storage_blocks(self) -> None:
    """What 'storageBlocks' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::StorageBlock>
    #      QShaderDescription::storageBlocks() const
    self.assertEqual(len(one.storageBlocks()), 0)
    self.assertEqual(len(other.storageBlocks()), 0)

  def test_combined_image_samplers(self) -> None:
    """What 'combinedImageSamplers' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::combinedImageSamplers() const
    self.assertEqual(len(one.combinedImageSamplers()), 0)
    self.assertEqual(len(other.combinedImageSamplers()), 0)

  def test_separate_images(self) -> None:
    """What 'separateImages' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::separateImages() const
    self.assertEqual(len(one.separateImages()), 0)
    self.assertEqual(len(other.separateImages()), 0)

  def test_separate_samplers(self) -> None:
    """What 'separateSamplers' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::separateSamplers() const
    self.assertEqual(len(one.separateSamplers()), 0)
    self.assertEqual(len(other.separateSamplers()), 0)

  def test_storage_images(self) -> None:
    """What 'storageImages' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::InOutVariable>
    #      QShaderDescription::storageImages() const
    self.assertEqual(len(one.storageImages()), 0)
    self.assertEqual(len(other.storageImages()), 0)

  def test_input_builtin_variables(self) -> None:
    """What 'inputBuiltinVariables' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescription::inputBuiltinVariables() const
    self.assertEqual(len(one.inputBuiltinVariables()), 0)
    self.assertEqual(len(other.inputBuiltinVariables()), 0)

  def test_output_builtin_variables(self) -> None:
    """What 'outputBuiltinVariables' answers."""
    one, other = self.one, self.other
    #  QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescription::outputBuiltinVariables() const
    self.assertEqual(len(one.outputBuiltinVariables()), 0)
    self.assertEqual(len(other.outputBuiltinVariables()), 0)

  def test_tessellation_output_vertex_count(self) -> None:
    """What 'tessellationOutputVertexCount' answers."""
    one, other = self.one, self.other
    #  uint QShaderDescription::tessellationOutputVertexCount() const
    self.assertAnswer(one.tessellationOutputVertexCount(), 0)
    self.assertAnswer(other.tessellationOutputVertexCount(), 0)

  def test_tessellation_mode(self) -> None:
    """What 'tessellationMode' answers."""
    one, other = self.one, self.other
    #  QShaderDescription::TessellationMode
    #      QShaderDescription::tessellationMode() const
    self.assertAnswer(
        one.tessellationMode(),
        QShaderDescription.TessellationMode.UnknownTessellationMode)
    self.assertAnswer(
        other.tessellationMode(),
        QShaderDescription.TessellationMode.UnknownTessellationMode)

  def test_tessellation_winding_order(self) -> None:
    """What 'tessellationWindingOrder' answers."""
    one, other = self.one, self.other
    #  QShaderDescription::TessellationWindingOrder
    #      QShaderDescription::tessellationWindingOrder() const
    self.assertAnswer(
        one.tessellationWindingOrder(),
        QShaderDescription.TessellationWindingOrder
        .UnknownTessellationWindingOrder)
    self.assertAnswer(
        other.tessellationWindingOrder(),
        QShaderDescription.TessellationWindingOrder
        .UnknownTessellationWindingOrder)

  def test_tessellation_partitioning(self) -> None:
    """What 'tessellationPartitioning' answers."""
    one, other = self.one, self.other
    #  QShaderDescription::TessellationPartitioning
    #      QShaderDescription::tessellationPartitioning() const
    self.assertAnswer(
        one.tessellationPartitioning(),
        QShaderDescription.TessellationPartitioning
        .UnknownTessellationPartitioning)
    self.assertAnswer(
        other.tessellationPartitioning(),
        QShaderDescription.TessellationPartitioning
        .UnknownTessellationPartitioning)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QShaderDescription &lhs, const
    #      QShaderDescription &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QShaderDescription(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QShaderDescription &lhs, const
    #      QShaderDescription &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QShaderDescription(), False)

  def test_made(self) -> None:
    """What a new QShaderDescription answers."""
    one, other = self.one, self.other
    #  QShaderDescription::QShaderDescription()
    made = QShaderDescription()
    #  QShaderDescription::QShaderDescription(const QShaderDescription
    #      &other)
    made = QShaderDescription(other)
    made = QShaderDescription(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QShaderDescription::detach()
    one.detach()
    other.detach()

  def test_to_json(self) -> None:
    """What 'toJson' answers."""
    one, other = self.one, self.other
    #  QByteArray QShaderDescription::toJson() const
    self.assertAnswer(one.toJson(), QByteArray(b'{\n}\n'))
    self.assertAnswer(other.toJson(), QByteArray(b'{\n}\n'))
