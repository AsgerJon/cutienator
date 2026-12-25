"""
TestQCoreSettings asks each function of QCoreSettings what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QCoreSettings, QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCoreSettings(CharonTest):
  """The functions of QCoreSettings."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoreSettings()
    self.other = QCoreSettings()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QCoreSettings::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QCoreSettings.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCoreSettings.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCoreSettings.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCoreSettings.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QCoreSettings::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bounding_volumes_enabled(self) -> None:
    """What 'boundingVolumesEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QCoreSettings::boundingVolumesEnabled() const
    self.assertAnswer(one.boundingVolumesEnabled(), True)
    self.assertAnswer(other.boundingVolumesEnabled(), True)

  def test_set_bounding_volumes_enabled(self) -> None:
    """What 'setBoundingVolumesEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QCoreSettings::setBoundingVolumesEnabled(bool
    #      boundingVolumesEnabled)
    one.setBoundingVolumesEnabled(True)
    other.setBoundingVolumesEnabled(False)
    self.assertAnswer(other.boundingVolumesEnabled(), False)

  def test_made(self) -> None:
    """What a new QCoreSettings answers."""
    #  Qt3DCore::QCoreSettings::QCoreSettings(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QCoreSettings(parent)
    parent2 = QNode()
    made = QCoreSettings(parent2)
    made = QCoreSettings()

  def test_bounding_volumes_enabled_changed(self) -> None:
    """What 'boundingVolumesEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QCoreSettings::boundingVolumesEnabledChanged(bool
    #      boundingVolumesEnabled)
    self.assertEmits(one.boundingVolumesEnabledChanged, (True,), (True,))
    self.assertEmits(other.boundingVolumesEnabledChanged, (False,), (False,))
