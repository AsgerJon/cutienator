"""
TestLedgerP134WebAnswers tests that a web page hands what it answers to a
function of Python (the ledger's P134): 'runJavaScript' and 'printToPdf' of
QWebEnginePage and QWebEngineFrame, and 'printToPdf' of QWebEngineView, with
a callback, and 'printToPdf' with the name of a file alone. Written by hand
on 2026-12-16.

The profile of these tests is off the record: nothing is written into the
folders of the user, and no page comes from a network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import tempfile
import time
import weakref
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtCore import QVariant

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

TEXT = '''<title>Hej</title><p>hej</p>
<iframe name="inner" srcdoc="<title>inner</title><p>inner</p>"></iframe>'''


class TestLedgerP134WebAnswers(BaseTest):
  """Tests of the functions a web page answers by."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application and the one profile of the tests. Chromium's
    sandbox and its use of the graphics card are turned off where nothing
    says otherwise: a machine that has neither ends the program without."""
    for partName in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    from cutienator.QtCore import QCoreApplication, Qt
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      shared = Qt.ApplicationAttribute.AA_ShareOpenGLContexts
      QCoreApplication.setAttribute(shared)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web view needs a QApplication, and another test '
                     'made another application')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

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

  @staticmethod
  def _kept() -> int:
    """Gives how many functions of Python Qt holds."""
    from cutienator.QtWebEngineCore import _q_web_engine_profile
    state = vars(_q_web_engine_profile).get('__kept_for_qt__', None)
    return 0 if state is None else len(state[0])

  def _load(self, page: Any) -> Any:
    """Has a page show the text of these tests, and gives the page."""
    done = []  # type: List[bool]
    page.loadFinished.connect(done.append)
    page.setHtml(TEXT)
    self.assertTrue(self._wait(lambda: done))
    page.loadFinished.disconnect(done.append)
    return page

  def _page(self) -> Any:
    """Gives a new page that shows the text of these tests."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    return self._load(QWebEnginePage(self.profile))

  def _answers(self, count: int, ask: Callable) -> List[Any]:
    """Gives the first so many answers to what 'ask' asks with the function
    it is handed."""
    got = []  # type: List[Any]
    ask(got.append)
    self.assertTrue(self._wait(lambda: len(got) >= count))
    return got

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A SCRIPT # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_result_of_a_script(self) -> None:
    """The function is called once, with a QVariant that holds what the
    script ends with."""
    page = self._page()
    for code, wanted in (
        ('1 + 1', 2), ('1.5', 1.5), ('"text"', 'text'), ('true', True),
        ('[1, "a"]', [1, 'a']), ('({a: 1, b: [2, 3]})', dict(a=1, b=[2, 3])),
        ('null', None), ('undefined', None), ('document.title', 'Hej')):
      got = self._answers(1, lambda note: page.runJavaScript(code, note))
      self.assertEqual(len(got), 1, code)
      self.assertIsInstance(got[0], QVariant)
      self.assertEqual(got[0].value(), wanted, code)
    self.assertEqual(self._kept(), 0)

  def test_worlds_of_scripts(self) -> None:
    """A script runs in the world it is told, by its number or by the member
    of Qt's enumerating class."""
    from cutienator.QtWebEngineCore import QWebEngineScript
    worlds = QWebEngineScript.ScriptWorldId
    page = self._page()

    def ask(note: Callable) -> None:
      """Sets a name in the world of the page, and looks for it."""
      page.runJavaScript('var here = 5; here', worlds.MainWorld, note)
      page.runJavaScript('typeof here', worlds.ApplicationWorld, note)
      page.runJavaScript('typeof here', 1, note)
      page.runJavaScript('typeof here', 0, note)
      page.runJavaScript('typeof here', note)

    self.assertEqual(
        [one.value() for one in self._answers(5, ask)],
        [5, 'undefined', 'undefined', 'number', 'number'])

  def test_no_function(self) -> None:
    """None for the function runs the script, as without it; so do the forms
    that were there before."""
    from cutienator.QtWebEngineCore import QWebEngineScript
    page = self._page()
    world = QWebEngineScript.ScriptWorldId.ApplicationWorld
    for number, args in enumerate(((None,), (1, None), (), (1,), (world,))):
      title = 'title %d' % number
      page.runJavaScript('document.title = "%s"' % title, *args)
      self.assertTrue(self._wait(lambda: page.title() == title), args)
    self.assertEqual(self._kept(), 0)

  def test_function_is_let_go(self) -> None:
    """Python holds the function until Qt has called it, and no longer."""
    page = self._page()
    got = []  # type: List[Any]

    def note(result: Any) -> None:
      """Notes the result."""
      got.append(result)

    held = weakref.ref(note)
    page.runJavaScript('1', note)
    del note
    gc.collect()
    self.assertIsNotNone(held())
    self.assertTrue(self._wait(lambda: got))
    self.assertTrue(self._wait(lambda: (gc.collect(), held() is None)[1], 5))

  def test_what_can_be_called(self) -> None:
    """A slot, a method and the 'emit' of a signal are taken as a function
    is."""
    from cutienator.QtCore import QObject
    from cutienator.cute import Signal, Slot
    got = []  # type: List[Any]

    class Taker(QObject):
      """Takes an answer in three ways."""

      answered = Signal(QVariant)

      @Slot(QVariant)
      def take(self, value: QVariant) -> None:
        """Takes it as a slot."""
        got.append(('slot', value.value()))

      def note(self, value: Any) -> None:
        """Takes it as a method."""
        got.append(('method', value.value()))

    taker = Taker()
    taker.answered.connect(lambda value: got.append(('sig', value.value())))
    page = self._page()
    page.runJavaScript('1', taker.take)
    page.runJavaScript('2', taker.note)
    page.runJavaScript('3', taker.answered.emit)
    self.assertTrue(self._wait(lambda: len(got) == 3))
    self.assertEqual(got, [('slot', 1), ('method', 2), ('sig', 3)])

  def test_asked_again_in_the_answer(self) -> None:
    """The function may run the next script."""
    page = self._page()
    got = []  # type: List[int]

    def note(result: Any) -> None:
      """Asks again, twenty times."""
      got.append(result.value())
      if len(got) < 20:
        page.runJavaScript('%d' % len(got), note)

    page.runJavaScript('0', note)
    self.assertTrue(self._wait(lambda: len(got) == 20))
    self.assertEqual(got, [*range(20)])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A DOCUMENT # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_document_of_a_page(self) -> None:
    """The function is handed the bytes of a PDF document, on the paper Qt
    takes where none is said, or on the one it is told."""
    from cutienator.QtCore import QByteArray, QMarginsF
    from cutienator.QtGui import QPageLayout, QPageRanges, QPageSize
    page = self._page()
    small = QPageLayout(
        QPageSize(QPageSize.PageSizeId.A5), QPageLayout.Orientation.Portrait,
        QMarginsF())
    heights = []
    for args in ((), (small,), (small, QPageRanges())):
      got = self._answers(1, lambda note: page.printToPdf(note, *args))
      self.assertIsInstance(got[0], QByteArray)
      data = bytes(got[0].data())
      self.assertTrue(data.startswith(b'%PDF-'))
      box = data.partition(b'/MediaBox [')[2].partition(b']')[0]
      heights.append(round(float(box.split()[3])))
    self.assertEqual(heights, [841, 595, 595])
    self.assertEqual(self._kept(), 0)

  def test_no_document(self) -> None:
    """Qt hands over nothing where it cannot print."""
    from cutienator.QtGui import QPageLayout
    page = self._page()
    got = self._answers(
        1, lambda note: page.printToPdf(note, QPageLayout()))
    self.assertEqual(got[0].size(), 0)

  def test_file_alone(self) -> None:
    """'printToPdf("page.pdf")' writes the file, on the paper Qt takes where
    none is said."""
    from cutienator.QtWebEngineWidgets import QWebEngineView
    view = QWebEngineView(self.profile)
    self._load(view.page())
    with tempfile.TemporaryDirectory() as folder:
      for number, one in enumerate((self._page(), view)):
        path = os.path.join(folder, '%d.pdf' % number)
        done = []  # type: List[tuple]
        one.pdfPrintingFinished.connect(lambda *args: done.append(args))
        one.printToPdf(path)
        self.assertTrue(self._wait(lambda: done))
        self.assertTrue(done[0][1])
        with open(path, 'rb') as file:
          self.assertTrue(file.read(5) == b'%PDF-')

  def test_document_of_a_view(self) -> None:
    """The web view of widgets prints its page the same way."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QPageLayout, QPageRanges
    from cutienator.QtWebEngineWidgets import QWebEngineView
    view = QWebEngineView(self.profile)
    self._load(view.page())
    got = self._answers(1, view.printToPdf)
    self.assertIsInstance(got[0], QByteArray)
    self.assertTrue(bytes(got[0].data()).startswith(b'%PDF-'))
    got = self._answers(1, lambda note: view.printToPdf(
        note, QPageLayout(), QPageRanges()))
    self.assertEqual(got[0].size(), 0)
    with self.assertRaises(DispatchException):
      view.printToPdf(None)
    with self.assertRaises(TypeError):
      view.printToPdf(lambda: None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A FRAME  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_frame(self) -> None:
    """A frame of a page answers for itself."""
    page = self._page()
    main = page.mainFrame()
    inner = main.children()[0]

    def ask(note: Callable) -> None:
      """Asks each frame for its title, in both forms."""
      main.runJavaScript('document.title', note)
      inner.runJavaScript('document.title', note)
      inner.runJavaScript('1 + 2', 1, note)
      inner.runJavaScript('1', None)
      inner.runJavaScript('1', 1, None)

    self.assertEqual([one.value() for one in self._answers(3, ask)],
                     ['Hej', 'inner', 3])
    got = self._answers(1, main.printToPdf)
    self.assertTrue(bytes(got[0].data()).startswith(b'%PDF-'))
    self.assertEqual(self._kept(), 0)

  def test_frame_the_page_no_longer_has(self) -> None:
    """It runs nothing and has no document, and says so to the function."""
    page = self._page()
    inner = page.mainFrame().children()[0]
    self._answers(1, lambda note: page.runJavaScript(
        'document.querySelector("iframe").remove()', note))
    self.assertTrue(self._wait(lambda: not inner.isValid()))
    got = self._answers(1, lambda note: inner.runJavaScript('1', note))
    self.assertFalse(got[0].isValid())
    got = self._answers(1, inner.printToPdf)
    self.assertEqual(got[0].size(), 0)
    self.assertEqual(self._kept(), 0)

  def test_frame_with_no_page(self) -> None:
    """Its function is not held for good: Qt would never let go of it."""
    from cutienator.QtWebEngineCore import QWebEngineFrame
    got = []  # type: List[Any]
    QWebEngineFrame().runJavaScript('1', got.append)
    self.assertEqual(got, [])
    QWebEngineFrame().printToPdf(got.append)
    self.assertEqual([one.size() for one in got], [0])
    with self.assertRaises(TypeError):
      QWebEngineFrame().printToPdf(lambda: None)
    self.assertEqual(self._kept(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT GOES WRONG  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_refused(self) -> None:
    """What Qt could not call, and a world C++ has no number for, is refused
    before C++, and nothing is held."""
    page = self._page()
    for one in (page, page.mainFrame()):
      for args, error in (
          (('1', lambda: None), TypeError),
          (('1', 0, lambda first, second: None), TypeError),
          (('1', -1, print), OverflowError),
          (('1', 2 ** 32, print), OverflowError),
          ((None, print), DispatchException)):
        with self.assertRaises(error):
          one.runJavaScript(*args)
      for wrong, error in (
          (None, DispatchException), (lambda: None, TypeError)):
        with self.assertRaises(error):
          one.printToPdf(wrong)
    with self.assertRaises(DispatchException):
      page.runJavaScript('1', 'text')
    self.assertEqual(self._kept(), 0)

  def test_function_that_raises(self) -> None:
    """What the function raises is raised where Python was, and the page
    goes on."""
    page = self._page()

    def fail(result: Any) -> None:
      """Raises."""
      raise ValueError('from the function')

    for ask in (lambda: page.runJavaScript('1', fail),
                lambda: page.printToPdf(fail)):
      ask()
      with self.assertRaises(ValueError):
        self._wait(lambda: False, 20)
    got = self._answers(1, lambda note: page.runJavaScript('1', note))
    self.assertEqual(got[0].value(), 1)

  def test_page_gone_first(self) -> None:
    """A page that goes before it has answered calls the function of a script
    with nothing in the QVariant, and lets go of that of a document."""
    from cutienator.QtCore import QCoreApplication, QEvent
    page = self._page()
    script, document = [], []
    page.runJavaScript(
        '1', lambda result: script.append(result.isValid()))
    page.printToPdf(document.append)
    page.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(script, [False])
    self.assertEqual(document, [])
    self.assertEqual(self._kept(), 0)
    with self.assertRaises(RuntimeError):
      page.runJavaScript('1', script.append)
    with self.assertRaises(RuntimeError):
      page.printToPdf(document.append)
    self.assertEqual(self._kept(), 0)
