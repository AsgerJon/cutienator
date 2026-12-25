"""
TestQSkyboxEntity asks each function of QSkyboxEntity what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QSkyboxEntity
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSkyboxEntity(CharonTest):
  """The functions of QSkyboxEntity."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSkyboxEntity()
    self.other = QSkyboxEntity()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QSkyboxEntity::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSkyboxEntity.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSkyboxEntity.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSkyboxEntity.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSkyboxEntity.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QSkyboxEntity::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_base_name(self) -> None:
    """What 'baseName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DExtras::QSkyboxEntity::baseName() const
    self.assertAnswer(one.baseName(), '')
    self.assertAnswer(other.baseName(), '')

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QString Qt3DExtras::QSkyboxEntity::extension() const
    self.assertAnswer(one.extension(), '.png')
    self.assertAnswer(other.extension(), '.png')

  def test_is_gamma_correct_enabled(self) -> None:
    """What 'isGammaCorrectEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QSkyboxEntity::isGammaCorrectEnabled() const
    self.assertAnswer(one.isGammaCorrectEnabled(), False)
    self.assertAnswer(other.isGammaCorrectEnabled(), False)

  def test_set_base_name(self) -> None:
    """What 'setBaseName' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSkyboxEntity::setBaseName(const QString &path)
    one.setBaseName('Hello World')
    self.assertAnswer(one.baseName(), 'Hello World')
    other.setBaseName('abcdefgh')
    self.assertAnswer(other.baseName(), 'abcdefgh')

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSkyboxEntity::setExtension(const QString &extension)
    one.setExtension('Hello World')
    self.assertAnswer(one.extension(), 'Hello World')
    other.setExtension('abcdefgh')
    self.assertAnswer(other.extension(), 'abcdefgh')

  def test_set_gamma_correct_enabled(self) -> None:
    """What 'setGammaCorrectEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSkyboxEntity::setGammaCorrectEnabled(bool enabled)
    one.setGammaCorrectEnabled(True)
    self.assertAnswer(one.isGammaCorrectEnabled(), True)
    other.setGammaCorrectEnabled(False)

  def test_made(self) -> None:
    """What a new QSkyboxEntity answers."""
    #  Qt3DExtras::QSkyboxEntity::QSkyboxEntity(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSkyboxEntity(parent)
    parent2 = QNode()
    made = QSkyboxEntity(parent2)
    made = QSkyboxEntity()

  def test_base_name_changed(self) -> None:
    """What 'baseNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSkyboxEntity::baseNameChanged(const QString &path)
    self.assertEmits(one.baseNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.baseNameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_extension_changed(self) -> None:
    """What 'extensionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSkyboxEntity::extensionChanged(const QString
    #      &extension)
    self.assertEmits(
        one.extensionChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.extensionChanged, ('abcdefgh',), ('abcdefgh',))

  def test_gamma_correct_enabled_changed(self) -> None:
    """What 'gammaCorrectEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSkyboxEntity::gammaCorrectEnabledChanged(bool
    #      enabled)
    self.assertEmits(one.gammaCorrectEnabledChanged, (True,), (True,))
    self.assertEmits(other.gammaCorrectEnabledChanged, (False,), (False,))
