"""
TestAskedByAPage has pages ask for what a user has to be asked about: the
whole screen, a kind of address, files, a picture of the screen, a key. By
hand: Qt alone makes what they ask with, and only for one who has pressed a
button. No page comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QAbstractListModel, QCoreApplication, QEvent
from cutienator.QtCore import QModelIndex, QPointF, QStringList, QUrl, Qt
from cutienator.QtGui import QIcon, QMouseEvent
from cutienator.QtNetwork import QAuthenticator
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HOME = QUrl('https://charon.test/a')
DOT = (
    'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAA'
    'DElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC')
PAGE = """<!doctype html><title>hay</title><link rel="icon" href="%s">
<body style="margin:0"><a id="all" href="https://charon.test/b"
style="display:block;height:100px;font-size:40px">stack</a>
<p>needle in the needle</p>""" % DOT
KEY = """navigator.credentials.create({publicKey: {
rp: {name: "hay", id: "charon.test"}, user: {id: new Uint8Array(4),
name: "a", displayName: "b"}, challenge: new Uint8Array(16),
pubKeyCredParams: [{type: "public-key", alg: -7},
{type: "public-key", alg: -257}]}}).then(() => say("made"), say); 1"""


class TestAskedByAPage(KeptTest, InFolder):
  """What a QWebEnginePage tells of, by its signals."""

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

  def shown(self, make: Any = None, isFile: bool = False) -> Any:
    """Gives a view with a page that has loaded, on the screen: one that
    is said to be from HOME, or one that lies in a file."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineSettings
    from cutienator.QtWebEngineWidgets import QWebEngineView
    self.one, done = (make or QWebEnginePage)(self.profile), []
    kinds = QWebEngineSettings.WebAttribute
    for kind in (kinds.FullScreenSupportEnabled, kinds.ScreenCaptureEnabled):
      self.one.settings().setAttribute(kind, True)
    self.view = QWebEngineView(self.one)
    self.addCleanup(self.view.close)
    self.view.resize(300, 200)
    self.view.show()
    self.one.loadFinished.connect(done.append)
    if isFile:
      self.write('page.html', PAGE.encode())
      self.one.load(QUrl.fromLocalFile(self.folder + '/page.html'))
    else:
      self.one.setHtml(PAGE, HOME)
    self.until(lambda: done, 60.0)
    self.run_('window.say = word => { document.title = "" + word; }; 1')
    self.until(lambda: self.view.focusProxy() is not None, 60.0)
    return self.one

  def run_(self, script: str) -> Any:
    """Runs a script in the page, and gives what it says."""
    said = []  # type: List[Any]
    self.one.runJavaScript(script, said.append)
    self.until(lambda: said, 60.0)
    return said[0].value()

  def mouse(self, kind: Any, button: Any) -> None:
    """Has the mouse do something over the link of the page."""
    target, place = self.view.focusProxy(), QPointF(30.0, 30.0)
    self.app.sendEvent(target, QMouseEvent(
        kind, place, target.mapToGlobal(place), button, button,
        Qt.KeyboardModifier.NoModifier))

  def press(self, script: str, isDone: Any) -> None:
    """Has a user press the link, which does something else, until that has
    come about."""
    kinds, left = QEvent.Type, Qt.MouseButton.LeftButton
    self.run_('document.getElementById("all").onclick = event => { '
              'event.preventDefault(); %s }; 1' % script)

    def try_() -> bool:
      """Presses, and says whether it has."""
      if not isDone():
        self.mouse(kinds.MouseButtonPress, left)
        self.mouse(kinds.MouseButtonRelease, left)
        self.app.processEvents()
      return bool(isDone())

    self.until(try_, 60.0)

  def test_whole_screen(self) -> None:
    """A page wants the whole screen, and gives it back."""
    one, asked = self.shown(isFile=True), []

    def take(wish: Any) -> None:
      """Says yes."""
      asked.append((wish.toggleOn(), wish.origin()))
      wish.accept()

    one.fullScreenRequested.connect(take)
    self.press('document.body.requestFullscreen()', lambda: asked)
    self.assertEqual(asked[0], (True, QUrl('file:///')))
    self.until(lambda: self.run_('!!document.fullscreenElement'), 60.0)
    del asked[:]
    one.runJavaScript('document.exitFullscreen(); 1')
    self.until(lambda: asked, 60.0)
    self.assertEqual(asked[0], (False, QUrl('file:///')))
    self.until(lambda: not self.run_('!!document.fullscreenElement'), 60.0)

  def test_not_the_whole_screen(self) -> None:
    """A page is told that it may not have it."""
    one, asked = self.shown(), []

    def refuse(wish: Any) -> None:
      """Says no."""
      asked.append(wish.toggleOn())
      wish.reject()

    one.fullScreenRequested.connect(refuse)
    self.press('document.body.requestFullscreen().then(() => {}, '
               '() => say("no"))', lambda: asked)
    self.assertIs(asked[0], True)
    self.until(
        lambda: not self.run_('!!document.fullscreenElement'), 60.0)

  def test_kind_of_address(self) -> None:
    """A page wants to open all addresses of a kind."""
    one, asked = self.shown(), []

    def look(wish: Any) -> None:
      """Says no to the first and yes to the second."""
      asked.append((wish.scheme(), wish.origin().host(),
                    wish.origin().path()))
      if len(asked) == 1:
        wish.reject()
      else:
        wish.accept()

    one.registerProtocolHandlerRequested.connect(look)
    for name in ('web+hay', 'web+stack'):
      self.run_('navigator.registerProtocolHandler("%s", '
                '"https://charon.test/open?%%s"); 1' % name)
    self.until(lambda: len(asked) == 2, 60.0)
    self.assertEqual(asked, [('web+hay', 'charon.test', '/open'),
                             ('web+stack', 'charon.test', '/open')])
    #  From now on an address of the second kind goes to the page.
    went = []  # type: List[str]

    def go(way: Any) -> None:
      """Notes where it would go, and stays."""
      went.append(way.url().toString())
      way.reject()

    one.navigationRequested.connect(go)
    for name in ('web+hay', 'web+stack'):
      self.run_('location.href = "%s:x"; 1' % name)
    self.until(lambda: went, 60.0)
    self.assertEqual(went, ['https://charon.test/open?web%2Bstack%3Ax'])

  def test_picture_of_the_screen(self) -> None:
    """A page wants to see a screen or a window, and gets neither."""
    one, asked = self.shown(), []

    def look(wish: Any) -> None:
      """Notes what there is to choose from, and says no."""
      models = wish.screensModel(), wish.windowsModel()
      asked.append(models)
      for model in models:
        self.assertIsInstance(model, QAbstractListModel)
        self.assertEqual(model.columnCount(QModelIndex()), 1)
        for row in range(model.rowCount()):
          self.assertIsInstance(
              model.data(model.index(row, 0)).value(), str)
      wish.cancel()

    one.desktopMediaRequested.connect(look)
    self.press(
        'navigator.mediaDevices.getDisplayMedia({video: true}).then('
        '() => say("seen"), () => say("no"))', lambda: asked)
    self.assertIsNot(asked[0][0], asked[0][1])
    self.until(lambda: one.title() == 'no', 60.0)

  def test_file(self) -> None:
    """A page may read the file that was chosen, and asks to write it."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineFileSystemAccessRequest
    self.write('needle.txt', b'stack')
    path, chosen = '%s/needle.txt' % self.folder, []

    class Own(QWebEnginePage):
      """One that has its files chosen by the program."""

      def chooseFiles(self, mode: Any, old: Any, kinds: Any) -> QStringList:
        """Gives the one there is."""
        chosen.append(mode)
        return QStringList([path])

    one, asked = self.shown(Own), []
    flags = QWebEngineFileSystemAccessRequest.AccessFlag

    def look(wish: Any) -> None:
      """Notes it, and says no."""
      asked.append((wish.origin().host(), wish.filePath().toLocalFile(),
                    wish.accessFlags()))
      if len(asked) == 1:
        #  A program may tell of it once more.
        one.fileSystemAccessRequested.emit(wish)
        wish.reject()

    one.fileSystemAccessRequested.connect(look)
    self.press('if (!window.asks) { window.asks = 1; showOpenFilePicker()'
               '.then(([one]) => { window.file = one; }, say); }',
               lambda: chosen)
    self.until(lambda: self.run_('!!window.file'), 60.0)
    #  Each wish wants a press of its own.
    self.press('window.file.requestPermission({mode: "readwrite"}).then('
               'say, () => {})', lambda: asked)
    self.assertEqual(
        chosen[0], QWebEnginePage.FileSelectionMode.FileSelectOpen)
    self.assertEqual(asked[0], asked[1])
    self.assertEqual(asked[0][:2], ('charon.test', path))
    self.assertTrue(asked[0][2] & flags.Write)
    self.until(lambda: one.title() == 'denied', 60.0)
    self.assertEqual(self.read('needle.txt'), b'stack')

  def test_key(self) -> None:
    """A page wants a key to sign with, and the program puts an end to it."""
    from cutienator.QtWebEngineCore import QWebEngineWebAuthUxRequest as Ux
    one, asked, heard = self.shown(), [], []
    one.webAuthUxRequested.connect(asked.append)
    self.press(KEY, lambda: asked)
    wish = asked[0]
    self.assertIsInstance(wish, Ux)
    self.assertEqual(wish.relyingPartyId(), 'charon.test')
    self.assertEqual([*wish.userNames()], [])
    #  It has only begun: how far it is by now is up to the machine, but it
    #  is not over, and nobody has asked for the number of a key.
    states, pin = Ux.WebAuthUxState, wish.pinRequest()
    self.assertNotIn(wish.state(), (
        states.Completed, states.Cancelled, states.RequestFailed))
    self.assertIsInstance(
        wish.requestFailureReason(), Ux.RequestFailureReason)
    self.assertEqual((pin.error, pin.minPinLength, pin.remainingAttempts),
                     (Ux.PinEntryError.NoError, 0, 0))
    wish.stateChanged.connect(heard.append)
    wish.stateChanged.emit(Ux.WebAuthUxState.Completed)
    self.assertEqual(heard, [Ux.WebAuthUxState.Completed])
    wish.cancel()
    self.until(lambda: one.title().startswith('NotAllowedError'), 60.0)

  def test_link(self) -> None:
    """The mouse is over a link, and leaves it."""
    one, heard = self.shown(), []
    one.linkHovered.connect(heard.append)
    kinds, none = QEvent.Type, Qt.MouseButton.NoButton

    def over() -> bool:
      """Moves the mouse, until the page has heard it."""
      self.mouse(kinds.MouseMove, none)
      return 'https://charon.test/b' in heard

    self.until(over, 60.0)

  def test_found(self) -> None:
    """What was looked for, how often it is there, and which it is at."""
    one, heard = self.shown(), []
    one.findTextFinished.connect(lambda found: heard.append(
        (found.numberOfMatches(), found.activeMatch())))
    one.findText('needle')
    self.until(lambda: heard, 60.0)
    self.assertEqual(heard[-1], (2, 1))
    one.findText('needle')
    self.until(lambda: heard[-1] == (2, 2), 60.0)

  def test_icon(self) -> None:
    """The small picture of the page comes."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one, heard = QWebEnginePage(self.profile), []
    one.iconChanged.connect(heard.append)
    one.setHtml(PAGE, HOME)
    self.until(lambda: heard and not heard[-1].isNull(), 60.0)
    self.assertIsInstance(heard[-1], QIcon)
    self.assertFalse(one.icon().isNull())

  def test_printed(self) -> None:
    """A part of a page wants to be printed, and is by itself."""
    one, heard = self.shown(), []
    one.printRequestedByFrame.connect(heard.append)
    self.run_('var part = document.createElement("iframe"); part.name = '
              '"part"; part.srcdoc = "<p>needle</p>"; part.onload = () => '
              'part.contentWindow.print(); document.body.append(part); 1')
    self.until(lambda: heard, 60.0)
    frame, sheets = heard[0], []
    self.assertEqual(frame.name(), 'part')
    self.assertFalse(frame.isMainFrame())
    path = '%s/part.pdf' % self.folder
    one.pdfPrintingFinished.connect(
        lambda place, isDone: sheets.append((place, isDone)))
    frame.printToPdf(path)
    self.until(lambda: sheets, 60.0)
    self.assertEqual(sheets, [(path, True)])
    self.assertEqual(self.read('part.pdf')[:5], b'%PDF-')

  def test_told_by_a_program(self) -> None:
    """What Qt tells only of the network a program may tell itself."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one, heard = QWebEnginePage(self.profile), []
    who = QAuthenticator()
    who.setRealm('hay')
    who.setUser('needle')

    def hear(*args: Any) -> None:
      """Notes it, and says who it is."""
      heard.append((args[0], args[1].realm(), args[1].user(), args[2:]))
      args[1].setPassword('stack')

    for name, more in (('authenticationRequired', ()),
                       ('proxyAuthenticationRequired', ('proxy.test',))):
      signal = getattr(one, name)
      signal.connect(hear)
      who.setPassword('')
      signal.emit(HOME, who, *more)
      self.assertEqual(heard.pop(), (HOME, 'hay', 'needle', more))
      self.assertEqual(who.password(), 'stack')

  def test_requests_of_room(self) -> None:
    """A request for room is equal to itself alone: Qt declares '==' and
    '!=' for it and says that neither is to be reached (the ledger's
    P377)."""
    from cutienator.QtWebEngineCore import QWebEngineQuotaRequest
    one, other = QWebEngineQuotaRequest(), QWebEngineQuotaRequest()
    self.assertTrue(one == one)
    self.assertFalse(one != one)
    self.assertFalse(one == other)
    self.assertTrue(one != other)

  def test_signals_of_a_program(self) -> None:
    """Each signal carries what it is handed, whoever tells it."""
    from cutienator.QtWebEngineCore import QWebEngineDesktopMediaRequest
    from cutienator.QtWebEngineCore import QWebEngineFindTextResult
    from cutienator.QtWebEngineCore import QWebEngineFrame
    from cutienator.QtWebEngineCore import QWebEngineFullScreenRequest
    from cutienator.QtWebEngineCore import QWebEngineLoadingInfo
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEnginePermission
    from cutienator.QtWebEngineCore import QWebEngineQuotaRequest
    from cutienator.QtWebEngineCore import (
        QWebEngineRegisterProtocolHandlerRequest)
    one, place = QWebEnginePage(self.profile), 'https://charon.test/b'
    may = self.profile.queryPermission(
        HOME, QWebEnginePermission.PermissionType.Notifications)
    for name, value, look in (
        ('linkHovered', place, lambda each: each == place),
        ('iconChanged', QIcon(), lambda each: each.isNull()),
        ('findTextFinished', QWebEngineFindTextResult(),
         lambda each: each.numberOfMatches() == 0),
        ('printRequestedByFrame', QWebEngineFrame(),
         lambda each: not each.isValid()),
        ('printRequestedByFrame', one.mainFrame(),
         lambda each: each.isMainFrame()),
        ('permissionRequested', may,
         lambda each: each.origin().host() == 'charon.test'),
        ('loadingChanged', QWebEngineLoadingInfo(), None),
        ('fullScreenRequested', QWebEngineFullScreenRequest(), None),
        ('quotaRequested', QWebEngineQuotaRequest(), None),
        ('registerProtocolHandlerRequested',
         QWebEngineRegisterProtocolHandlerRequest(), None),
        ('desktopMediaRequested', QWebEngineDesktopMediaRequest(), None),
        ('webAuthUxRequested', None, lambda each: each is None)):
      with self.subTest(name=name):
        heard = []  # type: List[Any]
        signal = getattr(one, name)
        signal.connect(heard.append)
        signal.emit(value)
        signal.disconnect(heard.append)
        self.assertEqual(len(heard), 1)
        self.assertIsInstance(heard[0], type(value))
        if look is not None:
          self.assertTrue(look(heard[0]))

  def test_ways_told_again(self) -> None:
    """A way a page wants to go, and a window it wants, told twice."""
    from cutienator.QtWebEngineCore import QWebEngineSettings
    one, asked = self.shown(), []
    one.settings().setAttribute(
        QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, True)

    def go(way: Any) -> None:
      """Tells of it once more, and says no."""
      asked.append(way.url().path())
      if len(asked) == 1:
        one.navigationRequested.emit(way)
        way.actionChanged.connect(lambda: asked.append('changed'))
        way.actionChanged.emit()
        way.reject()

    def give(window: Any) -> None:
      """Tells of it once more, and gives none."""
      asked.append(window.requestedUrl().toString())
      if len(asked) == 1:
        one.newWindowRequested.emit(window)

    one.navigationRequested.connect(go)
    one.runJavaScript('location.href = "https://charon.test/b"; 1')
    self.until(lambda: len(asked) >= 3, 60.0)
    self.assertEqual(asked[:3], ['/b', '/b', 'changed'])
    one.navigationRequested.disconnect(go)
    del asked[:]
    one.newWindowRequested.connect(give)
    one.runJavaScript('window.open("about:blank"); 1')
    self.until(lambda: asked, 60.0)
    self.assertEqual(asked, ['about:blank'] * 2)

  def test_allowed(self) -> None:
    """The program says beforehand what a page may do."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEnginePermission as May
    from cutienator.QtWebEngineCore import QWebEngineProfile
    profile = QWebEngineProfile()
    one, ways = QWebEnginePage(profile), QWebEnginePage.PermissionPolicy
    what = QWebEnginePage.Feature.Notifications
    for way, wanted in (
        (ways.PermissionGrantedByUser, May.State.Granted),
        (ways.PermissionDeniedByUser, May.State.Denied)):
      one.setFeaturePermission(HOME, what, way)
      self.assertEqual(profile.queryPermission(
          HOME, May.PermissionType.Notifications).state(), wanted)

  def test_back(self) -> None:
    """A page goes to a place it has been at, out of a list."""
    from cutienator.QtWebEngineCore import QWebEngineHttpRequest
    from cutienator.QtWebEngineCore import QWebEnginePage
    one, done = QWebEnginePage(self.profile), []
    one.loadFinished.connect(done.append)
    places = []  # type: List[QUrl]
    for number, name in enumerate('abc', 1):
      self.write(name + '.html', b'<title>%s</title>' % name.encode())
      places.append(QUrl.fromLocalFile(
          '%s/%s.html' % (self.folder, name)))
      one.load(QWebEngineHttpRequest(places[-1]))
      self.until(lambda: len(done) == number, 60.0)
    self.assertEqual(done, [True] * 3)
    self.until(lambda: one.title() == 'c', 60.0)
    way = one.history()
    self.assertEqual([each.url() for each in way.items()], places)
    self.assertEqual(way.currentItemIndex(), 2)
    way.goToItem(way.itemAt(0))
    #  The name of the page may come before its address does.
    self.until(lambda: one.title() == 'a' and one.url() == places[0], 60.0)
    self.until(lambda: way.currentItemIndex() == 0, 60.0)

  def test_letters(self) -> None:
    """The kind of letters a page has when it says none."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineSettings
    kinds = QWebEngineSettings.FontFamily
    one = QWebEnginePage(self.profile).settings()
    before = one.fontFamily(kinds.SerifFont)
    self.assertNotEqual(before, 'Needle')
    one.setFontFamily(kinds.SerifFont, 'Needle')
    self.assertEqual(one.fontFamily(kinds.SerifFont), 'Needle')
    self.assertNotEqual(one.fontFamily(kinds.FixedFont), 'Needle')
    one.resetFontFamily(kinds.SerifFont)
    self.assertEqual(one.fontFamily(kinds.SerifFont), before)
