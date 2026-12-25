"""
TestQAxisSetting asks each function of QAxisSetting what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAxisSetting
from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAxisSetting(CharonTest):
  """The functions of QAxisSetting."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAxisSetting()
    self.other = QAxisSetting()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAxisSetting::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QAxisSetting.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAxisSetting.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAxisSetting.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAxisSetting.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAxisSetting::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_dead_zone_radius(self) -> None:
    """What 'deadZoneRadius' answers."""
    one, other = self.one, self.other
    #  float Qt3DInput::QAxisSetting::deadZoneRadius() const
    self.assertAnswer(one.deadZoneRadius(), 0.0)
    self.assertAnswer(other.deadZoneRadius(), 0.0)

  def test_axes(self) -> None:
    """What 'axes' answers."""
    one, other = self.one, self.other
    #  QList<int> Qt3DInput::QAxisSetting::axes() const
    self.assertAnswer(one.axes(), QList[int]([]))
    self.assertAnswer(other.axes(), QList[int]([]))

  def test_is_smooth_enabled(self) -> None:
    """What 'isSmoothEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QAxisSetting::isSmoothEnabled() const
    self.assertAnswer(one.isSmoothEnabled(), False)
    self.assertAnswer(other.isSmoothEnabled(), False)

  def test_set_dead_zone_radius(self) -> None:
    """What 'setDeadZoneRadius' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisSetting::setDeadZoneRadius(float deadZoneRadius)
    one.setDeadZoneRadius(1.5)
    self.assertAnswer(one.deadZoneRadius(), 1.5)
    other.setDeadZoneRadius(0.25)
    self.assertAnswer(other.deadZoneRadius(), 0.25)

  def test_set_axes(self) -> None:
    """What 'setAxes' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisSetting::setAxes(const QList<int> &axes)
    one.setAxes(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    self.assertAnswer(one.axes(), QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setAxes(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))
    self.assertAnswer(other.axes(), QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_smooth_enabled(self) -> None:
    """What 'setSmoothEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisSetting::setSmoothEnabled(bool enabled)
    one.setSmoothEnabled(True)
    self.assertAnswer(one.isSmoothEnabled(), True)
    other.setSmoothEnabled(False)

  def test_made(self) -> None:
    """What a new QAxisSetting answers."""
    #  Qt3DInput::QAxisSetting::QAxisSetting(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAxisSetting(parent)
    parent2 = QNode()
    made = QAxisSetting(parent2)
    made = QAxisSetting()

  def test_dead_zone_radius_changed(self) -> None:
    """What 'deadZoneRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisSetting::deadZoneRadiusChanged(float
    #      deadZoneRadius)
    self.assertEmits(one.deadZoneRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.deadZoneRadiusChanged, (0.25,), (0.25,))

  def test_axes_changed(self) -> None:
    """What 'axesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisSetting::axesChanged(const QList<int> &axes)
    self.assertEmits(
        one.axesChanged,
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),),
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),))
    self.assertEmits(
        other.axesChanged,
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),),
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),))

  def test_smooth_changed(self) -> None:
    """What 'smoothChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAxisSetting::smoothChanged(bool smooth)
    self.assertEmits(one.smoothChanged, (True,), (True,))
    self.assertEmits(other.smoothChanged, (False,), (False,))
