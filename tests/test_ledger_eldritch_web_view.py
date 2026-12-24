"""
TestLedgerEldritchWebView tests QQuickWebEngineView of QtWebEngineQuick, the
web view of Qt Quick, with QQuickWebEngineFrame, which it hands out, and
'QQuickWebEngineDownloadRequest.view', which hands it out: written by hand on
2026-12-16 (the ledger's P95).

Every profile of these tests is off the record: nothing is written into the
folders of the user, and no page comes from a network. No page asks for a
microphone or a camera, and none plays a sound.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import glob
import json
import os
import re
import sys
import tempfile
import time
import weakref
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

VIEWS = b'''
import QtQuick
import QtWebEngine
Window {
  width: 300; height: 200; visible: true
  WebEngineProfile { id: first; objectName: "first"; offTheRecord: true }
  WebEngineProfile { id: other; objectName: "other"; offTheRecord: true }
  WebEngineView {
    objectName: "web"; width: 150; height: 200; profile: first
  }
  WebEngineView {
    objectName: "second"; x: 150; width: 150; height: 200; profile: first
  }
}
'''
TEXT = '''<title>Hej</title><p>hej hej</p>
<iframe name="inner" srcdoc="<title>inner</title><p>i</p>"></iframe>'''


class TestLedgerEldritchWebView(BaseTest):
  """Tests of the web view of Qt Quick."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests. Chromium's sandbox and its use of
    the graphics card are turned off where nothing says otherwise: a machine
    that has neither ends the program without."""
    for partName in ('QtWebEngineQuick', 'QtWebEngineCore', 'QtQml'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    os.environ.setdefault('QT_QUICK_BACKEND', 'software')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    from cutienator import QtWebEngineQuick
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QtWebEngineQuick.initialize()
      cls.app = QGuiApplication(sys.argv[:1])
    if not isinstance(cls.app, QGuiApplication):
      raise SkipTest('the web engine needs a QGuiApplication, and another '
                     'test made a QCoreApplication')

  def setUp(self) -> None:
    """A window of QML with two views, the first showing a page."""
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    self.engine = QQmlEngine()
    component = QQmlComponent(self.engine)
    component.setData(VIEWS, QUrl())
    if 'is not installed' in component.errorString():
      raise SkipTest('the module QtWebEngine of QML is not installed here')
    self.assertFalse(component.isError(), component.errorString())
    self.window = component.create()
    self.view = self.window.findChild(QObject, 'web')
    self.second = self.window.findChild(QObject, 'second')
    self._load(self.view)

  def tearDown(self) -> None:
    """Removes the window with its views, and then the engine."""
    self.window.deleteLater()
    self._settle()
    self.window = self.view = self.second = self.engine = None
    self._settle()

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(3):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()

  @staticmethod
  def _wait(until: Callable[[], Any], seconds: float = 30.0) -> Any:
    """Lets Qt work until 'until' gives something true, or the time is
    up."""
    from cutienator.QtCore import QCoreApplication
    end = time.monotonic() + seconds
    while not until() and time.monotonic() < end:
      QCoreApplication.processEvents()
      time.sleep(0.005)
    return until()

  def _load(self, view: Any, text: str = TEXT) -> None:
    """Has a view show a page, and waits until it is there."""
    done = []  # type: List[str]

    def note(info: Any) -> None:
      """Notes how the loading stands."""
      done.append(info.status().name)

    view.loadingChanged.connect(note)
    view.loadHtml(text)
    self.assertTrue(self._wait(lambda: 'LoadSucceededStatus' in done))
    view.loadingChanged.disconnect(note)

  def _answers(self, count: int, ask: Callable) -> List[Any]:
    """Gives the first so many answers to what 'ask' asks with the function
    it is handed."""
    got = []  # type: List[Any]
    ask(got.append)
    self.assertTrue(self._wait(lambda: len(got) >= count))
    return got

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_ritual_is_used(self) -> None:
    """Each ritual file and its sigil file name the same rituals, the class
    files use each, and no header of Qt's own is read."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    used = set()
    for stem in ('view', 'frame', 'profile'):
      with open(os.path.join(here, 'QtWebEngineQuick',
                             '_q_quick_web_engine_%s.py' % stem)) as file:
        used |= {*re.findall(r"'(ritual_\w+)'", file.read().replace(
            "'\n        '", ''))}
    for stem, count in (('view', 60), ('frame', 5)):
      place = os.path.join(
          here, 'occult', 'rituals', 'QtWebEngineQuickRituals',
          'q_quick_web_engine_%s' % stem)
      with open('%s.json' % place) as file:
        sigils = {*json.load(file)['sigils']}
      with open('%s.cpp' % place) as file:
        text = file.read()
      self.assertEqual(len(sigils), count)
      self.assertEqual(sigils, {*re.findall(r'\b(ritual_\w+)\(', text)})
      self.assertEqual(
          {name for name in sigils - used
           if not name.startswith('ritual_meta_type_')}, set())
      self.assertNotIn('_p.h>', text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IT IS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_eldritch(self) -> None:
    """A program is handed a view and a frame, and makes neither."""
    from cutienator.QtQuick import QQuickItem
    from cutienator.QtWebEngineCore import QWebEngineFrame
    from cutienator.QtWebEngineQuick import QQuickWebEngineFrame
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    self.assertIsInstance(self.view, QQuickWebEngineView)
    self.assertIsInstance(self.view, QQuickItem)
    self.assertTrue(issubclass(QQuickWebEngineFrame, QWebEngineFrame))
    for cls in (QQuickWebEngineView, QQuickWebEngineFrame):
      with self.assertRaises(EldritchError):
        cls()

  def test_enumerating_classes(self) -> None:
    """Each member has the number Qt's own meta-object gives it."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    meta = self.view.metaObject()
    seen = 0
    for index in range(meta.enumeratorOffset(), meta.enumeratorCount()):
      found = meta.enumerator(index)
      cls = getattr(QQuickWebEngineView, found.enumName())
      for place in range(found.keyCount()):
        member = getattr(cls, found.key(place))
        self.assertEqual(member.value, found.value(place))
      seen += 1
    self.assertEqual(seen, 13)
    self.assertIs(QQuickWebEngineView.A4,
                  QQuickWebEngineView.PrintedPageSizeId.A4)
    self.assertFalse(hasattr(QQuickWebEngineView, 'Frozen'))

  def test_every_property_signal_and_function(self) -> None:
    """Nothing Qt's meta-object has of the class is missing: the getter or
    the setter of each property, each signal, each slot and function."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView as View
    meta = self.view.metaObject()
    while meta.className() != 'QQuickWebEngineView':
      meta = meta.superClass()
    others = dict(loading='isLoading', audioMuted='isAudioMuted')
    for index in range(meta.propertyOffset(), meta.propertyCount()):
      found = meta.property(index)
      name = found.name()
      self.assertTrue(hasattr(View, others.get(name, name)), name)
      if found.isWritable():
        self.assertTrue(
            hasattr(View, 'set%s%s' % (name[0].upper(), name[1:])), name)
    signals = 0
    for index in range(meta.methodOffset(), meta.methodCount()):
      method = meta.method(index)
      name = bytes(method.name().data()).decode()
      if name == 'lazyInitialize':
        continue
      self.assertTrue(hasattr(View, name), name)
      signals += 1 if name in View.__qt_signals__ else 0
    self.assertEqual(signals, len(View.__qt_signals__))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IT TELLS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_getters(self) -> None:
    """Each getter gives what it says it gives."""
    from cutienator.QtCore import QObject, QPointF, QSizeF, QUrl
    from cutienator.QtGui import QColor
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    from cutienator.QtWebEngineCore import QWebEngineHistory
    from cutienator.QtWebEngineQuick import QQuickWebEngineProfile
    from cutienator.QtWebEngineQuick import QQuickWebEngineScriptCollection
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    states = QQuickWebEngineView.LifecycleState
    wanted = dict(
        url=QUrl, icon=QUrl, isLoading=bool, loadProgress=int, title=str,
        canGoBack=bool, canGoForward=bool, isFullScreen=bool,
        zoomFactor=float, profile=QQuickWebEngineProfile, settings=QObject,
        history=QWebEngineHistory, webChannel=QQmlWebChannel,
        userScripts=QQuickWebEngineScriptCollection, activeFocusOnPress=bool,
        backgroundColor=QColor, contentsSize=QSizeF, scrollPosition=QPointF,
        isAudioMuted=bool, recentlyAudible=bool, webChannelWorld=int,
        inspectedView=type(None), devToolsView=type(None), devToolsId=str,
        lifecycleState=states, recommendedState=states, renderProcessPid=int,
        touchHandleDelegate=type(None))
    for name, cls in wanted.items():
      self.assertIsInstance(getattr(self.view, name)(), cls, name)
    self.assertTrue(self._wait(lambda: self.view.title() == 'Hej'))
    self.assertEqual(self.view.loadProgress(), 100)
    self.assertEqual(self.view.profile().objectName(), 'first')
    self.assertGreater(self.view.renderProcessPid(), 0)

  def test_settings_and_action(self) -> None:
    """Both come with their properties, and with classes of their own since
    2026-12-17; see 'test_ledger_eldritch_web_requests.py'."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineAction
    from cutienator.QtWebEngineQuick import QQuickWebEngineSettings
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    settings = self.view.settings()
    self.assertIsInstance(settings, QQuickWebEngineSettings)
    self.assertTrue(settings.property('javascriptEnabled').value())
    self.assertTrue(settings.setProperty('javascriptEnabled', False))
    self.assertFalse(settings.property('javascriptEnabled').value())
    back = self.view.action(QQuickWebEngineView.Back)
    self.assertIsInstance(back, QQuickWebEngineAction)
    self.assertFalse(back.property('enabled').value())
    self.assertIsNone(self.view.action(QQuickWebEngineView.NoWebAction))
    for number in (-2, 5000):
      with self.assertRaises(ValueError):
        self.view.action(QQuickWebEngineView.WebAction(number))
    with self.assertRaises(ValueError):
      self.view.action(QQuickWebEngineView.WebActionCount)

  def test_frames(self) -> None:
    """The main frame and the one in it, each a QQuickWebEngineFrame."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineFrame
    main = self.view.mainFrame()
    inner = self.view.findFrameByName('inner')
    for frame in (main, inner):
      self.assertIsInstance(frame, QQuickWebEngineFrame)
      self.assertTrue(frame.isValid())
    self.assertTrue(main.isMainFrame())
    self.assertEqual(inner.name(), 'inner')
    self.assertEqual(main.children()[0], inner)
    self.assertTrue(main.__copy__().isMainFrame())
    self.assertFalse(self.view.findFrameByName('nix').isValid())
    script = self.engine.evaluate(
        'var seen = []; (function (value) { seen.push(value); })')
    got = []  # type: List[Any]
    main.runJavaScript('document.title', got.append)
    inner.runJavaScript('document.title', 1, got.append)
    inner.runJavaScript('1', script)
    inner.runJavaScript('2', 0, script)
    self.assertTrue(self._wait(lambda: len(got) == 2))
    self.assertTrue(self._wait(
        lambda: self.engine.evaluate('seen.length').toInt() == 2))
    self.assertEqual([one.value() for one in got], ['Hej', 'inner'])
    self.assertEqual(
        self.engine.evaluate('JSON.stringify(seen)').toString(), '[1,2]')

  def test_view_of_a_download(self) -> None:
    """A download says which view it was asked for in."""
    seen = []  # type: List[Any]

    def note(request: Any) -> None:
      """Notes the view, and stops the download."""
      seen.append(request.view())
      request.cancel()

    self.view.profile().downloadRequested.connect(note)
    self._load(self.view, '<a id="a" download="x.txt" '
                          'href="data:text/plain,abc">d</a>')
    self.view.runJavaScript('document.getElementById("a").click()')
    self.assertTrue(self._wait(lambda: seen))
    self.assertIs(seen[0], self.view)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IT IS TOLD  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_setters(self) -> None:
    """Each setter sets, and its signal is sent."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGui import QColor
    view, seen = self.view, []
    for name in ('zoomFactor', 'audioMuted', 'webChannelWorld',
                 'backgroundColor', 'activeFocusOnPress'):
      getattr(view, '%sChanged' % name).connect(
          lambda *args, name=name: seen.append((name, *args)))
    view.setZoomFactor(2.0)
    view.setAudioMuted(True)
    view.setWebChannelWorld(1)
    view.setBackgroundColor(QColor('red'))
    view.setActiveFocusOnPress(False)
    self.assertEqual(
        (view.zoomFactor(), view.isAudioMuted(), view.webChannelWorld(),
         view.backgroundColor().name(), view.activeFocusOnPress()),
        (2.0, True, 1, '#ff0000', False))
    self.assertEqual(
        seen, [('zoomFactor', 2.0), ('audioMuted', True),
               ('webChannelWorld', 1), ('backgroundColor',),
               ('activeFocusOnPress', False)])
    view.setUrl(QUrl('data:text/html,<title>by url</title>'))
    self.assertTrue(self._wait(lambda: view.title() == 'by url'))

  def test_developer_tools(self) -> None:
    """One view shows the tools of the other, told from either side."""
    view, second = self.view, self.second
    view.setInspectedView(second)
    self.assertIs(view.inspectedView(), second)
    self.assertIs(second.devToolsView(), view)
    view.setInspectedView(None)
    self.assertIsNone(second.devToolsView())
    view.setDevToolsView(second)
    self.assertIs(second.inspectedView(), view)
    second.deleteLater()
    self._settle()
    self.assertIsNone(view.devToolsView())

  def test_lifecycle(self) -> None:
    """A hidden view is frozen and thrown away; a discarded page is not
    printed, which ended the program."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    view, states = self.view, QQuickWebEngineView.LifecycleState
    view.setVisible(False)
    view.setLifecycleState(states.Frozen)
    self.assertIs(view.lifecycleState(), states.Frozen)
    view.setLifecycleState(states.Discarded)
    self.assertIs(view.lifecycleState(), states.Discarded)
    for target in ('nowhere.pdf', print):
      with self.assertRaises(RuntimeError):
        view.printToPdf(target)
    with self.assertRaises(ValueError):
      view.setLifecycleState(states(7))
    view.setVisible(True)
    self.assertIs(view.lifecycleState(), states.Active)

  def test_steps(self) -> None:
    """Back and forward through the pages, and the functions that take
    nothing."""
    from cutienator.QtCore import QUrl
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    view = self.view
    for title in ('one', 'two'):
      view.setUrl(QUrl('data:text/html,<title>%s</title>' % title))
      self.assertTrue(self._wait(lambda: view.title() == title))
    view.goBack()
    self.assertTrue(self._wait(lambda: view.title() == 'one'))
    view.goForward()
    self.assertTrue(self._wait(lambda: view.title() == 'two'))
    view.goBackOrForward(-1)
    self.assertTrue(self._wait(lambda: view.title() == 'one'))
    self.assertTrue(view.canGoForward())
    for step in (view.reload, view.reloadAndBypassCache, view.stop,
                 view.fullScreenCancelled):
      self.assertIsNone(step())
    view.goBackOrForward(100)
    view.triggerWebAction(QQuickWebEngineView.SelectAll)
    view.replaceMisspelledWord('word')
    view.grantFeaturePermission(
        QUrl('http://a'), QQuickWebEngineView.Geolocation, False)

  def test_save(self) -> None:
    """The page is saved, in the format that is told."""
    from cutienator.QtWebEngineCore import QWebEngineDownloadRequest
    formats = QWebEngineDownloadRequest.SavePageFormat
    done = []  # type: List[str]
    #  Qt tells of the end only where the beginning is told to somebody.
    self.view.profile().downloadRequested.connect(lambda request: None)
    self.view.profile().downloadFinished.connect(
        lambda request: done.append(request.state().name))
    with tempfile.TemporaryDirectory() as folder:
      for number, args in enumerate(
          ((), (formats.SingleHtmlSaveFormat,))):
        path = os.path.join(folder, '%d.mht' % number)
        self.view.save(path, *args)
        self.assertTrue(self._wait(lambda: len(done) > number))
        self.assertGreater(os.path.getsize(path), 0)
      self.assertEqual(done, ['DownloadCompleted'] * 2)
      with self.assertRaises(ValueError):
        self.view.save(os.path.join(folder, 'no'), formats(99))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IT ANSWERS  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_result_of_a_script(self) -> None:
    """A function of Python is called once, with a QVariant that holds what
    the script ends with, in the world it is told."""
    from cutienator.QtCore import QVariant
    from cutienator.QtWebEngineCore import QWebEngineScript
    view, worlds = self.view, QWebEngineScript.ScriptWorldId
    for code, wanted in (
        ('1 + 1', 2), ('1.5', 1.5), ('"text"', 'text'), ('true', True),
        ('[1, "a"]', [1, 'a']), ('({a: 1, b: [2, 3]})', dict(a=1, b=[2, 3])),
        ('null', None), ('undefined', None), ('document.title', 'Hej')):
      got = self._answers(1, lambda note: view.runJavaScript(code, note))
      self.assertIsInstance(got[0], QVariant)
      self.assertEqual(got[0].value(), wanted, code)

    def ask(note: Callable) -> None:
      """Sets a name in the world of the page, and looks for it."""
      view.runJavaScript('var here = 5; here', worlds.MainWorld, note)
      view.runJavaScript('typeof here', worlds.ApplicationWorld, note)
      view.runJavaScript('typeof here', note)

    self.assertEqual([one.value() for one in self._answers(3, ask)],
                     [5, 'undefined', 'number'])
    for number, args in enumerate(((), (1,), (None,), (1, None))):
      title = 'title %d' % number
      view.runJavaScript('document.title = "%s"' % title, *args)
      self.assertTrue(self._wait(lambda: view.title() == title))

  def test_function_of_javascript(self) -> None:
    """One of JavaScript is taken as it is."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    engine, view = self.engine, self.view
    script = engine.evaluate(
        'var told = []; (function (value) { told.push('
        'value.byteLength === undefined ? value : "bytes"); })')
    count = 0
    for ask in (lambda: view.runJavaScript('7', script),
                lambda: view.runJavaScript('8', 0, script),
                lambda: view.findText(
                    'hej', QQuickWebEngineView.FindFlags(), script),
                lambda: view.printToPdf(script),
                lambda: view.printToPdf(script, QQuickWebEngineView.A5)):
      ask()
      count += 1
      self.assertTrue(self._wait(
          lambda: engine.evaluate('told.length').toInt() == count))
    self.assertEqual(engine.evaluate('JSON.stringify(told)').toString(),
                     '[7,8,2,"bytes","bytes"]')

  def test_finding(self) -> None:
    """The function is told how many places there are, the signal more."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    flags = QQuickWebEngineView.FindFlag
    told = []  # type: List[int]
    self.view.findTextFinished.connect(
        lambda result: told.append(result.numberOfMatches()))
    got = self._answers(1, lambda note: self.view.findText(
        'hej', flags.FindBackward | flags.FindCaseSensitively, note))
    self.assertEqual(got, [2])
    self.view.findText('hej')
    self.assertTrue(self._wait(lambda: len(told) >= 2))
    self.view.findText('', QQuickWebEngineView.FindFlags(), None)

  def test_document(self) -> None:
    """The function is handed the bytes of a PDF document, on any paper, and
    no file of it stays."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtWebEngineQuick import QQuickWebEngineView as View
    pattern = os.path.join(tempfile.gettempdir(), 'cutienator_*')
    before = glob.glob(pattern)
    sizes = []
    for args in ((), (View.A5,), (View.A5, View.Landscape)):
      got = self._answers(1, lambda note: self.view.printToPdf(note, *args))
      self.assertIsInstance(got[0], QByteArray)
      data = bytes(got[0].data())
      self.assertTrue(data.startswith(b'%PDF-'))
      box = data.partition(b'/MediaBox [')[2].partition(b']')[0]
      sizes.append([round(float(one)) for one in box.split()[2:]])
    self.assertEqual(sizes, [[595, 841], [419, 595], [595, 419]])
    self.assertEqual(glob.glob(pattern), before)

  def test_no_document(self) -> None:
    """Where Qt cannot print, the function is handed an empty document: Qt's
    own function ended the program. So of two at once, and of a page whose
    process is over."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView as View
    view = self.view

    def twice(note: Callable) -> None:
      """Prints two at once."""
      view.printToPdf(note)
      view.printToPdf(note)

    sizes = sorted(one.size() for one in self._answers(2, twice))
    self.assertEqual(sizes[0], 0)
    self.assertGreater(sizes[1], 0)
    got = self._answers(1, lambda note: view.printToPdf(note, View.Custom))
    self.assertEqual(got[0].size(), 0)
    got = []  # type: List[Any]
    view.printToPdf(got.append)
    os.kill(view.renderProcessPid(), 9)
    self.assertTrue(self._wait(lambda: got))
    self.assertEqual(got[0].size(), 0)
    self._load(view)
    got = self._answers(1, view.printToPdf)
    self.assertGreater(got[0].size(), 0)

  def test_file(self) -> None:
    """With the name of a file the document goes there."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView as View
    done = []  # type: List[tuple]
    self.view.pdfPrintingFinished.connect(lambda *args: done.append(args))
    with tempfile.TemporaryDirectory() as folder:
      for number, args in enumerate(
          ((), (View.A5,), (View.A5, View.Landscape))):
        path = os.path.join(folder, '%d.pdf' % number)
        self.view.printToPdf(path, *args)
        self.assertTrue(self._wait(lambda: len(done) > number))
        self.assertTrue(done[number][1])
        with open(path, 'rb') as file:
          self.assertEqual(file.read(5), b'%PDF-')

  def test_function_is_let_go(self) -> None:
    """Python holds the function until Qt has called it, and no longer; what
    it raises is raised where Python was."""
    got = []  # type: List[Any]

    def note(result: Any) -> None:
      """Notes the result."""
      got.append(result.value())

    held = weakref.ref(note)
    self.view.runJavaScript('1', note)
    del note
    gc.collect()
    self.assertIsNotNone(held())
    self.assertTrue(self._wait(lambda: got))
    self.assertTrue(self._wait(lambda: (gc.collect(), held() is None)[1], 5))

    def fail(result: Any) -> None:
      """Raises."""
      raise ValueError('from the function')

    self.view.runJavaScript('1', fail)
    with self.assertRaises(ValueError):
      self._wait(lambda: False, 20)

  def test_refused(self) -> None:
    """What Qt cannot do with is refused before C++."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    view, none = self.view, QQuickWebEngineView.FindFlags()
    for call in (lambda: view.runJavaScript('1', lambda: None),
                 lambda: view.findText('a', none, lambda: None),
                 lambda: view.printToPdf(lambda: None),
                 lambda: view.printToPdf(
                     lambda: None, QQuickWebEngineView.A5)):
      with self.assertRaises(TypeError):
        call()
    for call in (lambda: view.setProfile(None),
                 lambda: view.printToPdf(None),
                 lambda: view.setZoomFactor('much'),
                 lambda: view.acceptAsNewWindow(None)):
      with self.assertRaises(DispatchException):
        call()
    with self.assertRaises(OverflowError):
      view.runJavaScript('1', -1, print)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SIGNALS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_signals_of_a_page(self) -> None:
    """A page is loaded, or is not where the program says so."""
    from cutienator.QtCore import QUrl
    seen = []  # type: List[tuple]

    def asked(request: Any) -> None:
      """Lets every page be loaded but one."""
      seen.append(('asked', request.url().toString()[-4:]))
      if request.url().toString().endswith('stop'):
        request.reject()

    self.view.navigationRequested.connect(asked)
    self.view.loadingChanged.connect(
        lambda info: seen.append((info.status().name,)))
    for end, last in (('goes', 'LoadSucceededStatus'),
                      ('stop', 'LoadStoppedStatus')):
      del seen[:]
      self.view.setUrl(QUrl('data:text/html,%s' % end))
      self.assertTrue(self._wait(lambda: (last,) in seen))
      self.assertIn(('asked', end), seen)

  def test_new_window(self) -> None:
    """Another view shows the window a page opens, and its request is over
    after that."""
    from cutienator.QtWebEngineCore import QWebEngineNewWindowRequest
    kept = []  # type: List[Any]

    def opened(request: Any) -> None:
      """Has the second view show it."""
      self.assertIsInstance(request, QWebEngineNewWindowRequest)
      self.second.acceptAsNewWindow(request)
      kept.append(request)

    self.view.newWindowRequested.connect(opened)
    self.view.settings().setProperty('javascriptCanOpenWindows', True)
    self.view.runJavaScript('window.open("", "", "width=90,height=80")')
    self.assertTrue(self._wait(lambda: kept))
    self._settle()
    with self.assertRaises(RuntimeError):
      self.second.acceptAsNewWindow(kept[0])
    closed = []  # type: List[bool]
    self.second.windowCloseRequested.connect(lambda: closed.append(True))
    self.second.runJavaScript('window.close()')
    self.assertTrue(self._wait(lambda: closed))

  def test_console_and_printing(self) -> None:
    """What a script writes to the console, and 'window.print()' of the page
    and of a frame in it."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineFrame
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    seen = []  # type: List[Any]
    self.view.javaScriptConsoleMessage.connect(
        lambda level, message, line, source: seen.append((level, message)))
    self.view.runJavaScript('console.warn("look")')
    self.assertTrue(self._wait(lambda: seen))
    self.assertEqual(
        seen, [(QQuickWebEngineView.WarningMessageLevel, 'look')])
    self.view.printRequested.connect(lambda: seen.append('page'))
    self.view.printRequestedByFrame.connect(seen.append)
    self.view.runJavaScript('window.print()')
    self.assertTrue(self._wait(lambda: len(seen) == 2))
    self.view.findFrameByName('inner').runJavaScript('window.print()')
    self.assertTrue(self._wait(lambda: len(seen) == 3))
    self.assertEqual(seen[1], 'page')
    self.assertIsInstance(seen[2], QQuickWebEngineFrame)
    self.assertEqual(seen[2].name(), 'inner')

  def test_process_over(self) -> None:
    """The view says that the process of its page ended, and loads again."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    seen = []  # type: List[tuple]
    self.view.renderProcessTerminated.connect(
        lambda *args: seen.append(args))
    os.kill(self.view.renderProcessPid(), 9)
    self.assertTrue(self._wait(lambda: seen))
    self.assertIsInstance(
        seen[0][0], QQuickWebEngineView.RenderProcessTerminationStatus)
    self._load(self.view)
    self.assertTrue(self._wait(lambda: self.view.title() == 'Hej'))

  def test_signals_sent_by_a_program(self) -> None:
    """Every signal whose arguments a program has is sent by 'emit' too, and
    hands over what it was given."""
    from cutienator import QtWebEngineCore
    from cutienator.QtCore import QObject, QPointF, QRect, QSizeF, QUrl
    from cutienator.QtWebEngineQuick import QQuickWebEngineView as View
    plain = dict(
        linkHovered=(QUrl('a:b'),), zoomFactorChanged=(2.0,),
        activeFocusOnPressChanged=(True,), contentsSizeChanged=(
            QSizeF(1, 2),), scrollPositionChanged=(QPointF(1, 2),),
        audioMutedChanged=(True,), recentlyAudibleChanged=(True,),
        webChannelWorldChanged=(3,), pdfPrintingFinished=('a', True),
        geometryChangeRequested=(QRect(), QRect()),
        renderProcessPidChanged=(5,),
        javaScriptConsoleMessage=(View.ErrorMessageLevel, 'a', 1, 'b'),
        featurePermissionRequested=(QUrl('a:b'), View.Notifications),
        renderProcessTerminated=(View.KilledTerminationStatus, 1),
        lifecycleStateChanged=(View.LifecycleState.Frozen,),
        recommendedStateChanged=(View.LifecycleState.Discarded,),
        printRequestedByFrame=(self.view.mainFrame(),),
        findTextFinished=(QtWebEngineCore.QWebEngineFindTextResult(),),
        permissionRequested=(QtWebEngineCore.QWebEnginePermission(),))
    #  A request is of its own class since 2026-12-17: C++ would read a plain
    #  QObject as one.
    for name in ('tooltipRequested', 'colorDialogRequested'):
      with self.assertRaises(DispatchException):
        getattr(self.second, name).emit(QObject())
    for name in View.__qt_signals__:
      if name in plain:
        args = plain[name]
      elif name.endswith('Changed') and name != 'loadingChanged' or (
          name in ('printRequested', 'windowCloseRequested')):
        args = ()
      else:
        continue
      got = []  # type: List[tuple]

      def note(*handed: Any) -> None:
        """Notes what the signal hands over."""
        got.append(handed)

      signal = getattr(self.second, name)
      signal.connect(note)
      signal.emit(*args)
      signal.disconnect(note)
      self.assertEqual(len(got), 1, name)
      self.assertEqual([type(one) for one in got[0]],
                       [type(one) for one in args], name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT GOES FIRST  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_profile_stays(self) -> None:
    """A profile lasts as long as a view has it: Qt ended the program at the
    next use of a view whose profile was gone."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineProfile
    own, gone = QQuickWebEngineProfile(), []
    own.destroyed.connect(lambda *_: gone.append(True))
    self.view.setProfile(own)
    del own
    self._settle()
    self.assertEqual(gone, [])
    self.view.profile().deleteLater()
    self._settle()
    self.assertEqual(gone, [])
    self._load(self.view)
    self.assertTrue(self._wait(lambda: self.view.title() == 'Hej'))
    self.view.setProfile(self.second.profile())
    self.assertTrue(self._wait(lambda: gone, 5))
    self._load(self.view)

  def test_profile_of_qml_stays(self) -> None:
    """So does one QML made, which no view handed to Python; it goes with the
    last view that has it, and one no view has goes at once."""
    from cutienator.QtCore import QObject
    gone = []  # type: List[str]
    for name in ('first', 'other'):
      profile = self.window.findChild(QObject, name)
      profile.destroyed.connect(lambda *_, name=name: gone.append(name))
      profile.deleteLater()
    self._settle()
    self.assertEqual(gone, ['other'])
    self._load(self.view)
    self.view.deleteLater()
    self._settle()
    self.assertEqual(gone, ['other'])
    self.second.deleteLater()
    self._settle()
    self.assertTrue(self._wait(lambda: 'first' in gone, 5))

  def test_channel_and_handles_go(self) -> None:
    """The view is given none as its channel or the component of its handles
    goes: Qt went on reading both."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    view = self.view
    channel = QQmlWebChannel()
    view.setWebChannel(channel)
    self.assertIs(view.webChannel(), channel)
    handle = QQmlComponent(self.engine)
    handle.setData(b'import QtQuick\nRectangle {}', QUrl())
    view.setTouchHandleDelegate(handle)
    self.assertIs(view.touchHandleDelegate(), handle)
    channel.deleteLater()
    handle.deleteLater()
    self._settle()
    self.assertIsNot(view.webChannel(), channel)
    self.assertIsNone(view.touchHandleDelegate())
    self._load(view)
    view.setWebChannel(None)
    view.setTouchHandleDelegate(None)

  def test_view_gone(self) -> None:
    """A view that is gone calls no function and refuses every call; one may
    remove it in the function it calls."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    got = []  # type: List[Any]
    self.second.runJavaScript('1', got.append)
    self.second.printToPdf(got.append, QQuickWebEngineView.A5)
    self.second.deleteLater()
    self._settle()
    self._wait(lambda: got, 0.5)
    self.assertEqual(got, [])
    for call in (self.second.title, self.second.reload,
                 lambda: self.second.runJavaScript('1', print),
                 lambda: self.second.printToPdf(print)):
      with self.assertRaises(RuntimeError):
        call()

    def end(result: Any) -> None:
      """Removes the view."""
      self.view.deleteLater()
      got.append(result.value())

    self.view.runJavaScript('1', end)
    self.assertTrue(self._wait(lambda: got))
    self._settle()
    with self.assertRaises(RuntimeError):
      self.view.title()

  def test_world_of_scripts(self) -> None:
    """The view and its frame take a world of scripts from 0 to 255 (a
    script keeps it in 8 bits), and refuse one above with ValueError and
    one C++ cannot hold with OverflowError, before Qt is called
    (Chromium's process of the page refuses one from 2 ** 29 up); written
    2026-12-20."""
    from cutienator.QtQml import QJSValue
    frame = self.view.mainFrame()
    calls = (
        lambda world: self.view.runJavaScript('1', world),
        lambda world: self.view.runJavaScript('1', world, print),
        lambda world: self.view.setWebChannelWorld(world),
        lambda world: frame.runJavaScript('1', world, QJSValue()),
    )
    for call in calls:
      with self.assertRaises(ValueError):
        call(256)
      with self.assertRaises(ValueError):
        call(2 ** 29)
      with self.assertRaises(OverflowError):
        call(-1)
    self.view.setWebChannelWorld(255)
    self.assertEqual(self.view.webChannelWorld(), 255)
