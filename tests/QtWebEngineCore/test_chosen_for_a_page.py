"""
TestChosenForAPage lets a page see a screen and a window, and says that a
notification is closed.
By hand: Qt alone makes what a page asks with, and only for one who has
pressed a button. No page comes from the network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QEvent, QModelIndex
from cutienator.QtCore import QPointF, QUrl, Qt
from cutienator.QtGui import QMouseEvent
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

HOME = QUrl('https://charon.test/a')
PAGE = """<!doctype html><title>hay</title><body style="margin:0">
<div id="all" style="height:100px">stack</div>"""
SEE = """navigator.mediaDevices.getDisplayMedia({video: true}).then(
stream => say("seen " + stream.getVideoTracks().map(
each => each.getSettings().displaySurface)),
wrong => say("no " + wrong.name))"""


class TestChosenForAPage(KeptTest):
  """QWebEngineDesktopMediaRequest, QWebEngineNotification, and a
  QWebEngineWebAuthUxRequest that is over."""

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

  def shown(self) -> Any:
    """Gives a page that has loaded, in a view on the screen."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineSettings
    from cutienator.QtWebEngineWidgets import QWebEngineView
    self.one, done = QWebEnginePage(self.profile), []
    self.one.settings().setAttribute(
        QWebEngineSettings.WebAttribute.ScreenCaptureEnabled, True)
    self.view = QWebEngineView(self.one)
    self.addCleanup(self.view.close)
    self.view.setWindowTitle('needle')
    self.view.resize(300, 200)
    self.view.show()
    self.one.loadFinished.connect(done.append)
    self.one.setHtml(PAGE, HOME)
    self.until(lambda: done and self.view.focusProxy(), 60.0)
    return self.one

  def mark(self) -> None:
    """Marks the view as shown, as the window manager of X11 does: Chromium
    lists no window without that, and a screen for tests has no manager."""
    if self.app.platformName() != 'xcb':
      return
    try:
      x11 = ctypes.CDLL('libX11.so.6')
    except OSError:
      return
    x11.XOpenDisplay.restype = ctypes.c_void_p
    x11.XInternAtom.restype = ctypes.c_ulong
    x11.XInternAtom.argtypes = [
        ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
    x11.XChangeProperty.argtypes = [
        ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong,
        ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_int]
    x11.XCloseDisplay.argtypes = [ctypes.c_void_p]
    display = x11.XOpenDisplay(None)
    if not display:
      return
    kind = x11.XInternAtom(display, b'WM_STATE', 0)
    #  1 is 'NormalState', and there is no window for its icon.
    state = (ctypes.c_long * 2)(1, 0)
    x11.XChangeProperty(
        display, int(self.view.winId()), kind, kind, 32, 0, state, 2)
    x11.XCloseDisplay(display)

  def press(self, script: str, isDone: Any) -> None:
    """Has a user press the page, which does something then, until that
    has come about."""
    self.one.runJavaScript(
        'window.say = word => { document.title = "" + word; }; '
        'document.getElementById("all").onclick = () => { %s }; 1' % script)
    kinds, left = QEvent.Type, Qt.MouseButton.LeftButton

    def try_() -> bool:
      """Presses, and says whether it has."""
      if not isDone():
        target, place = self.view.focusProxy(), QPointF(30.0, 30.0)
        for kind in (kinds.MouseButtonPress, kinds.MouseButtonRelease):
          self.app.sendEvent(target, QMouseEvent(
              kind, place, target.mapToGlobal(place), left, left,
              Qt.KeyboardModifier.NoModifier))
        self.app.processEvents()
      return bool(isDone())

    self.until(try_, 60.0)

  def chosen(self, name: str) -> str:
    """Lets a page see the first screen or window there is, and gives what
    it says of it."""
    one, asked, held = self.shown(), [], []  # type: Any
    self.mark()

    def choose(wish: Any) -> None:
      """Takes the first."""
      #  Qt takes the first screen by itself for who chose nothing, but not
      #  before the last copy of the wish is gone.
      held.append(type(wish)(wish))
      model = getattr(wish, '%ssModel' % name)()
      asked.append(model.rowCount(QModelIndex()))
      if not asked[-1]:
        wish.cancel()
        return
      choice = getattr(wish, 'select%s' % name.capitalize())
      choice(QModelIndex())
      choice(model.index(0, 0))

    one.desktopMediaRequested.connect(choose)
    #  The page is asked for that kind of picture, once it is chosen.
    one.permissionRequested.connect(lambda wish: wish.grant())
    self.press(SEE, lambda: asked)
    if not asked[0]:
      self.skipTest('there is no %s to be seen here' % name)
    self.until(lambda: one.title()[:3] in ('see', 'no '), 60.0)
    return one.title()

  def test_screen(self) -> None:
    """A page sees the screen the program chose."""
    self.assertEqual(self.chosen('screen'), 'seen monitor')

  def test_window(self) -> None:
    """A page sees the window the program chose."""
    self.assertEqual(self.chosen('window'), 'seen window')

  def test_closed(self) -> None:
    """Who shows a notification hears that it is closed."""
    from cutienator.QtWebEngineCore import QWebEnginePermission as May
    told, closed = [], []  # type: Any
    self.profile.setNotificationPresenter(told.append)
    self.addCleanup(self.profile.setNotificationPresenter, None)
    self.profile.queryPermission(
        HOME, May.PermissionType.Notifications).grant()
    one = self.shown()
    one.runJavaScript('var n = new Notification("hay"); 1')
    self.until(lambda: told, 60.0)
    told[0].closed.connect(lambda: closed.append(1))
    told[0].show()
    self.assertEqual(closed, [])
    one.runJavaScript('n.close(); 1')
    self.until(lambda: closed, 60.0)
    self.assertEqual(closed, [1])
    #  A program may tell of it as well.
    told[0].closed.emit()
    self.assertEqual(closed, [1, 1])

  def test_key_not_wanted_any_more(self) -> None:
    """A page wants a key and takes that back: the program hears it, and
    may ask for the state alone from then on (the ledger's P391)."""
    if not sys.platform.startswith('linux'):
      self.skipTest('the system itself asks for a key there')
    one, asked, told, refused = self.shown(), [], [], []  # type: Any

    def look(state: Any) -> None:
      """Asks for all there is, in the function that hears of the end."""
      told.append((state, asked[0].state()))
      for name, args in (('userNames', ()), ('relyingPartyId', ()),
                         ('pinRequest', ()), ('requestFailureReason', ()),
                         ('setSelectedAccount', ('hay',)),
                         ('setPin', ('1234',)), ('retry', ()),
                         ('cancel', ())):
        try:
          getattr(asked[0], name)(*args)
        except RuntimeError:
          refused.append(name)

    def note(wish: Any) -> None:
      """The page waits: every question has its answer."""
      asked.append(wish)
      self.assertEqual(wish.relyingPartyId(), 'charon.test')
      wish.stateChanged.connect(look)

    one.webAuthUxRequested.connect(note)
    one.runJavaScript(
        'var stop = new AbortController(); navigator.credentials.get({'
        'signal: stop.signal, publicKey: {challenge: new Uint8Array(16), '
        'rpId: "charon.test", timeout: 60000}}).catch('
        'wrong => { document.title = wrong.name; }); 1')
    self.until(lambda: asked, 60.0)
    self.assertEqual(told, [])
    one.runJavaScript('stop.abort(); 1')
    self.until(lambda: told and one.title() == 'AbortError', 60.0)
    over = type(asked[0]).WebAuthUxState.Completed
    self.assertEqual(told, [(over, over)])
    self.assertEqual(len(refused), 8)
