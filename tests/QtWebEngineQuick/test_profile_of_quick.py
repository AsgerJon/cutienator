"""
TestProfileOfQuick asks what the pages of QtQuick share. By hand: Qt starts
programs for it, which Charon leaves to it. Nothing comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent
from cutienator.QtCore import QObject, QUrl, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QQmlComponent, QQmlEngine

from tests.kept_test import KeptTest

VIEW = b"""import QtQuick
import QtQuick.Window
import QtWebEngine
Window {
  width: 200; height: 100; visible: true
  WebEngineView { objectName: "web"; anchors.fill: parent }
}
"""
HERE, THERE = QUrl('https://charon.test/a'), QUrl('https://other.test/b')


class TestProfileOfQuick(KeptTest):
  """QQuickWebEngineProfile."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a profile that writes nothing down."""
    super().setUpClass()
    for name in ('QtWebEngineQuick', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    from cutienator import QtWebEngineQuick
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QtWebEngineQuick.initialize()
      cls.app = QGuiApplication(sys.argv[:1])
    if not isinstance(cls.app, QGuiApplication):
      raise SkipTest('a profile needs a QGuiApplication')
    from cutienator.QtWebEngineQuick import QQuickWebEngineProfile
    cls.kind = QQuickWebEngineProfile

  def test_permissions(self) -> None:
    """What a page may do is found by the page, and by what it is."""
    from cutienator.QtWebEngineCore import QWebEnginePermission as May
    kinds, profile = May.PermissionType, self.kind()
    self.assertEqual(len(profile.listAllPermissions()), 0)
    one = profile.queryPermission(HERE, kinds.Geolocation)
    self.assertEqual((one.origin().host(), one.permissionType(),
                      one.state()),
                     ('charon.test', kinds.Geolocation, May.State.Ask))
    for place, kind in ((HERE, kinds.Geolocation),
                        (HERE, kinds.Notifications),
                        (THERE, kinds.Notifications)):
      profile.queryPermission(place, kind).grant()
    profile.queryPermission(THERE, kinds.Geolocation).deny()

    def found(them: Any) -> List[Any]:
      """The place, what it is, and whether it may."""
      return sorted((each.origin().host(), each.permissionType().value,
                     each.state() == May.State.Granted) for each in them)

    where, bell = kinds.Geolocation.value, kinds.Notifications.value
    self.assertEqual(found(profile.listAllPermissions()), sorted([
        ('charon.test', where, True), ('charon.test', bell, True),
        ('other.test', where, False), ('other.test', bell, True)]))
    self.assertEqual(found(profile.listPermissionsForOrigin(THERE)), sorted([
        ('other.test', where, False), ('other.test', bell, True)]))
    self.assertEqual(
        found(profile.listPermissionsForPermissionType(kinds.Geolocation)),
        [('charon.test', where, True), ('other.test', where, False)])

  def test_forgotten(self) -> None:
    """What was fetched is forgotten, and told when it is."""
    profile, heard = self.kind(), []
    profile.clearHttpCacheCompleted.connect(lambda: heard.append(1))
    profile.clearHttpCache()
    self.until(lambda: heard, 60.0)
    self.assertEqual(heard, [1])

  def test_stopped(self) -> None:
    """What a view asks for goes by the program first, which stops it."""
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestInterceptor
    seen, profile = [], self.kind()

    class Wall(QWebEngineUrlRequestInterceptor):
      """Stops all that would go out."""

      def interceptRequest(self, info: Any) -> None:
        """Notes it, and stops it."""
        seen.append(info.requestUrl())
        info.block(info.requestUrl().scheme().startswith('http'))

    wall, engine = Wall(), QQmlEngine()
    profile.setUrlRequestInterceptor(wall)
    component = QQmlComponent(engine)
    component.setData(QByteArray(VIEW), QUrl())
    if 'is not installed' in component.errorString():
      self.skipTest('the module QtWebEngine of QML is not installed here')
    self.assertEqual(component.errorString(), '')
    window, told = component.create(), []
    view = window.findChild(QObject, 'web')
    view.setProperty('profile', QVariant(profile))
    self.assertIs(view.property('profile').value(), profile)
    view.loadingChanged.connect(
        lambda info: told.append(info.status().name))
    view.setProperty('url', QVariant(HERE))
    self.until(lambda: HERE in seen, 60.0)
    self.until(lambda: len(told) > 1, 60.0)
    self.assertNotIn('LoadSucceededStatus', told)
    window.close()
    window.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_default(self) -> None:
    """All views with no profile of their own share one."""
    one = self.kind.defaultProfile()
    self.assertIs(self.kind.defaultProfile(), one)
    self.assertTrue(one.isOffTheRecord())
    self.assertIsNot(self.kind(), one)

  def test_told(self) -> None:
    """A program may tell of a file or of a notification itself."""
    profile = self.kind()
    for name in ('downloadRequested', 'downloadFinished',
                 'presentNotification'):
      heard = []  # type: List[Any]
      signal = getattr(profile, name)
      signal.connect(heard.append)
      signal.emit(None)
      self.assertEqual(heard, [None])
