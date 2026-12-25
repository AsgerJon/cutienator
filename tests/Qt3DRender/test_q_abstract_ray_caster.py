"""
TestQAbstractRayCaster asks each function of QAbstractRayCaster what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QAbstractRayCaster
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractRayCaster(CharonTest):
  """The functions of QAbstractRayCaster."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractRayCaster()
    self.other = QAbstractRayCaster()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QAbstractRayCaster::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QAbstractRayCaster.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractRayCaster.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractRayCaster.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractRayCaster.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QAbstractRayCaster::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_run_mode(self) -> None:
    """What 'runMode' answers."""
    one, other = self.one, self.other
    #  RunMode Qt3DRender::QAbstractRayCaster::runMode() const
    self.assertAnswer(one.runMode(), QAbstractRayCaster.RunMode.SingleShot)
    self.assertAnswer(other.runMode(), QAbstractRayCaster.RunMode.SingleShot)

  def test_filter_mode(self) -> None:
    """What 'filterMode' answers."""
    one, other = self.one, self.other
    #  FilterMode Qt3DRender::QAbstractRayCaster::filterMode() const
    self.assertAnswer(
        one.filterMode(),
        QAbstractRayCaster.FilterMode.AcceptAnyMatchingLayers)
    self.assertAnswer(
        other.filterMode(),
        QAbstractRayCaster.FilterMode.AcceptAnyMatchingLayers)

  def test_set_run_mode(self) -> None:
    """What 'setRunMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractRayCaster::setRunMode(RunMode runMode)
    one.setRunMode(QAbstractRayCaster.RunMode.SingleShot)
    other.setRunMode(QAbstractRayCaster.RunMode.SingleShot)

  def test_set_filter_mode(self) -> None:
    """What 'setFilterMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractRayCaster::setFilterMode(FilterMode
    #      filterMode)
    one.setFilterMode(QAbstractRayCaster.FilterMode.AcceptAllMatchingLayers)
    self.assertAnswer(
        one.filterMode(),
        QAbstractRayCaster.FilterMode.AcceptAllMatchingLayers)
    other.setFilterMode(
        QAbstractRayCaster.FilterMode.DiscardAllMatchingLayers)
    self.assertAnswer(
        other.filterMode(),
        QAbstractRayCaster.FilterMode.DiscardAllMatchingLayers)

  def test_run_mode_changed(self) -> None:
    """What 'runModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractRayCaster::runModeChanged(Qt3DRender::
    #      QAbstractRayCaster::RunMode runMode)
    self.assertEmits(
        one.runModeChanged,
        (QAbstractRayCaster.RunMode.SingleShot,),
        (QAbstractRayCaster.RunMode.SingleShot,))
    self.assertEmits(
        other.runModeChanged,
        (QAbstractRayCaster.RunMode.SingleShot,),
        (QAbstractRayCaster.RunMode.SingleShot,))

  def test_filter_mode_changed(self) -> None:
    """What 'filterModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractRayCaster::filterModeChanged(Qt3DRender::
    #      QAbstractRayCaster::FilterMode filterMode)
    self.assertEmits(
        one.filterModeChanged,
        (QAbstractRayCaster.FilterMode.AcceptAllMatchingLayers,),
        (QAbstractRayCaster.FilterMode.AcceptAllMatchingLayers,))
    self.assertEmits(
        other.filterModeChanged,
        (QAbstractRayCaster.FilterMode.DiscardAllMatchingLayers,),
        (QAbstractRayCaster.FilterMode.DiscardAllMatchingLayers,))
