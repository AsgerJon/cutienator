"""
TestKeptByAProfile asks what a QWebEngineProfile keeps for its pages: small
notes a page leaves, certificates, extensions, files on their way, and
permissions. By hand: it works on files, and Qt alone makes most of what is
asked. Nothing comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import sys
import time
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QList, QUrl, Qt
from cutienator.QtNetwork import QNetworkCookie, QSslCertificate
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HERE, THERE = QUrl('https://charon.test/a'), QUrl('https://other.test/b')


class TestKeptByAProfile(KeptTest, InFolder):
  """QWebEngineProfile, QWebEngineCookieStore and their like."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a profile that writes nothing down; see
    'test_pages'."""
    super().setUpClass()
    for name in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web view needs a QApplication')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

  def over(self, *them: Any) -> None:
    """
    Has Qt remove pages and at last their profile, and waits until nothing
    in the folder changes any more. A profile that is there to the end of
    the program writes down what it keeps then, and makes its folder anew
    for that.

    Parameters
    ----------

    *them : Any
      The pages and the profile, in the order they are to go.
    """
    looks, gone = [(None, 0.)], []  # type: Any
    for one in them:
      one.destroyed.connect(lambda: gone.append(1))
      one.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertEqual(len(gone), len(them))

    def isQuiet() -> bool:
      """Looks at all files. The last that comes is that of the settings;
      without it nothing may change for longer."""
      seen, now, wait = {}, time.monotonic(), 3.0
      for place, _, names in os.walk(self.folder):
        for name in names:
          try:
            found = os.stat(os.path.join(place, name))
            seen[place, name] = found.st_mtime, found.st_size
          except OSError:  # It has just gone.
            seen[place, name] = None
          if name == 'user_prefs.json':
            wait = .3
      if looks[-1][0] != seen:
        looks.append((seen, now))
      return now - looks[-1][1] > wait

    self.until(isQuiet, 60.0)

  @staticmethod
  def note(name: str, value: str) -> QNetworkCookie:
    """Gives one that goes with the program."""
    one = QNetworkCookie(name.encode(), value.encode())
    one.setPath('/')
    one.setSecure(True)
    return one

  def test_notes(self) -> None:
    """Notes are kept by where they belong, told of, and go."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineProfile
    profile, come, gone = QWebEngineProfile(), [], []
    #  Notes are kept from the first page on.
    page, done = QWebEnginePage(profile), []
    page.loadFinished.connect(done.append)
    page.setHtml('<title>hay</title>', HERE)
    self.until(lambda: done, 60.0)
    store = profile.cookieStore()
    store.cookieAdded.connect(lambda one: come.append(
        (bytes(one.name()), bytes(one.value()), one.domain())))
    store.cookieRemoved.connect(lambda one: gone.append(bytes(one.name())))
    store.loadAllCookies()
    store.setCookie(self.note('hay', 'needle'), HERE)
    store.setCookie(self.note('stack', 'straw'), THERE)
    self.until(lambda: len(come) == 2, 60.0)
    self.assertEqual(sorted(come), [
        (b'hay', b'needle', 'charon.test'),
        (b'stack', b'straw', 'other.test')])
    store.deleteCookie(self.note('hay', 'needle'), HERE)
    self.until(lambda: gone, 60.0)
    self.assertEqual(gone, [b'hay'])
    store.deleteAllCookies()
    self.until(lambda: len(gone) == 2, 60.0)
    self.assertEqual(gone, [b'hay', b'stack'])
    store.setCookie(self.note('late', 'one'), HERE)
    self.until(lambda: len(come) == 3, 60.0)
    store.deleteSessionCookies()
    self.until(lambda: len(gone) == 3, 60.0)
    self.assertEqual(gone[2], b'late')

  def test_notes_filtered(self) -> None:
    """What a program is asked with before a note is kept, copied."""
    from cutienator.QtWebEngineCore import QWebEngineCookieStore as Store
    one = Store.FilterRequest()
    for isOther in (True, False):
      one.origin, one.firstPartyUrl = THERE, HERE
      one.thirdParty = isOther
      copy = Store.FilterRequest(one)
      one.origin, one.thirdParty = HERE, not isOther
      self.assertEqual(
          (copy.origin, copy.firstPartyUrl, copy.thirdParty),
          (THERE, HERE, isOther))

  def test_told_by_a_program(self) -> None:
    """A program may tell of a note itself."""
    store, heard = self.profile.cookieStore(), []
    for name in ('cookieAdded', 'cookieRemoved'):
      signal = getattr(store, name)
      signal.connect(lambda one: heard.append(bytes(one.name())))
      signal.emit(self.note(name, 'x'))
    self.assertEqual(heard, [b'cookieAdded', b'cookieRemoved'])

  def test_built(self) -> None:
    """A profile is made as the builder was told."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineProfileBuilder
    one, kinds = QWebEngineProfileBuilder(), QWebEngineProfile
    kept, passing = self.folder + '/kept', self.folder + '/passing'
    trusted = QList[QSslCertificate]()
    if shutil.which('openssl'):
      trusted.append(self.certificate())
    for name, value in (
        ('PersistentStoragePath', kept), ('CachePath', passing),
        ('HttpCacheType', kinds.HttpCacheType.NoCache),
        ('PersistentCookiesPolicy',
         kinds.PersistentCookiesPolicy.ForcePersistentCookies),
        ('HttpCacheMaximumSize', 1 << 20),
        ('PersistentPermissionsPolicy',
         kinds.PersistentPermissionsPolicy.StoreInMemory),
        ('AdditionalTrustedCertificates', trusted)):
      back = getattr(one, 'set%s' % name)(value)
      self.assertIsInstance(back, QWebEngineProfileBuilder)
    profile = one.createProfile('hay')
    self.assertEqual(profile.storageName(), 'hay')
    self.assertFalse(profile.isOffTheRecord())
    self.assertEqual(profile.persistentStoragePath(), kept)
    self.assertEqual(profile.cachePath(), passing)
    self.assertEqual(profile.httpCacheType(), kinds.HttpCacheType.NoCache)
    self.assertEqual(profile.persistentCookiesPolicy(),
                     kinds.PersistentCookiesPolicy.ForcePersistentCookies)
    self.assertEqual(
        profile.persistentPermissionsPolicy(),
        kinds.PersistentPermissionsPolicy.StoreInMemory)
    self.assertEqual(profile.httpCacheMaximumSize(), 1 << 20)
    self.assertEqual([*profile.additionalTrustedCertificates()], [*trusted])
    #  Two would write over each other.
    self.assertIsNone(one.createProfile('stack'))
    plain = QWebEngineProfileBuilder.createOffTheRecordProfile()
    self.assertTrue(plain.isOffTheRecord())
    self.assertEqual(plain.storageName(), '')
    self.assertEqual(len(plain.additionalTrustedCertificates()), 0)
    self.over(profile)

  def certificate(self) -> QSslCertificate:
    """Gives one that signs itself."""
    import subprocess
    subprocess.run(
        ['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
         '-keyout', 'key.pem', '-out', 'cert.pem', '-days', '2', '-subj',
         '/CN=charon.test'], stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=True)
    one = QSslCertificate(self.read('cert.pem'))
    self.assertFalse(one.isNull())
    return one

  def test_certificates(self) -> None:
    """What the program shows of itself is kept in memory."""
    from cutienator.QtNetwork import QSsl, QSslKey
    from cutienator.QtWebEngineCore import QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineClientCertificateStore
    if shutil.which('openssl') is None:
      self.skipTest("the program 'openssl' is not there")
    profile = QWebEngineProfile()
    store = profile.clientCertificateStore()
    self.assertIsInstance(store, QWebEngineClientCertificateStore)
    self.assertEqual(len(store.certificates()), 0)
    made = []  # type: List[QSslCertificate]
    for _ in range(2):
      made.append(self.certificate())
      store.add(made[-1], QSslKey(
          self.read('key.pem'), QSsl.KeyAlgorithm.Rsa))
    self.assertEqual(len(store.certificates()), 2)
    store.remove(made[0])
    self.assertEqual([*store.certificates()], [made[1]])
    store.add(made[1], QSslKey(
        self.read('key.pem'), QSsl.KeyAlgorithm.Rsa))
    store.clear()
    self.assertEqual(len(store.certificates()), 0)

  def test_default(self) -> None:
    """All pages with no profile of their own share one."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineProfile
    one = QWebEngineProfile.defaultProfile()
    self.assertIs(QWebEngineProfile.defaultProfile(), one)
    self.assertTrue(one.isOffTheRecord())
    page = QWebEnginePage()
    self.assertIs(page.profile(), one)
    self.assertIsNot(self.profile, one)

  def test_permissions(self) -> None:
    """What a page may do is found by the page, and by what it is."""
    from cutienator.QtWebEngineCore import QWebEnginePermission as May
    from cutienator.QtWebEngineCore import QWebEngineProfile
    kinds, profile = May.PermissionType, QWebEngineProfile()
    for place, kind in ((HERE, kinds.Geolocation),
                        (HERE, kinds.Notifications),
                        (THERE, kinds.Notifications)):
      profile.queryPermission(place, kind).grant()

    def found(them: Any) -> List[Any]:
      """The place, what it is, and how it stands."""
      return sorted((each.origin().host(), each.permissionType().value)
                    for each in them if each.state() == May.State.Granted)

    where, bell = kinds.Geolocation.value, kinds.Notifications.value
    self.assertEqual(found(profile.listPermissionsForOrigin(HERE)), sorted([
        ('charon.test', where), ('charon.test', bell)]))
    self.assertEqual(found(profile.listPermissionsForOrigin(THERE)),
                     [('other.test', bell)])
    self.assertEqual(
        found(profile.listPermissionsForPermissionType(kinds.Notifications)),
        [('charon.test', bell), ('other.test', bell)])
    self.assertEqual(found(profile.listPermissionsForPermissionType(
        kinds.Geolocation)), [('charon.test', where)])

  def test_seen_before(self) -> None:
    """Where a page has been is forgotten one by one."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineProfile
    profile = QWebEngineProfile('charon')
    profile.setPersistentStoragePath(self.folder + '/kept')
    one, done = QWebEnginePage(profile), []
    one.loadFinished.connect(done.append)
    self.write('a.html', b'<title>a</title>')
    self.write('b.html', b'<title>b</title>')
    places = [QUrl.fromLocalFile('%s/%s.html' % (self.folder, name))
              for name in 'ab']
    for number, place in enumerate(places):
      one.load(place)
      self.until(lambda: len(done) > number, 60.0)
    self.until(lambda: all(
        profile.visitedLinksContainsUrl(place) for place in places), 60.0)
    profile.clearVisitedLinks(QList[QUrl]([places[0]]))
    self.assertEqual([profile.visitedLinksContainsUrl(place)
                      for place in places], [False, True])
    self.over(one, profile)

  def test_files(self) -> None:
    """A file on its way tells how it goes."""
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest as File
    from cutienator.QtWebEngineCore import QWebEnginePage
    one, heard, come = QWebEnginePage(self.profile), [], []

    def take(file: Any) -> None:
      """Hears all that it tells, and takes it."""
      come.append(file)
      for name in ('totalBytes', 'receivedBytes', 'isFinished',
                   'downloadDirectory', 'downloadFileName', 'isPaused',
                   'interruptReason', 'savePageFormat'):
        getattr(file, '%sChanged' % name).connect(
            lambda name=name: heard.append((name, getattr(file, name)())))
      file.stateChanged.connect(
          lambda state: heard.append(('state', state)))
      file.setDownloadDirectory(self.folder)
      file.setDownloadFileName('own.txt')
      file.setSavePageFormat(File.SavePageFormat.SingleHtmlSaveFormat)
      file.accept()

    self.profile.downloadRequested.connect(take)
    try:
      one.download(QUrl('data:text/plain,needle'), 'other.txt')
      self.until(lambda: come and come[0].isFinished(), 60.0)
    finally:
      self.profile.downloadRequested.disconnect(take)
    self.assertEqual(self.read('own.txt'), b'needle')
    states = File.DownloadState
    for wanted in (
        ('downloadDirectory', self.folder), ('downloadFileName', 'own.txt'),
        ('savePageFormat', File.SavePageFormat.SingleHtmlSaveFormat),
        ('state', states.DownloadInProgress),
        ('state', states.DownloadCompleted), ('receivedBytes', 6),
        ('isFinished', True)):
      self.assertIn(wanted, heard)
    del heard[:]
    for name in ('totalBytes', 'receivedBytes', 'isFinished',
                 'downloadDirectory', 'downloadFileName', 'isPaused',
                 'interruptReason', 'savePageFormat'):
      getattr(come[0], '%sChanged' % name).emit()
      self.assertEqual(
          heard.pop(), (name, getattr(come[0], name)()))
    come[0].stateChanged.emit(states.DownloadCancelled)
    self.assertEqual(heard, [('state', states.DownloadCancelled)])

  def test_file_told_by_a_program(self) -> None:
    """A program may tell the profile's signal itself."""
    heard = []  # type: List[Any]
    self.profile.downloadRequested.connect(heard.append)
    self.profile.downloadRequested.emit(None)
    self.profile.downloadRequested.disconnect(heard.append)
    self.assertEqual(heard, [None])

  def test_extension(self) -> None:
    """An extension is copied into the profile, and taken out again."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    profile = QWebEngineProfile('charon')
    profile.setPersistentStoragePath(self.folder + '/kept')
    one = profile.extensionManager()
    if one is None:
      self.skipTest('this Qt has no extensions')
    self.write('own/manifest.json', (
        b'{"manifest_version": 3, "name": "hay", "version": "1.2"}'))
    come, gone = [], []  # type: Any
    one.installFinished.connect(come.append)
    one.uninstallFinished.connect(gone.append)
    one.installExtension(self.folder + '/own')
    self.until(lambda: come, 60.0)
    mine = come[0]
    self.assertEqual(mine.error(), '')
    self.assertEqual(mine.name(), 'hay')
    self.assertTrue(mine.isInstalled())
    self.assertTrue(mine.path().startswith(one.installPath()), mine.path())
    self.assertIn(mine.id(), [each.id() for each in one.extensions()])
    one.uninstallExtension(mine)
    self.until(lambda: gone, 60.0)
    self.assertEqual(gone[0].id(), mine.id())
    self.assertNotIn(mine.id(), [each.id() for each in one.extensions()])
    for name in ('loadFinished', 'installFinished', 'unloadFinished',
                 'uninstallFinished'):
      heard = []  # type: List[str]
      signal = getattr(one, name)
      signal.connect(lambda each: heard.append(each.name()))
      signal.emit(mine)
      self.assertEqual(heard, ['hay'])
    self.assertFalse(one.event(QEvent(QEvent.Type.EnterWhatsThisMode)))
    self.assertTrue(one.event(QEvent(QEvent.Type.User)))
    self.over(profile)
