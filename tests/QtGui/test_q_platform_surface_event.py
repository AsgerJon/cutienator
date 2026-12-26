"""
TestQPlatformSurfaceEvent asks each function of QPlatformSurfaceEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPlatformSurfaceEvent

from tests.charon_test import CharonTest


class TestQPlatformSurfaceEvent(CharonTest):
  """The functions of QPlatformSurfaceEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlatformSurfaceEvent(
        QPlatformSurfaceEvent.SurfaceEventType.SurfaceAboutToBeDestroyed)
    self.other = QPlatformSurfaceEvent(
        QPlatformSurfaceEvent.SurfaceEventType.SurfaceAboutToBeDestroyed)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QPlatformSurfaceEvent *QPlatformSurfaceEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_surface_event_type(self) -> None:
    """What 'surfaceEventType' answers."""
    one, other = self.one, self.other
    #  SurfaceEventType QPlatformSurfaceEvent::surfaceEventType() const
    self.assertAnswer(
        one.surfaceEventType(),
        QPlatformSurfaceEvent.SurfaceEventType.SurfaceAboutToBeDestroyed)
    self.assertAnswer(
        other.surfaceEventType(),
        QPlatformSurfaceEvent.SurfaceEventType.SurfaceAboutToBeDestroyed)

  def test_made(self) -> None:
    """What a new QPlatformSurfaceEvent answers."""
    one, other = self.one, self.other
    #  QPlatformSurfaceEvent::QPlatformSurfaceEvent(const
    #      QPlatformSurfaceEvent &a0)
    made = QPlatformSurfaceEvent(other)
    made = QPlatformSurfaceEvent(one)
    #  QPlatformSurfaceEvent::QPlatformSurfaceEvent(SurfaceEventType
    #      surfaceEventType)
    made = QPlatformSurfaceEvent(
        QPlatformSurfaceEvent.SurfaceEventType.SurfaceAboutToBeDestroyed)
    made = QPlatformSurfaceEvent(
        QPlatformSurfaceEvent.SurfaceEventType.SurfaceAboutToBeDestroyed)

class TestQPlatformSurfaceEventOfQt(TestQPlatformSurfaceEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
