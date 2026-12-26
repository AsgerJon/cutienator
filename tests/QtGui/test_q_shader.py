"""
TestQShader asks each function of QShader what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QShader, QShaderCode
from cutienator.QtGui import QShaderDescription, QShaderKey

from tests.charon_test import CharonTest


class TestQShader(CharonTest):
  """The functions of QShader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShader()
    self.other = QShader()

  def test_from_serialized(self) -> None:
    """What 'fromSerialized' answers."""
    #  static QShader QShader::fromSerialized(const QByteArray &data)
    given = QShader.fromSerialized(QByteArray(b'Hello World'))
    self.assertIs(type(given), QShader)
    given = QShader.fromSerialized(QByteArray(b'abcdefgh'))
    self.assertIs(type(given), QShader)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QShader::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_stage(self) -> None:
    """What 'stage' answers."""
    one, other = self.one, self.other
    #  Stage QShader::stage() const
    self.assertAnswer(one.stage(), QShader.Stage.VertexStage)
    self.assertAnswer(other.stage(), QShader.Stage.VertexStage)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QShaderDescription QShader::description() const
    given = one.description()
    self.assertIs(type(given), QShaderDescription)
    given = other.description()
    self.assertIs(type(given), QShaderDescription)

  def test_set_stage(self) -> None:
    """What 'setStage' answers."""
    one, other = self.one, self.other
    #  void QShader::setStage(Stage stage)
    one.setStage(QShader.Stage.TessellationControlStage)
    self.assertAnswer(one.stage(), QShader.Stage.TessellationControlStage)
    other.setStage(QShader.Stage.ComputeStage)
    self.assertAnswer(other.stage(), QShader.Stage.ComputeStage)

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QShader::setDescription(const QShaderDescription &desc)
    one.setDescription(QShaderDescription())
    other.setDescription(QShaderDescription())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QShader &a, const QShader &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QShader(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QShader &a, const QShader &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QShader(), False)

  def test_made(self) -> None:
    """What a new QShader answers."""
    one, other = self.one, self.other
    #  QShader::QShader()
    made = QShader()
    #  QShader::QShader(const QShader &other)
    made = QShader(other)
    made = QShader(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QShader::swap(QShader &other)
    one.swap(other)
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QShader::detach()
    one.detach()
    other.detach()

  def test_serialized(self) -> None:
    """What 'serialized' answers."""
    one, other = self.one, self.other
    #  QByteArray QShader::serialized(SerializedFormatVersion version) const
    self.assertAnswer(
        one.serialized(QShader.SerializedFormatVersion.Qt_6_5),
        QByteArray(b'\x00\x00\x00`x\x9cc``\xe0`\xa0!\x00\x00\x03H\x00\t'))
    self.assertAnswer(
        other.serialized(QShader.SerializedFormatVersion.Qt_6_4),
        QByteArray(
            b'\x00\x00\x00Dx\x9cc```c\xa0\x10\x00\x00\x01\xca\x00\x07'))
    self.assertAnswer(
        one.serialized(),
        QByteArray(b'\x00\x00\x00`x\x9cc``\xe0d\xa0!\x00\x00\x03\xa5\x00\n'))

  def test_available_shaders(self) -> None:
    """What 'availableShaders' answers."""
    one, other = self.one, self.other
    #  QList<QShaderKey> QShader::availableShaders() const
    self.assertEqual(len(one.availableShaders()), 0)
    self.assertEqual(len(other.availableShaders()), 0)

  def test_shader(self) -> None:
    """What 'shader' answers."""
    one, other = self.one, self.other
    #  QShaderCode QShader::shader(const QShaderKey &key) const
    given = one.shader(QShaderKey())
    self.assertIs(type(given), QShaderCode)
    given = other.shader(QShaderKey())
    self.assertIs(type(given), QShaderCode)

  def test_set_shader(self) -> None:
    """What 'setShader' answers."""
    one, other = self.one, self.other
    #  void QShader::setShader(const QShaderKey &key, const QShaderCode
    #      &shader)
    one.setShader(
        QShaderKey(),
        QShaderCode(QByteArray(b'Hello World'), QByteArray(b'abcdefgh')))
    self.assertAnswer(one.isValid(), True)
    self.assertEqual(len(one.availableShaders()), 1)
    other.setShader(QShaderKey(), QShaderCode())
    self.assertAnswer(other.isValid(), True)
    self.assertEqual(len(other.availableShaders()), 1)

  def test_remove_shader(self) -> None:
    """What 'removeShader' answers."""
    one, other = self.one, self.other
    #  void QShader::removeShader(const QShaderKey &key)
    one.removeShader(QShaderKey())
    other.removeShader(QShaderKey())

  def test_native_resource_binding_map(self) -> None:
    """What 'nativeResourceBindingMap' answers."""
    one, other = self.one, self.other
    #  QShader::NativeResourceBindingMap
    #      QShader::nativeResourceBindingMap(const QShaderKey &key) const
    self.assertAnswer(one.nativeResourceBindingMap(QShaderKey()), {})
    self.assertAnswer(other.nativeResourceBindingMap(QShaderKey()), {})

  def test_remove_resource_binding_map(self) -> None:
    """What 'removeResourceBindingMap' answers."""
    one, other = self.one, self.other
    #  void QShader::removeResourceBindingMap(const QShaderKey &key)
    one.removeResourceBindingMap(QShaderKey())
    other.removeResourceBindingMap(QShaderKey())

  def test_separate_to_combined_image_sampler_mapping_list(self) -> None:
    """What 'separateToCombinedImageSamplerMappingList' answers."""
    one, other = self.one, self.other
    #  QShader::SeparateToCombinedImageSamplerMappingList
    #      QShader::separateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key) const
    self.assertEqual(
        len(one.separateToCombinedImageSamplerMappingList(QShaderKey())), 0)
    self.assertEqual(
        len(other.separateToCombinedImageSamplerMappingList(QShaderKey())),
        0)

  def test_remove_separate_to_combined_image_sampler_mapping_list(
      self) -> None:
    """What 'removeSeparateToCombinedImageSamplerMappingList' answers."""
    one, other = self.one, self.other
    #  void QShader::removeSeparateToCombinedImageSamplerMappingList(const
    #      QShaderKey &key)
    one.removeSeparateToCombinedImageSamplerMappingList(QShaderKey())
    other.removeSeparateToCombinedImageSamplerMappingList(QShaderKey())

  def test_remove_native_shader_info(self) -> None:
    """What 'removeNativeShaderInfo' answers."""
    one, other = self.one, self.other
    #  void QShader::removeNativeShaderInfo(const QShaderKey &key)
    one.removeNativeShaderInfo(QShaderKey())
    other.removeNativeShaderInfo(QShaderKey())
