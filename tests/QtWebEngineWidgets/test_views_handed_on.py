"""
TestViewsHandedOn has a class of a program take what Qt calls of a web view
and of its page, and hand it on; and it calls the same on the page Qt made.
By hand: Charon opens no page. No page comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication, QEvent
from cutienator.QtCore import QMimeData, QPoint, QPointF, QString, QTimer
from cutienator.QtCore import QUrl, Qt, QtMsgType, qInstallMessageHandler
from cutienator.QtGui import QCloseEvent, QContextMenuEvent, QDragEnterEvent
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QHideEvent, QIcon, QMouseEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QInputDialog, QMenu
from cutienator.QtWidgets import QMessageBox, QWidget

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HOME = QUrl('https://charon.test/a')
DOT = (
    'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAA'
    'DElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC')
PAGE = """<!doctype html><title>hay</title><link rel="icon" href="%s">
<body style="margin:0"><p style="height:60px">stack</p></body>""" % DOT
#  The same page, which takes what is dragged over it.
TAKES = PAGE + """<script>
for (const name of ["dragenter", "dragover", "drop"])
  document.addEventListener(name, event => { event.preventDefault();
    document.title = name + event.dataTransfer.types.length; });
</script>"""
FORM = b"""<ui version="4.0"><class>Form</class>
<widget class="QWidget" name="Form"><property name="geometry"><rect>
<x>0</x><y>0</y><width>200</width><height>100</height></rect></property>
<widget class="QWebEngineView" name="web"/></widget></ui>"""
LEFT, FREE = Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier
COPY = Qt.DropAction.CopyAction


class TestViewsHandedOn(KeptTest, InFolder):
  """QWebEngineView and QWebEnginePage."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a profile that writes nothing down; see
    'QtWebEngineCore/test_pages.py'."""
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

  def loaded(self, one: Any, name: str = 'setHtml', *args: Any) -> bool:
    """Has something loaded, and waits until it is there."""
    done = []  # type: List[bool]
    one.loadFinished.connect(done.append)
    getattr(one, name)(*(args or (PAGE, HOME)))
    self.until(lambda: done, 60.0)
    one.loadFinished.disconnect(done.append)
    return done[0]

  def own(self) -> Any:
    """Gives a class that takes all Qt calls of a view, and hands it on."""
    from cutienator.QtWebEngineWidgets import QWebEngineView

    class Own(QWebEngineView):
      """Notes each call with what was answered."""

      def __init__(self, profile: Any) -> None:
        """Nothing was called yet."""
        self.seen = []  # type: List[Any]
        super().__init__(profile)

      def createWindow(self, kind: Any) -> Any:
        """Hands it on, and gives one of its own."""
        self.seen.append(('createWindow', kind, super().createWindow(kind)))
        self.other = Own(self.page().profile())
        return self.other

      def contextMenuEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('contextMenuEvent', event.pos()))
        super().contextMenuEvent(event)

      def event(self, event: Any) -> bool:
        """Hands it on."""
        said = super().event(event)
        self.seen.append(('event', event.type(), said))
        return said

      def showEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('showEvent',))
        super().showEvent(event)

      def hideEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('hideEvent',))
        super().hideEvent(event)

      def closeEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('closeEvent',))
        super().closeEvent(event)

      def dragEnterEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('dragEnterEvent',))
        super().dragEnterEvent(event)

      def dragMoveEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('dragMoveEvent',))
        super().dragMoveEvent(event)

      def dragLeaveEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('dragLeaveEvent',))
        super().dragLeaveEvent(event)

      def dropEvent(self, event: Any) -> None:
        """Hands it on."""
        self.seen.append(('dropEvent',))
        super().dropEvent(event)

    return Own

  def names(self, one: Any) -> List[str]:
    """Gives the names of what was called, but for the plain events."""
    return [each[0] for each in one.seen if each[0] != 'event']

  def test_shown_and_closed(self) -> None:
    """The page follows the view, and sleeps when that is closed."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one = self.own()(self.profile)
    self.assertTrue(self.loaded(one))
    self.assertFalse(one.page().isVisible())
    one.show()
    self.assertTrue(one.page().isVisible())
    one.hide()
    self.assertFalse(one.page().isVisible())
    one.show()
    del one.seen[:]
    one.close()
    self.assertEqual(self.names(one), ['closeEvent', 'hideEvent'])
    states = QWebEnginePage.LifecycleState
    self.assertEqual(one.page().lifecycleState(), states.Discarded)
    kinds = [each[1] for each in one.seen if each[0] == 'event']
    self.assertIn(QEvent.Type.Close, kinds)

  def test_menu(self) -> None:
    """The menu of a view comes up where it was asked for."""
    one = self.own()(self.profile)
    self.loaded(one)
    place = QPoint(10, 20)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Mouse, place, one.mapToGlobal(place), FREE)
    event.ignore()
    #  Qt takes it, and asks again when the page has said what lies there.
    self.assertTrue(self.app.sendEvent(one, event))
    self.assertTrue(event.isAccepted())
    self.assertNotIn('contextMenuEvent', self.names(one))
    one.resize(200, 100)
    one.show()
    self.until(lambda: one.focusProxy() is not None, 60.0)
    kinds, right = QEvent.Type, Qt.MouseButton.RightButton

    def press() -> bool:
      """Presses the right button, until the page has said it."""
      target, spot = one.focusProxy(), QPointF(place)
      if 'contextMenuEvent' not in self.names(one):
        for kind in (kinds.MouseButtonPress, kinds.MouseButtonRelease):
          self.app.sendEvent(target, QMouseEvent(
              kind, spot, target.mapToGlobal(spot), right, right, FREE))
        self.app.processEvents()
      return isinstance(self.app.activePopupWidget(), QMenu)

    self.until(press, 60.0)
    self.assertIn(('contextMenuEvent', place), one.seen)
    menu = self.app.activePopupWidget()
    self.assertGreater(len(menu.actions()), 0)
    self.assertEqual(menu.pos(), one.mapToGlobal(place))
    menu.close()
    one.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
    self.assertFalse(one.event(event))

  def test_dragged(self) -> None:
    """What is dragged over a view goes through it into the page."""
    one, data = self.own()(self.profile), QMimeData()
    data.setText('needle')
    one.resize(200, 100)
    self.loaded(one)
    self.loaded(one, 'setHtml', TAKES, HOME)
    one.show()
    place = QPoint(20, 30)
    #  One that never came in does not go out.
    gone = QDragLeaveEvent()
    gone.ignore()
    self.app.sendEvent(one, gone)
    self.assertFalse(gone.isAccepted())
    enter = QDragEnterEvent(place, COPY, data, LEFT, FREE)
    enter.ignore()
    self.app.sendEvent(one, enter)
    self.assertTrue(enter.isAccepted())
    self.until(lambda: one.title() == 'dragenter1', 60.0)

    def over() -> bool:
      """Moves it, until the page takes it."""
      move = QDragMoveEvent(place, COPY, data, LEFT, FREE)
      self.app.sendEvent(one, move)
      return one.title() == 'dragover1' and move.isAccepted()

    self.until(over, 60.0)
    drop = QDropEvent(QPointF(place), COPY, data, LEFT, FREE)
    drop.ignore()
    self.app.sendEvent(one, drop)
    self.assertTrue(drop.isAccepted())
    self.until(lambda: one.title() == 'drop1', 60.0)
    enter = QDragEnterEvent(place, COPY, data, LEFT, FREE)
    self.app.sendEvent(one, enter)
    gone = QDragLeaveEvent()
    gone.ignore()
    self.app.sendEvent(one, gone)
    self.assertTrue(gone.isAccepted())
    self.assertEqual({*self.names(one)} - {'showEvent'}, {
        'dragEnterEvent', 'dragMoveEvent', 'dragLeaveEvent', 'dropEvent'})

  def formed(self) -> Any:
    """Gives a view Qt made out of a form, which is kept in the test."""
    if 'QtUiTools' not in Rituals.getInstalledParts():
      self.skipTest('QtUiTools is not installed here')
    from cutienator.QtUiTools import QUiLoader
    from cutienator.QtWebEngineWidgets import QWebEngineView
    loader, paper = QUiLoader(), QBuffer()
    if 'QWebEngineView' not in [*loader.availableWidgets()]:
      self.skipTest('this Qt has no web view for forms')
    paper.setData(FORM)
    self.form = loader.load(paper)
    one = self.form.findChild(QWidget, 'web')
    self.assertIsInstance(one, QWebEngineView)
    return one

  def test_view_of_a_form_dragged(self) -> None:
    """What is dragged over it is handed on, and the page takes it."""
    one, data = self.formed(), QMimeData()
    data.setText('needle')
    one.resize(200, 100)
    self.assertTrue(self.loaded(one, 'setHtml', TAKES, HOME))
    self.form.show()
    place = QPoint(20, 30)
    one.dragEnterEvent(QDragEnterEvent(place, COPY, data, LEFT, FREE))
    self.until(lambda: one.title() == 'dragenter1', 60.0)

    def over() -> bool:
      """Moves it, until the page takes it."""
      move = QDragMoveEvent(place, COPY, data, LEFT, FREE)
      move.ignore()
      one.dragMoveEvent(move)
      return one.title() == 'dragover1' and move.isAccepted()

    self.until(over, 60.0)
    one.dropEvent(QDropEvent(QPointF(place), COPY, data, LEFT, FREE))
    self.until(lambda: one.title() == 'drop1', 60.0)
    self.form.close()

  def test_view_of_a_form(self) -> None:
    """A view that Qt made, out of a form, does as one of the program."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    one = self.formed()
    self.assertTrue(self.loaded(one))
    self.assertFalse(one.page().isVisible())
    one.showEvent(QShowEvent())
    self.assertTrue(one.page().isVisible())
    one.hideEvent(QHideEvent())
    self.assertFalse(one.page().isVisible())
    self.assertEqual(one.sizeHint(), QWidget.sizeHint(one))
    self.assertIsNone(
        one.createWindow(QWebEnginePage.WebWindowType.WebBrowserTab))
    place, data = QPoint(10, 20), QMimeData()
    data.setText('needle')
    menu = QContextMenuEvent(
        QContextMenuEvent.Reason.Mouse, place, one.mapToGlobal(place), FREE)
    menu.ignore()
    self.assertTrue(one.event(menu))
    self.assertTrue(menu.isAccepted())

    def came(event: Any, name: str) -> bool:
      """Hands an event to its function, and says whether it was taken."""
      event.ignore()
      getattr(one, name)(event)
      return event.isAccepted()

    enter = QDragEnterEvent(place, COPY, data, LEFT, FREE)
    drop = QDropEvent(QPointF(place), COPY, data, LEFT, FREE)
    #  What never came in neither goes nor falls.
    self.assertFalse(came(QDragLeaveEvent(), 'dragLeaveEvent'))
    self.assertFalse(came(drop, 'dropEvent'))
    self.assertTrue(came(enter, 'dragEnterEvent'))
    self.assertTrue(came(QDragLeaveEvent(), 'dragLeaveEvent'))
    self.assertTrue(came(enter, 'dragEnterEvent'))
    #  The page takes nothing here.
    self.assertFalse(came(
        QDragMoveEvent(place, COPY, data, LEFT, FREE), 'dragMoveEvent'))
    self.assertTrue(came(drop, 'dropEvent'))
    self.assertFalse(came(drop, 'dropEvent'))
    one.closeEvent(QCloseEvent())
    self.assertEqual(one.page().lifecycleState(),
                     QWebEnginePage.LifecycleState.Discarded)

  def test_another_window(self) -> None:
    """A page that opens a window gets the view the program gives."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineSettings
    one = self.own()(self.profile)
    self.loaded(one)
    one.settings().setAttribute(
        QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, True)
    one.page().runJavaScript('window.open("about:blank"); 1')
    self.until(lambda: 'createWindow' in self.names(one), 60.0)
    made = next(each for each in one.seen if each[0] == 'createWindow')
    kinds = QWebEnginePage.WebWindowType
    self.assertEqual(made[1:], (kinds.WebBrowserTab, None))
    self.until(
        lambda: one.other.url().toString() == 'about:blank', 60.0)

  def test_loaded_in_every_way(self) -> None:
    """An address, a request, bytes, and what comes with the page."""
    from cutienator.QtWebEngineCore import QWebEngineHttpRequest
    from cutienator.QtWebEngineWidgets import QWebEngineView
    one, icons = QWebEngineView(self.profile), []
    one.iconChanged.connect(icons.append)
    self.write('a.html', b'<title>a</title>')
    self.write('b.html', b'<title>b</title>')
    self.write('c.html', b'<title>c</title>')
    places = [QUrl.fromLocalFile('%s/%s.html' % (self.folder, name))
              for name in 'abc']
    for name, value, title in (
        ('load', places[0], 'a'), ('setUrl', places[1], 'b'),
        ('load', QWebEngineHttpRequest(places[2]), 'c')):
      self.assertTrue(self.loaded(one, name, value))
      self.until(lambda: one.title() == title, 60.0)
      self.assertEqual(one.url(), places['abc'.index(title)])
    self.assertTrue(self.loaded(
        one, 'setContent', QByteArray(b'<title>d</title>'), 'text/html',
        HOME))
    self.assertEqual(one.url(), HOME)
    self.until(lambda: one.title() == 'd', 60.0)
    self.assertTrue(one.icon().isNull())
    self.assertTrue(one.iconUrl().isEmpty())
    self.assertTrue(self.loaded(one))
    self.until(lambda: icons and not icons[-1].isNull(), 60.0)
    self.assertIsInstance(icons[-1], QIcon)
    self.assertFalse(one.icon().isNull())
    self.assertEqual(one.iconUrl(), QUrl(DOT))
    del icons[:]
    one.iconChanged.emit(QIcon())
    self.assertEqual([icon.isNull() for icon in icons], [True])
    self.assertEqual(one.sizeHint(), QWidget.sizeHint(one))

  def test_printed(self) -> None:
    """A view is printed, here into a file."""
    if 'QtPrintSupport' not in Rituals.getInstalledParts():
      self.skipTest('QtPrintSupport is not installed here')
    from cutienator.QtPrintSupport import QPrinter
    from cutienator.QtWebEngineWidgets import QWebEngineView
    one, done = QWebEngineView(self.profile), []
    self.loaded(one)
    printer = QPrinter()
    printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
    printer.setOutputFileName('%s/view.pdf' % self.folder)
    one.printFinished.connect(done.append)
    one.print(printer)
    self.until(lambda: done, 60.0)
    self.assertEqual(done, [True])
    self.assertEqual(self.read('view.pdf')[:5], b'%PDF-')
    frames = []  # type: List[Any]
    one.printRequestedByFrame.connect(frames.append)
    one.page().runJavaScript(
        'var part = document.createElement("iframe"); part.name = "part"; '
        'part.srcdoc = "<p>needle</p>"; part.onload = () => '
        'part.contentWindow.print(); document.body.append(part); 1')
    self.until(lambda: frames, 60.0)
    self.assertEqual(frames[0].name(), 'part')
    one.printRequestedByFrame.emit(frames[0])
    self.assertEqual([frame.name() for frame in frames], ['part'] * 2)

  def answering(self, answer: Any) -> List[Any]:
    """Has the next window that waits for an answer get it."""
    seen, clock = [], QTimer()  # type: Any

    def look() -> None:
      """Answers the window, if it is there."""
      window = self.app.activeModalWidget()
      if window is not None:
        clock.stop()
        seen.append(window)
        answer(window)

    clock.timeout.connect(look)
    clock.start(20)
    seen.append(clock)
    return seen

  def test_page_of_qt(self) -> None:
    """The page Qt made for a view asks the user, in a window."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineWidgets import QWebEngineView
    one, texts = QWebEngineView(self.profile), []
    self.loaded(one)
    page = one.page()

    def note(window: Any) -> None:
      """Notes the words in the window, and says yes."""
      self.assertIsInstance(window, QMessageBox)
      texts.append(window.text())
      window.accept()

    seen = self.answering(note)
    page.javaScriptAlert(HOME, 'first')
    self.assertEqual(len(seen), 2)
    self.assertEqual(texts, ['first'])

    def choose(button: Any) -> Any:
      """Gives what presses a button."""
      return lambda window: window.button(button).click()

    kinds = QMessageBox.StandardButton
    for button, wanted in ((kinds.Ok, True), (kinds.Cancel, False)):
      seen = self.answering(choose(button))
      self.assertIs(page.javaScriptConfirm(HOME, 'second'), wanted)
      self.assertEqual(len(seen), 2)

    def write(window: Any) -> None:
      """Writes an answer over the one that is there."""
      self.assertIsInstance(window, QInputDialog)
      texts.append((window.labelText(), window.textValue()))
      window.setTextValue('needle')
      window.accept()

    seen, result = self.answering(write), QString('')
    self.assertIs(
        page.javaScriptPrompt(HOME, 'third', 'hay', result), True)
    self.assertEqual(texts[1:], [('third', 'hay')])
    self.assertEqual(str(result), 'needle')
    seen = self.answering(lambda window: window.reject())
    self.assertIs(
        page.javaScriptPrompt(HOME, 'third', 'hay', result), False)
    self.assertEqual(len(seen), 2)
    way = QWebEnginePage.NavigationType.NavigationTypeTyped
    self.assertIs(page.acceptNavigationRequest(HOME, way, True), True)
    self.assertIsNone(
        page.createWindow(QWebEnginePage.WebWindowType.WebBrowserTab))
    heard = []  # type: List[Any]
    self.addCleanup(qInstallMessageHandler, qInstallMessageHandler(
        lambda kind, where, text: heard.append(
            (where.category, kind, where.file, where.line, text))))
    level = QWebEnginePage.JavaScriptConsoleMessageLevel
    page.javaScriptConsoleMessage(
        level.ErrorMessageLevel, 'needle', 7, 'hay.js')
    self.assertIn(
        ('js', QtMsgType.QtCriticalMsg, 'hay.js', 7, 'needle'), heard)

  def test_actions(self) -> None:
    """A page does what is asked by the name of it."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineWidgets import QWebEngineView
    names, asked = QWebEnginePage.WebAction, []

    class Own(QWebEnginePage):
      """One that notes what is asked, and hands it on."""

      def triggerAction(self, name: Any, isOn: bool = False) -> None:
        """Hands it on."""
        asked.append((name, isOn))
        super().triggerAction(name, isOn)

      def event(self, event: Any) -> bool:
        """Hands it on."""
        said = super().event(event)
        if event.type() == QEvent.Type.User:
          asked.append(said)
        return said

    views = [QWebEngineView(self.profile), QWebEngineView(self.profile)]
    views[1].setPage(Own(self.profile, views[1]))
    for view in views:
      self.loaded(view)
      view.resize(200, 150)
      view.show()
      page = view.page()
      self.until(lambda: view.focusProxy() is not None, 60.0)

      def choose() -> bool:
        """Presses in the page, and has all chosen, until it has heard."""
        target, place = view.focusProxy(), QPointF(50.0, 90.0)
        for kind in (QEvent.Type.MouseButtonPress,
                     QEvent.Type.MouseButtonRelease):
          self.app.sendEvent(target, QMouseEvent(
              kind, place, target.mapToGlobal(place), LEFT, LEFT, FREE))
        page.triggerAction(names.SelectAll)
        self.app.processEvents()
        return page.hasSelection()

      self.until(choose, 60.0)
      self.assertIn('stack', page.selectedText())
      page.triggerAction(names.Unselect)
      self.until(lambda: not page.hasSelection(), 60.0)
      page.triggerAction(names.ToggleBold, True)
      self.assertFalse(page.event(QEvent(QEvent.Type.EnterWhatsThisMode)))
      self.assertTrue(page.event(QEvent(QEvent.Type.User)))
      view.close()
    self.assertEqual(asked[0], (names.SelectAll, False))
    self.assertEqual(asked[-3:], [
        (names.Unselect, False), (names.ToggleBold, True), True])

  def test_page_of_a_program(self) -> None:
    """A page with no view has nobody to ask, and says no."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    asked = []  # type: List[Any]

    class Own(QWebEnginePage):
      """Hands all on, and notes what Qt says."""

      def createWindow(self, kind: Any) -> Any:
        """Hands it on."""
        asked.append(('window', super().createWindow(kind)))
        return None

      def javaScriptAlert(self, place: QUrl, words: str) -> None:
        """Hands it on."""
        asked.append(('alert', super().javaScriptAlert(place, words)))

      def javaScriptConfirm(self, place: QUrl, words: str) -> bool:
        """Hands it on, and says otherwise."""
        said = super().javaScriptConfirm(place, words)
        asked.append(('confirm', said))
        return not said

      def javaScriptPrompt(self, place: QUrl, words: str, before: str,
                           result: Any) -> bool:
        """Hands it on, and answers itself."""
        asked.append(('prompt', super().javaScriptPrompt(
            place, words, before, result)))
        result.append('needle')
        return True

      def javaScriptConsoleMessage(self, level: Any, words: str, line: int,
                                   source: str) -> None:
        """Hands it on."""
        super().javaScriptConsoleMessage(level, words, line, source)
        asked.append(('console', level, words, line))

      def acceptNavigationRequest(self, place: QUrl, way: Any,
                                  isMain: bool) -> bool:
        """Hands it on."""
        said = super().acceptNavigationRequest(place, way, isMain)
        asked.append(('go', said, isMain))
        return said

    one, said = Own(self.profile), []
    self.assertTrue(self.loaded(one))
    self.assertIn(('go', True, True), asked)
    del asked[:]
    heard = []  # type: List[Any]
    self.addCleanup(qInstallMessageHandler, qInstallMessageHandler(
        lambda kind, where, text: heard.append(
            (where.category, kind, where.line, text))))
    one.runJavaScript(
        'alert("a"); console.warn("b"); [confirm("c"), prompt("d", "e")]'
        '.join()', said.append)
    self.until(lambda: said, 60.0)
    self.assertEqual(said[0].value(), 'true,needle')
    levels = QWebEnginePage.JavaScriptConsoleMessageLevel
    self.until(lambda: len(asked) == 4, 60.0)
    self.assertEqual(sorted(asked, key=str), sorted([
        ('alert', None), ('confirm', False), ('prompt', False),
        ('console', levels.WarningMessageLevel, 'b', 1)], key=str))
    #  Qt's own says it to who looks for a fault.
    self.assertIn(('js', QtMsgType.QtWarningMsg, 1, 'b'), heard)
    kinds = QWebEnginePage.WebWindowType
    self.assertIsNone(one.createWindow(kinds.WebBrowserTab))
    self.assertEqual(asked[-1], ('window', None))
