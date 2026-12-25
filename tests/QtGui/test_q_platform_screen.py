"""
TestQPlatformScreen asks each function of QPlatformScreen what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, Qt
from cutienator.QtGui import QGuiApplication, QPlatformScreen, QTransform

from tests.charon_test import CharonTest


class TestQPlatformScreen(CharonTest):
  """The functions of QPlatformScreen."""

  __needed_application__ = QGuiApplication


  def test_angle_between(self) -> None:
    """What 'angleBetween' answers."""
    #  int QPlatformScreen::angleBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b)
    self.assertAnswer(
        QPlatformScreen.angleBetween(
            Qt.ScreenOrientation.PortraitOrientation,
            Qt.ScreenOrientation.InvertedLandscapeOrientation),
        90)
    self.assertAnswer(
        QPlatformScreen.angleBetween(
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            Qt.ScreenOrientation.InvertedPortraitOrientation),
        90)

  def test_transform_between(self) -> None:
    """What 'transformBetween' answers."""
    #  QTransform QPlatformScreen::transformBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &target)
    self.assertAnswer(
        QPlatformScreen.transformBetween(
            Qt.ScreenOrientation.PortraitOrientation,
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            QRect(2, 3, 40, 30)),
        QTransform(0.0, 1.0, 0.0, -1.0, 0.0, 0.0, 40.0, 0.0, 1.0))
    self.assertAnswer(
        QPlatformScreen.transformBetween(
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            Qt.ScreenOrientation.InvertedPortraitOrientation,
            QRect(-5, 10, 25, 15)),
        QTransform(0.0, 1.0, 0.0, -1.0, 0.0, 0.0, 25.0, 0.0, 1.0))

  def test_map_between(self) -> None:
    """What 'mapBetween' answers."""
    #  QRect QPlatformScreen::mapBetween(Qt::ScreenOrientation a,
    #      Qt::ScreenOrientation b, const QRect &rect)
    self.assertAnswer(
        QPlatformScreen.mapBetween(
            Qt.ScreenOrientation.PortraitOrientation,
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            QRect(2, 3, 40, 30)),
        QRect(3, 2, 30, 40))
    self.assertAnswer(
        QPlatformScreen.mapBetween(
            Qt.ScreenOrientation.InvertedLandscapeOrientation,
            Qt.ScreenOrientation.InvertedPortraitOrientation,
            QRect(-5, 10, 25, 15)),
        QRect(10, -5, 15, 25))
