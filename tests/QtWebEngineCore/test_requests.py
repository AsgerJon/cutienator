"""
TestRequests has pages ask for something: a file, a window, a permission, a
notification. By hand: Qt alone makes what they ask with. No page comes from
the network: all lie in memory, and what would go out is stopped first.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent, QPoint
from cutienator.QtCore import QPointF, QUrl, Qt
from cutienator.QtGui import QContextMenuEvent, QMouseEvent, QPageLayout
from cutienator.QtGui import QPageRanges, QPageSize
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HOME = QUrl('https://charon.test/a')
DOT = (
    'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAA'
    'DElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC')
PAGE = """<!doctype html><html lang="en"><head><title>hay</title>
<link rel="icon" href="%s"></head><body style="margin:0;height:3000px">
<a id="link" href="https://charon.test/b" style="display:block;height:60px;
font-size:40px">stack</a><form id="form" action="https://charon.test/c"
method="post"><input name="word" value="needle"></form></body></html>
""" % DOT


class TestRequests(KeptTest, InFolder):
  """What a QWebEnginePage and its QWebEngineProfile are asked for."""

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
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestInterceptor

    class Wall(QWebEngineUrlRequestInterceptor):
      """Stops all that would go out, and notes what it was."""

      def __init__(self) -> None:
        """Nothing has come yet."""
        super().__init__()
        self.seen = []  # type: List[Any]

      def interceptRequest(self, info: Any) -> None:
        """Notes it, and stops it."""
        info.setHttpHeader(QByteArray(b'X-Word'), QByteArray(b'hay'))
        self.seen.append((
            info.requestUrl().toString(), bytes(info.requestMethod()),
            info.resourceType(), info.navigationType(),
            info.firstPartyUrl().isValid(), info.initiator().toString(),
            info.changed(), info.isDownload(),
            bytes(info.httpHeaders().get(b'X-Word', b''))))
        #  A page in memory comes this way too.
        info.block(info.requestUrl().scheme().startswith('http'))

    cls.wall = Wall()
    cls.profile = QWebEngineProfile()
    cls.profile.setUrlRequestInterceptor(cls.wall)

  def page(self, make: Any = None, html: str = PAGE) -> Any:
    """Gives a page that has loaded."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one, done = (make or QWebEnginePage)(self.profile), []
    one.loadFinished.connect(done.append)
    one.setHtml(html, HOME)
    self.until(lambda: done, 60.0)
    self.assertEqual(done, [True])
    #  One nobody sees asks for nothing.
    one.setVisible(True)
    return one

  def run_(self, one: Any, script: str) -> Any:
    """Runs a script in a page, and gives what it says."""
    said = []  # type: List[Any]
    one.runJavaScript(script, said.append)
    self.until(lambda: said, 60.0)
    return said[0].value()

  def test_stopped(self) -> None:
    """A request that would go out is seen first, and stopped."""
    from cutienator.QtWebEngineCore import QWebEngineUrlRequestInfo as Info
    one, done = self.page(), []
    del self.wall.seen[:]
    one.loadFinished.connect(done.append)
    one.load(QUrl('https://charon.test/b'))
    self.assertEqual(one.requestedUrl().path(), '/b')
    self.until(lambda: done, 60.0)
    self.assertEqual(done, [False])
    seen = [each for each in self.wall.seen if each[0].endswith('/b')]
    self.assertEqual(seen[0][:4], (
        'https://charon.test/b', b'GET',
        Info.ResourceType.ResourceTypeMainFrame,
        Info.NavigationType.NavigationTypeTyped))
    self.assertEqual(seen[0][8], b'hay')
    self.assertFalse(seen[0][7])

  def test_ways_to_go(self) -> None:
    """A page asks whether it may go on, and is told."""
    from cutienator.QtWebEngineCore import QWebEngineNavigationRequest as Way
    one, asked = self.page(), []

    def look(way: Any) -> None:
      """Notes the way, and lets nothing through."""
      asked.append((way.url().path(), way.isMainFrame(), way.hasFormData(),
                    way.navigationType(), way.isUserInitiated()))
      way.accept()
      way.reject()

    one.navigationRequested.connect(look)
    one.runJavaScript('document.getElementById("link").click()')
    self.until(lambda: asked, 60.0)
    one.runJavaScript('document.getElementById("form").submit()')
    self.until(lambda: len(asked) > 1, 60.0)
    kind = Way.NavigationType
    self.assertEqual(asked[0][:4], (
        '/b', True, False, kind.LinkClickedNavigation))
    self.assertEqual(asked[1][:4], (
        '/c', True, True, kind.FormSubmittedNavigation))
    self.assertEqual(one.url(), HOME)

  def test_file(self) -> None:
    """A page offers a file, and the program takes it."""
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest as File
    one, come = self.page(), []

    def take(file: Any) -> None:
      """Says where it goes, and takes it."""
      self.assertEqual(file.state(), File.DownloadState.DownloadRequested)
      file.setDownloadDirectory(os.path.abspath('.'))
      file.setDownloadFileName('own.txt')
      come.append(file)
      file.accept()

    self.profile.downloadRequested.connect(take)
    try:
      one.download(QUrl('data:text/plain,needle'), 'other.txt')
      self.until(lambda: come and come[0].isFinished(), 60.0)
    finally:
      self.profile.downloadRequested.disconnect(take)
    file = come[0]
    self.assertEqual(file.state(), File.DownloadState.DownloadCompleted)
    self.assertEqual(file.suggestedFileName(), 'other.txt')
    self.assertEqual(file.downloadFileName(), 'own.txt')
    self.assertEqual(file.downloadDirectory(), os.path.abspath('.'))
    self.assertEqual(self.read('own.txt'), b'needle')
    self.assertEqual(file.receivedBytes(), 6)
    self.assertEqual(file.totalBytes(), 6)
    self.assertEqual(file.mimeType(), 'text/plain')
    self.assertEqual(file.url().scheme(), 'data')
    self.assertEqual(
        file.interruptReason(), File.DownloadInterruptReason.NoReason)
    self.assertIsInstance(file.interruptReasonString(), str)
    self.assertFalse(file.isPaused())
    self.assertFalse(file.isSavePageDownload())
    self.assertGreaterEqual(file.id(), 0)
    self.assertIs(file.page(), one)

  def test_page_saved(self) -> None:
    """The page itself becomes a file; one that is not wanted is let go."""
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest as File
    one, come, shapes = self.page(), [], File.SavePageFormat

    def look(file: Any) -> None:
      """Notes it."""
      come.append((file, file.isSavePageDownload(), file.savePageFormat()))
      file.setSavePageFormat(shapes.MimeHtmlSaveFormat)

    self.profile.downloadRequested.connect(look)
    try:
      one.save(os.path.abspath('page.mhtml'), shapes.MimeHtmlSaveFormat)
      self.until(lambda: come and come[0][0].isFinished(), 60.0)
      self.assertEqual(come[0][1:], (True, shapes.MimeHtmlSaveFormat))
      self.assertIn(b'hay', self.read('page.mhtml'))
      one.download(QUrl('data:text/plain,not wanted'))
      self.until(lambda: len(come) > 1, 60.0)
      last = come[1][0]
      last.pause()
      last.resume()
      last.cancel()
      self.until(last.isFinished, 60.0)
      self.assertEqual(last.state(), File.DownloadState.DownloadCancelled)
    finally:
      self.profile.downloadRequested.disconnect(look)

  def test_window(self) -> None:
    """A page asks for another window, and gets a page."""
    from cutienator.QtWebEngineCore import QWebEngineNewWindowRequest as New
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineSettings
    one, asked = self.page(), []
    one.settings().setAttribute(
        QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, True)
    others = [QWebEnginePage(self.profile), QWebEnginePage(self.profile)]

    def give(window: Any) -> None:
      """Gives it one of the two, the second in the other way."""
      asked.append((window.destination(), window.requestedUrl().toString(),
                    window.isUserInitiated(), window.requestedGeometry()))
      if len(asked) < 2:
        window.openIn(others[0])
      else:
        others[1].acceptAsNewWindow(window)

    one.newWindowRequested.connect(give)
    for count in (1, 2):
      one.runJavaScript(
          'window.open("about:blank", "", "width=200,height=100"); 1')
      self.until(lambda: len(asked) == count, 60.0)
    self.assertEqual(asked[0][0], New.DestinationType.InNewDialog)
    self.assertEqual(asked[0][1], 'about:blank')
    self.assertEqual(
        (asked[0][3].width(), asked[0][3].height()), (200, 100))
    self.until(lambda: others[1].url().toString() == 'about:blank', 60.0)

  def test_window_of_a_class(self) -> None:
    """A class of a program makes the page for it."""
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineSettings
    made, said = [], []

    class Own(QWebEnginePage):
      """Makes one of its own, and answers what the page says."""

      def createWindow(self, kind: Any) -> QWebEnginePage:
        """Notes the kind, and makes one."""
        made.append((kind, QWebEnginePage(self.profile())))
        return made[-1][1]

      def javaScriptAlert(self, origin: QUrl, message: str) -> None:
        """Notes what is said."""
        said.append(message)

      def javaScriptConfirm(self, origin: QUrl, message: str) -> bool:
        """Says yes."""
        said.append(message)
        return True

      def javaScriptPrompt(self, origin: QUrl, message: str, before: str,
                           result: Any) -> bool:
        """Says no."""
        said.append((message, before))
        return False

    one = self.page(Own)
    one.settings().setAttribute(
        QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, True)
    one.runJavaScript('window.open("about:blank"); 1')
    self.until(lambda: made, 60.0)
    self.assertEqual(
        made[0][0], QWebEnginePage.WebWindowType.WebBrowserTab)
    self.assertIs(self.run_(one, 'alert("a"); confirm("b")'), True)
    self.assertIsNone(self.run_(one, 'prompt("c", "d")'))
    self.assertEqual(said, ['a', 'b', ('c', 'd')])

  def test_permission(self) -> None:
    """A page asks where it is, and is told that it may not know."""
    from cutienator.QtWebEngineCore import QWebEnginePermission as May
    one, asked = self.page(), []

    def look(may: Any) -> None:
      """Notes it, and says no."""
      asked.append((may.permissionType(), may.origin().host(), may.state(),
                    may.isValid()))
      may.deny()

    one.permissionRequested.connect(look)
    one.runJavaScript(
        'navigator.geolocation.getCurrentPosition(() => {}, '
        'e => { document.title = "no " + e.code; }); 1')
    self.until(lambda: asked, 60.0)
    self.assertEqual(asked[0], (
        May.PermissionType.Geolocation, 'charon.test', May.State.Ask, True))
    self.until(lambda: one.title() == 'no 1', 60.0)
    self.profile.queryPermission(
        HOME, May.PermissionType.Geolocation).reset()

  def test_notification(self) -> None:
    """A page tells something, and the program shows it itself."""
    from cutienator.QtWebEngineCore import QWebEnginePermission as May
    told = []
    self.profile.setNotificationPresenter(told.append)
    self.profile.queryPermission(
        HOME, May.PermissionType.Notifications).grant()
    one = self.page()
    self.assertEqual(self.run_(one, 'Notification.permission'), 'granted')
    one.runJavaScript(
        'var n = new Notification("hay", {body: "stack", tag: "t", '
        'lang: "da", dir: "rtl"}); for (const each of ["show", "click", '
        '"close"]) n["on" + each] = () => { document.title = each; }; 1')
    self.until(lambda: told, 60.0)
    note, closed = told[0], []
    self.assertEqual(
        (note.title(), note.message(), note.tag(), note.language()),
        ('hay', 'stack', 't', 'da'))
    self.assertEqual(note.origin().host(), 'charon.test')
    self.assertEqual(note.direction(), Qt.LayoutDirection.RightToLeft)
    self.assertTrue(note.icon().isNull())
    self.assertTrue(note.matches(note))
    note.closed.connect(lambda: closed.append(1))
    for name in ('show', 'click', 'close'):
      getattr(note, name)()
      self.until(lambda: one.title() == name, 60.0)
    #  Told where the page itself closes one.
    self.assertEqual(closed, [])
    one.runJavaScript('var m = new Notification("other"); 1')
    self.until(lambda: len(told) == 2, 60.0)
    told[1].closed.connect(lambda: closed.append(2))
    told[1].show()
    self.assertFalse(told[1].matches(note))
    one.runJavaScript('m.close(); 1')
    self.until(lambda: closed, 60.0)
    self.profile.setNotificationPresenter(None)

  def test_extension(self) -> None:
    """An extension is loaded from a folder, turned off, and goes."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    #  One that writes nothing down takes none.
    profile = QWebEngineProfile('charon')
    profile.setPersistentStoragePath(os.path.abspath('kept'))
    one, done = profile.extensionManager(), []
    if one is None:
      self.skipTest('this Qt has no extensions')
    os.mkdir('own')
    self.write(os.path.join('own', 'manifest.json'), (
        b'{"manifest_version": 3, "name": "hay", "version": "1.2"}'))
    self.assertIsInstance(one.installPath(), str)
    one.loadFinished.connect(done.append)
    one.loadExtension(os.path.abspath('own'))
    self.until(lambda: done, 60.0)
    mine = done[0]
    self.assertEqual(mine.error(), '')
    self.assertEqual(mine.name(), 'hay')
    self.assertTrue(mine.isLoaded())
    self.assertIn(mine.id(), [each.id() for each in one.extensions()])
    one.setExtensionEnabled(mine, False)
    self.assertFalse(next(
        each for each in one.extensions()
        if each.id() == mine.id()).isEnabled())
    gone = []
    one.unloadFinished.connect(gone.append)
    one.unloadExtension(mine)
    self.until(lambda: gone, 60.0)
    self.assertNotIn(mine.id(), [each.id() for each in one.extensions()])

  def test_rest_of_a_page(self) -> None:
    """Its picture, how large it is, its paper, and its tools."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    icons, sheets = [], []
    one = QWebEnginePage(self.profile)
    one.iconUrlChanged.connect(icons.append)
    done = []
    one.loadFinished.connect(done.append)
    one.setHtml(PAGE, HOME)
    self.until(lambda: done and icons, 60.0)
    one.setVisible(True)
    self.assertTrue(one.isVisible())
    self.assertEqual(icons[0].scheme(), 'data')
    self.until(lambda: not one.icon().isNull(), 60.0)
    self.assertGreaterEqual(one.contentsSize().height(), 0.0)
    self.assertEqual(one.scrollPosition(), QPointF(0.0, 0.0))
    self.assertIn(one.recommendedState(), [*QWebEnginePage.LifecycleState])
    one.replaceMisspelledWord('hay')
    one.setUrlRequestInterceptor(None)
    layout, ranges = QPageLayout(), QPageRanges()
    one.pdfPrintingFinished.connect(
        lambda path, isDone: sheets.append((path, isDone)))
    path = os.path.abspath('page.pdf')
    one.printToPdf(path)
    self.until(lambda: sheets, 60.0)
    self.assertEqual(sheets, [(path, True)])
    self.assertEqual(self.read('page.pdf')[:5], b'%PDF-')
    data = []
    layout.setPageSize(QPageSize(QPageSize.PageSizeId.A5))
    one.printToPdf(data.append, layout, ranges)
    self.until(lambda: data, 60.0)
    self.assertEqual(bytes(data[0])[:5], b'%PDF-')
    other = QWebEnginePage(self.profile)
    other.setInspectedPage(one)
    self.assertIs(other.inspectedPage(), one)
    self.assertIs(one.devToolsPage(), other)
    other.setInspectedPage(None)
    self.assertIsNone(one.devToolsPage())

  def test_view(self) -> None:
    """A page on the screen, its menu, and what is done with it."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineContextMenuRequest
    from cutienator.QtWebEngineWidgets import QWebEngineView
    kind, seen = QWebEnginePage.WebAction, []

    class Own(QWebEngineView):
      """Has its menu made and shown by nobody."""

      def contextMenuEvent(self, event: QContextMenuEvent) -> None:
        """Notes that one is wanted."""
        seen.append(event.pos())

    page = self.page()
    one = Own(page)
    self.assertIs(one.page(), page)
    self.assertIs(QWebEngineView.forPage(page), one)
    self.assertEqual(one.title(), 'hay')
    self.assertEqual(one.url(), HOME)
    self.assertTrue(one.sizeHint().isValid())
    self.assertIs(one.history(), page.history())
    self.assertIs(one.settings(), page.settings())
    self.assertIsNotNone(one.pageAction(kind.SelectAll))
    self.assertKept(one, 'zoomFactor', 1.5, 1.0, signal='none')
    one.resize(300, 200)
    one.show()
    self.until(lambda: one.focusProxy() is not None, 60.0)
    self.app.processEvents()
    target, none = one.focusProxy(), Qt.KeyboardModifier.NoModifier

    def press(button: Qt.MouseButton, y: float) -> None:
      """Presses a button of the mouse in the page."""
      place = QPointF(20.0, y)
      for what in (QEvent.Type.MouseButtonPress,
                   QEvent.Type.MouseButtonRelease):
        self.app.sendEvent(target, QMouseEvent(
            what, place, target.mapToGlobal(place), button, button, none))

    def choose() -> bool:
      """Presses beside the words, and has all of them chosen."""
      press(Qt.MouseButton.LeftButton, 150.0)
      one.triggerPageAction(kind.SelectAll)
      self.app.processEvents()
      return one.hasSelection()

    self.until(choose, 60.0)
    self.assertIn('stack', one.selectedText())

    def ask() -> bool:
      """Presses the right button, until the page has heard it."""
      press(Qt.MouseButton.RightButton, 20.0)
      return bool(seen)

    self.until(ask, 60.0)
    menu = one.lastContextMenuRequest()
    self.assertEqual(menu.position(), QPoint(20, 20))
    self.assertEqual(menu.linkUrl().path(), '/b')
    self.assertEqual(menu.linkText().strip(), 'stack')
    self.assertFalse(menu.isContentEditable())
    self.assertEqual(
        menu.mediaType(),
        QWebEngineContextMenuRequest.MediaType.MediaTypeNone)
    self.assertTrue(menu.mediaUrl().isEmpty())
    self.assertIn('stack', menu.selectedText())
    self.assertEqual(menu.misspelledWord(), '')
    self.assertEqual([*menu.spellCheckerSuggestions()], [])
    self.assertIsNotNone(menu.mediaFlags())
    self.assertIsNotNone(menu.editFlags())
    menu.setAccepted(True)
    self.assertTrue(menu.isAccepted())
    actions = one.createStandardContextMenu().actions()
    self.assertGreater(len(actions), 0)
    sheets = []
    one.pdfPrintingFinished.connect(
        lambda path, isDone: sheets.append(isDone))
    one.printToPdf(os.path.abspath('view.pdf'))
    self.until(lambda: sheets, 60.0)
    one.stop()
    one.reload()
    one.back()
    one.forward()
    one.hide()
    one.setPage(QWebEnginePage(self.profile, one))
    self.assertIsNot(one.page(), page)
    one.close()
