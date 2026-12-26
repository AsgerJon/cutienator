"""
TestQQuick3DTextureProviderExtension asks each function of
QQuick3DTextureProviderExtension what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3D import QQuick3DObject
from cutienator.QtQuick3D import QQuick3DTextureProviderExtension

from tests.charon_test import CharonTest


class TestQQuick3DTextureProviderExtension(CharonTest):
  """The functions of QQuick3DTextureProviderExtension."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuick3DTextureProviderExtension()
    self.other = QQuick3DTextureProviderExtension()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuick3DTextureProviderExtension::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QQuick3DTextureProviderExtension.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QQuick3DTextureProviderExtension.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QQuick3DTextureProviderExtension.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuick3DTextureProviderExtension.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuick3DTextureProviderExtension::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_sampler_hint(self) -> None:
    """What 'samplerHint' answers."""
    one, other = self.one, self.other
    #  SamplerHint QQuick3DTextureProviderExtension::samplerHint() const
    self.assertAnswer(
        one.samplerHint(),
        QQuick3DTextureProviderExtension.SamplerHint.Sampler2D)
    self.assertAnswer(
        other.samplerHint(),
        QQuick3DTextureProviderExtension.SamplerHint.Sampler2D)

  def test_set_sampler_hint(self) -> None:
    """What 'setSamplerHint' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureProviderExtension::setSamplerHint(SamplerHint
    #      newSamplerHint)
    one.setSamplerHint(
        QQuick3DTextureProviderExtension.SamplerHint.Sampler2DArray)
    self.assertAnswer(
        one.samplerHint(),
        QQuick3DTextureProviderExtension.SamplerHint.Sampler2DArray)
    other.setSamplerHint(
        QQuick3DTextureProviderExtension.SamplerHint.SamplerBuffer)
    self.assertAnswer(
        other.samplerHint(),
        QQuick3DTextureProviderExtension.SamplerHint.SamplerBuffer)

  def test_made(self) -> None:
    """What a new QQuick3DTextureProviderExtension answers."""
    #  QQuick3DTextureProviderExtension::QQuick3DTextureProviderExtension(QQu
    #      ick3DObject *parent)
    parent = QQuick3DObject()
    made = QQuick3DTextureProviderExtension(parent)
    parent2 = QQuick3DObject()
    made = QQuick3DTextureProviderExtension(parent2)
    made = QQuick3DTextureProviderExtension()

  def test_sampler_hint_changed(self) -> None:
    """What 'samplerHintChanged' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureProviderExtension::samplerHintChanged()
    self.assertEmits(one.samplerHintChanged, (), ())
    self.assertEmits(other.samplerHintChanged, (), ())

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QQuick3DTextureProviderExtension::surfaceChanged()
    self.assertEmits(one.surfaceChanged, (), ())
    self.assertEmits(other.surfaceChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QQuick3DTextureProviderExtension::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQQuick3DTextureProviderExtensionOfQt(
    TestQQuick3DTextureProviderExtension):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
