"""
TestLedgerEldritchWebRequests tests the 11 classes the web view of Qt Quick
hands out: what a page asks for, as the dialogs of its scripts, with the
answers of a program, its settings and its actions. Written by hand on
2026-12-17 (the ledger's P95).

Every profile of these tests is off the record: nothing is written into the
folders of the user. The two tests that need a server have one of their own
on this computer's own address.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import gc
import http.server
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
import time
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional

VIEWS = b'''
import QtQuick
import QtWebEngine
Window {
  width: 300; height: 200; visible: true
  WebEngineProfile { id: first; offTheRecord: true }
  WebEngineView {
    objectName: "web"; width: 150; height: 200; profile: first
  }
  WebEngineView {
    objectName: "second"; x: 150; width: 150; height: 200; profile: first
  }
}
'''
TEXT = '<title>Hej</title><p>hej hej</p>'
FORM = '''<title>Hej</title><style>body { margin: 0 }</style>
<input type="color" id="c" value="#102030"
 style="position:fixed;left:0;top:0;width:60px;height:30px">
<input type="file" id="d" multiple accept="image/png,.txt"
 style="position:fixed;left:0;top:70px;width:100px;height:30px">
<a title="a tip" style="position:fixed;left:70px;top:0;width:60px;
 height:60px;background:red">x</a>'''
FILES = ('Array.from(document.getElementById("d").files)'
         '.map(f => f.name + f.size).join()')
#  The name of each class after 'QQuickWebEngine', and its file.
STEMS = dict(
    Action='action', AuthenticationDialogRequest=(
        'authentication_dialog_request'),
    ClientCertificateOption='client_certificate_option',
    ClientCertificateSelection='client_certificate_selection',
    ColorDialogRequest='color_dialog_request',
    FileDialogRequest='file_dialog_request',
    JavaScriptDialogRequest='java_script_dialog_request',
    NewWindowRequest='new_window_request', Settings='settings',
    TooltipRequest='tooltip_request',
    TouchSelectionMenuRequest='touch_selection_menu_request')


class _Touched:
  """Stands in for the C++ object of a touch menu's request, which comes of a
  finger on a screen alone."""

  def __init__(self) -> None:
    """Nothing was said yet."""
    self.accepted = False

  def call(self, name: str, *args: Any) -> Any:
    """Answers as the rituals do."""
    if name.endswith('_flags'):
      return 5
    if name.endswith('_is_accepted'):
      return self.accepted
    if not name.endswith('_set_accepted'):
      raise AssertionError(name)
    self.accepted, = args
    return None


class _Page(http.server.BaseHTTPRequestHandler):
  """Shows who asked: by a name and a password, or by a certificate."""

  def do_GET(self) -> None:
    """Answers one question of the view."""
    given = self.headers.get('Authorization', '')
    if given:
      title = base64.b64decode(given.split()[-1]).decode()
    elif isinstance(self.connection, ssl.SSLSocket):
      found = self.connection.getpeercert()
      title = 'by %s' % (
          found['subject'][0][0][1] if found else 'nobody')
    else:
      title = ''
    known = title == 'me:secret' or title.startswith('by ')
    body = ('<title>%s</title>' % (title if known else 'refused')).encode()
    self.send_response(200 if known else 401)
    if not known:
      self.send_header('WWW-Authenticate', 'Basic realm="a place"')
    self.send_header('Content-Type', 'text/html')
    self.send_header('Content-Length', str(len(body)))
    self.end_headers()
    self.wfile.write(body)

  def log_message(self, *args: Any) -> None:
    """Says nothing."""


class TestLedgerEldritchWebRequests(BaseTest):
  """Tests of what the web view of Qt Quick hands out."""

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
    self.held = []  # type: List[Any]
    self._load(TEXT)

  def tearDown(self) -> None:
    """Removes the window with its views, and then the engine."""
    self.held.clear()
    self.window.deleteLater()
    self._settle()
    self.window = self.view = self.second = self.engine = None
    self._settle()

  def _settle(self) -> None:
    """Has both collectors run, and Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(3):
      gc.collect()
      if self.engine is not None:
        self.engine.collectGarbage()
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

  def _load(self, text: str) -> None:
    """Has the view show a page, and waits until it is there."""
    done = []  # type: List[str]

    def note(info: Any) -> None:
      """Notes how the loading stands."""
      done.append(info.status().name)

    self.view.loadingChanged.connect(note)
    self.view.loadHtml(text)
    self.assertTrue(self._wait(lambda: 'LoadSucceededStatus' in done))
    self.view.loadingChanged.disconnect(note)

  def _take(self, request: Any) -> None:
    """Takes a request on and keeps it."""
    self.assertFalse(request.isAccepted())
    request.setAccepted(True)
    self.assertTrue(request.isAccepted())
    self.held.append(request)

  def _title(self, title: str) -> None:
    """Waits until the page has a title."""
    self.assertTrue(
        self._wait(lambda: self.view.title() == title), self.view.title())

  def _result(self, script: str) -> Any:
    """What a script of the page gives."""
    got = []  # type: List[Any]
    self.view.runJavaScript(script, got.append)
    self.assertTrue(self._wait(lambda: got))
    return got[0].value()

  def _mouse(self, name: str, x: int, y: int, held: bool = False) -> None:
    """Sends the window something the mouse did."""
    from cutienator.QtCore import QCoreApplication, QEvent, QPointF, Qt
    from cutienator.QtGui import QMouseEvent
    left, none = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
    at = QPointF(x, y)
    QCoreApplication.sendEvent(self.window, QMouseEvent(
        getattr(QEvent.Type, name), at, at, at,
        none if name == 'MouseMove' else left, left if held else none,
        Qt.KeyboardModifier.NoModifier))

  def _click(self, x: int, y: int) -> Any:
    """Clicks into the page until it asks for something, and gives that."""
    self.held.clear()
    for _ in range(10):
      self._mouse('MouseMove', x, y)
      self._wait(lambda: False, 0.2)
      self._mouse('MouseButtonPress', x, y, True)
      self._mouse('MouseButtonRelease', x, y)
      if self._wait(lambda: self.held, 3.0):
        break
    self.assertTrue(self.held)
    return self.held[0]

  def _ask(self, script: str) -> Any:
    """Has a script of the page open a dialog, puts what it gives into the
    title, and gives the request."""
    self.held.clear()
    self.view.runJavaScript('document.title = "got " + String(%s)' % script)
    self.assertTrue(self._wait(lambda: self.held))
    return self.held[0]

  def _metaObjects(self) -> dict:
    """Qt's own words on each class a signal or a function of the view
    hands out, by the name of the class."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    out = dict()
    meta = self.view.metaObject()
    for index in range(meta.methodOffset(), meta.methodCount()):
      method = meta.method(index)
      for place in range(method.parameterCount()):
        found = method.parameterMetaType(place).metaObject()
        if found is not None:
          out[found.className()] = found
    for one in (self.view.settings(),
                self.view.action(QQuickWebEngineView.Back)):
      out[one.metaObject().className()] = one.metaObject()
    return out

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_ritual_is_used(self) -> None:
    """Each ritual file and its sigil file name the same rituals, the class
    file uses each, and no header of Qt's own is read."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    stems = ['q_quick_web_engine_%s' % stem for stem in STEMS.values()]
    pairs = [('_%s' % stem, stem) for stem in stems]
    total = 0
    for classFile, stem in [*pairs, ('_web_request', 'cute_web_request')]:
      with open(os.path.join(
          here, 'QtWebEngineQuick', '%s.py' % classFile)) as file:
        used = {*re.findall(r"'(ritual_\w+)'", file.read())}
      place = os.path.join(
          here, 'occult', 'rituals', 'QtWebEngineQuickRituals', stem)
      with open('%s.json' % place) as file:
        sigils = {*json.load(file)['sigils']}
      with open('%s.cpp' % place) as file:
        text = file.read()
      self.assertEqual(sigils, used, stem)
      self.assertEqual(sigils, {*re.findall(r'\b(ritual_\w+)\(', text)})
      self.assertNotIn('_p.h>', text)
      total += len(sigils)
    self.assertEqual(total, 140)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT THEY ARE  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_eldritch(self) -> None:
    """A program is handed each of them, and makes none."""
    from cutienator import QtWebEngineQuick
    from cutienator.QtCore import QObject
    from cutienator.QtWebEngineCore import QWebEngineNewWindowRequest
    for name in STEMS:
      cls = getattr(QtWebEngineQuick, 'QQuickWebEngine%s' % name)
      self.assertTrue(issubclass(cls, QObject))
      with self.assertRaises(EldritchError):
        cls()
    self.assertTrue(issubclass(
        QtWebEngineQuick.QQuickWebEngineNewWindowRequest,
        QWebEngineNewWindowRequest))

  def test_nothing_is_missing(self) -> None:
    """Each property, signal and slot Qt's meta objects have of the classes
    is there, and each member has Qt's own number."""
    from cutienator import QtWebEngineQuick
    others = dict(accepted='isAccepted', enabled='isEnabled')
    metas, members = self._metaObjects(), 0
    for name in STEMS:
      if name == 'ClientCertificateOption':
        continue
      meta = metas['QQuickWebEngine%s' % name]
      cls = getattr(QtWebEngineQuick, meta.className())
      for index in range(meta.propertyOffset(), meta.propertyCount()):
        found = meta.property(index)
        word = found.name()
        self.assertTrue(hasattr(cls, others.get(word, word)), word)
        if found.isWritable():
          self.assertTrue(
              hasattr(cls, 'set%s%s' % (word[0].upper(), word[1:])), word)
      for index in range(meta.methodOffset(), meta.methodCount()):
        word = bytes(meta.method(index).name().data()).decode()
        self.assertTrue(hasattr(cls, word), word)
      for index in range(meta.enumeratorOffset(), meta.enumeratorCount()):
        found = meta.enumerator(index)
        own = getattr(cls, found.enumName())
        for place in range(found.keyCount()):
          self.assertEqual(
              getattr(own, found.key(place)).value, found.value(place))
          members += 1
    self.assertEqual(members, 21)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DIALOGS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_script_dialogs(self) -> None:
    """A page waits for the program and goes on with its answer."""
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineJavaScriptDialogRequest as Request)
    self.view.javaScriptDialogRequested.connect(self._take)
    for script, member, answer, title in (
        ('confirm("yes?")', Request.DialogTypeConfirm, (), 'got true'),
        ('confirm("yes?")', Request.DialogTypeConfirm, None, 'got false'),
        ('prompt("yes?", "old")', Request.DialogTypePrompt, ('new',),
         'got new'),
        ('prompt("yes?", "old")', Request.DialogTypePrompt, None,
         'got null'),
        ('alert("yes?")', Request.DialogTypeAlert, (), 'got undefined')):
      request = self._ask(script)
      self.assertIsInstance(request, Request)
      self.assertIs(request.type(), member)
      self.assertEqual(request.message(), 'yes?')
      self.assertEqual(
          request.defaultText(), 'old' if 'old' in script else '')
      self.assertIsInstance(request.title(), str)
      self.assertEqual(request.securityOrigin().toString(), '')
      if answer is None:
        request.dialogReject()
      else:
        request.dialogAccept(*answer)
      self._title(title)
      #  A second answer does nothing.
      request.dialogAccept('late')
    for wrong in (3, None):
      with self.assertRaises(DispatchException):
        request.dialogAccept(wrong)
    with self.assertRaises(DispatchException):
      request.setAccepted(None)

  def test_answered_in_the_function(self) -> None:
    """The answer may come in the function connected as well."""

    def asked(request: Any) -> None:
      """Answers at once."""
      request.setAccepted(True)
      request.dialogAccept()

    self.view.javaScriptDialogRequested.connect(asked)
    self.view.runJavaScript('document.title = "got " + confirm("a")')
    self._title('got true')

  def test_held_until_let_go(self) -> None:
    """QML's garbage collector leaves a request alone for as long as Python
    has it, and takes it then, also where the program wrapped it for QML. On
    2026-12-17 it took one a program held, and the page stood still for
    good."""
    gone = []  # type: List[bool]
    self.view.javaScriptDialogRequested.connect(self._take)
    for wrapped in (False, True):
      request = self._ask('confirm("yes?")')
      request.destroyed.connect(lambda *_: gone.append(True))
      if wrapped:
        self.engine.newQObject(request)
      self._settle()
      self.assertEqual(gone, [])
      request.dialogAccept()
      self._title('got true')
      self.held.clear()
      del request
      self._settle()
      self.assertEqual(gone, [True])
      gone.clear()

  def test_qml_holds_it_too(self) -> None:
    """What a variable of QML has stays as Python lets go of it, and Python
    gets it back from there."""
    self.view.javaScriptDialogRequested.connect(self._take)
    request = self._ask('confirm("yes?")')
    keeper = self.engine.evaluate('({})')
    keeper.setProperty('request', self.engine.newQObject(request))
    del request
    self.held.clear()
    self._settle()
    again = keeper.property('request').toQObject()
    self.assertEqual(again.message(), 'yes?')
    again.dialogAccept()
    self._title('got true')

  def test_let_go_on_another_thread(self) -> None:
    """The last hold may go on any thread: the request goes on that of the
    program."""
    gone = []  # type: List[bool]
    self.view.javaScriptDialogRequested.connect(self._take)
    request = self._ask('confirm("yes?")')
    request.destroyed.connect(lambda *_: gone.append(True))
    request.dialogReject()
    self._title('got false')
    self.held.clear()
    box = [request]
    del request

    def drop() -> None:
      """Lets go of the request."""
      box.clear()
      gc.collect()

    thread = threading.Thread(target=drop)
    thread.start()
    thread.join()
    self._settle()
    self.assertEqual(gone, [True])

  def test_view_gone_first(self) -> None:
    """An answer after the view is gone does nothing, and the settings and
    actions of the view are gone with it."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    self.view.javaScriptDialogRequested.connect(self._take)
    request = self._ask('confirm("yes?")')
    settings = self.view.settings()
    back = self.view.action(QQuickWebEngineView.Back)
    self.view.deleteLater()
    self._settle()
    request.dialogAccept()
    request.dialogReject()
    self.assertEqual(request.message(), 'yes?')
    for call in (settings.autoLoadImages, back.text, back.trigger):
      with self.assertRaises(RuntimeError):
        call()

  def test_color(self) -> None:
    """A click on a field of color asks the program for one."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QColor
    from cutienator.QtWebEngineQuick import QQuickWebEngineColorDialogRequest
    self.view.colorDialogRequested.connect(self._take)
    self._load(FORM)
    now = 'document.getElementById("c").value'
    request = self._click(20, 15)
    self.assertIsInstance(request, QQuickWebEngineColorDialogRequest)
    self.assertEqual(request.color().name(), '#102030')
    request.dialogReject()
    self.assertEqual(self._result(now), '#102030')
    for color, name in ((QColor('red'), '#ff0000'),
                        (Qt.GlobalColor.blue, '#0000ff')):
      self._click(20, 15).dialogAccept(color)
      self.assertTrue(self._wait(lambda: self._result(now) == name, 5.0))
    with self.assertRaises(DispatchException):
      request.dialogAccept(None)

  def test_files(self) -> None:
    """A click on a field of files asks the program for some."""
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineFileDialogRequest as Request)
    self.view.fileDialogRequested.connect(self._take)
    self._load(FORM)
    folder = tempfile.mkdtemp(prefix='cutienator_')
    self.addCleanup(shutil.rmtree, folder, True)
    paths = [os.path.join(folder, name) for name in ('a.txt', 'b.txt')]
    for path in paths:
      with open(path, 'w') as file:
        file.write('four')
    request = self._click(20, 85)
    self.assertIsInstance(request, Request)
    self.assertIs(request.mode(), Request.FileModeOpenMultiple)
    self.assertEqual(
        [str(one) for one in request.acceptedMimeTypes()],
        ['image/png', '.txt'])
    self.assertEqual(request.defaultFileName(), '')
    for wrong in ('a.txt', [3], None):
      with self.assertRaises(DispatchException):
        request.dialogAccept(wrong)
    request.dialogAccept(paths)
    self.assertTrue(self._wait(
        lambda: self._result(FILES) == 'a.txt4,b.txt4', 5.0))
    self._click(20, 85).dialogAccept((paths[1],))
    self.assertTrue(self._wait(
        lambda: self._result(FILES) == 'b.txt4', 5.0))
    self._click(20, 85).dialogReject()
    self.assertTrue(self._wait(lambda: self._result(FILES) == '', 5.0))

  def test_password(self) -> None:
    """A server asks for a name and a password until it knows them."""
    from cutienator.QtCore import QUrl
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineAuthenticationDialogRequest as Request)
    self.view.authenticationDialogRequested.connect(self._take)
    place = 'http://127.0.0.1:%d/' % self._serve(None)
    self.view.setUrl(QUrl(place))
    self.assertTrue(self._wait(lambda: self.held))
    self._settle()
    request = self.held[0]
    self.assertIsInstance(request, Request)
    self.assertEqual(request.url().toString(), place)
    self.assertEqual(request.realm(), 'a place')
    self.assertEqual(request.proxyHost(), '127.0.0.1')
    self.assertIs(request.type(), Request.AuthenticationTypeHTTP)
    for wrong in (('me',), ('me', None), ()):
      with self.assertRaises(DispatchException):
        request.dialogAccept(*wrong)
    request.dialogAccept('me', 'wrong')
    self.assertTrue(self._wait(lambda: len(self.held) > 1))
    self.held[1].dialogAccept('me', 'secret')
    self._title('me:secret')

  def test_no_password(self) -> None:
    """The page shows what the server says to one who gives none."""
    from cutienator.QtCore import QUrl
    self.view.authenticationDialogRequested.connect(self._take)
    self.view.setUrl(QUrl('http://127.0.0.1:%d/' % self._serve(None)))
    self.assertTrue(self._wait(lambda: self.held))
    self.held[0].dialogReject()
    self._title('refused')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CERTIFICATES # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _serve(self, context: Optional[ssl.SSLContext]) -> int:
    """Starts a server of its own, and gives its port."""
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), _Page)
    if context is not None:
      server.socket = context.wrap_socket(server.socket, server_side=True)
    self.addCleanup(server.server_close)
    self.addCleanup(server.shutdown)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]

  def _makeKeys(self) -> ssl.SSLContext:
    """Makes a certificate for the server and two for the user, gives the
    profile those, and the server its own."""
    from cutienator.QtNetwork import QSsl, QSslCertificate, QSslKey
    if shutil.which('openssl') is None:
      raise SkipTest("no 'openssl' here to make certificates with")
    folder = tempfile.mkdtemp(prefix='cutienator_')
    self.addCleanup(shutil.rmtree, folder, True)
    store = self.view.profile().clientCertificateStore()
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    for name in ('localhost', 'alice', 'bob'):
      crt, key = (os.path.join(folder, name + end) for end in ('.c', '.k'))
      made = subprocess.run(
          ['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
           '-days', '30', '-subj', '/CN=%s' % name, '-keyout', key, '-out',
           crt], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
      if made.returncode:
        raise SkipTest("'openssl' made no certificate here")
      if name == 'localhost':
        context.load_cert_chain(crt, key)
        continue
      context.load_verify_locations(crt)
      with open(crt, 'rb') as first, open(key, 'rb') as second:
        store.add(QSslCertificate(first.read()),
                  QSslKey(second.read(), QSsl.KeyAlgorithm.Rsa))
    context.verify_mode = ssl.CERT_OPTIONAL
    self.view.certificateError.connect(
        lambda error: error.acceptCertificate())
    return context

  def test_certificates(self) -> None:
    """A server asks who the user is, and the program chooses by a place, by
    the certificate itself, or none. Each server asks once."""
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineClientCertificateOption as Option)
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineClientCertificateSelection as Selection)
    context = self._makeKeys()
    self.view.selectClientCertificate.connect(self.held.append)
    earlier = None  # type: Any
    for choose, title in (
        (lambda one, all_: one.select(1), 'by bob'),
        (lambda one, all_: one.select(all_[0]), 'by alice'),
        (lambda one, all_: all_[1].select(), 'by bob'),
        (lambda one, all_: one.selectNone(), 'by nobody')):
      self.held.clear()
      port = self._serve(context)
      self.view.setUrl(QUrl('https://localhost:%d/' % port))
      self.assertTrue(self._wait(lambda: self.held))
      self._settle()
      one = self.held[0]
      self.assertIsInstance(one, Selection)
      self.assertEqual(one.host().port(), port)
      options = [*one.certificates()]
      self.assertEqual([each.subject() for each in options],
                       ['alice', 'bob'])
      for option in options:
        self.assertIsInstance(option, Option)
        self.assertEqual(option.issuer(), option.subject())
        self.assertTrue(option.isSelfSigned())
        self.assertLess(option.effectiveDate(), option.expiryDate())
        self.assertIs(option.parent(), one)
        with self.assertRaises(RuntimeError):
          option.deleteLater()
      for wrong in (2, -1):
        with self.assertRaises(IndexError):
          one.select(wrong)
      for wrong in (None, QObject()):
        with self.assertRaises(DispatchException):
          one.select(wrong)
      if earlier is not None:
        with self.assertRaises(ValueError):
          one.select(earlier)
      choose(one, options)
      self._title(title)
      earlier = options[0]

  def test_one_certificate_held(self) -> None:
    """A certificate holds the selection it is in."""
    from cutienator.QtCore import QUrl
    context = self._makeKeys()
    self.view.selectClientCertificate.connect(self.held.append)
    self.view.setUrl(QUrl('https://localhost:%d/' % self._serve(context)))
    self.assertTrue(self._wait(lambda: self.held))
    option = self.held.pop().certificates()[0]
    self._settle()
    self.assertEqual(option.subject(), 'alice')
    option.select()
    self._title('by alice')

  def test_no_certificate_chosen(self) -> None:
    """The page goes on without one once nothing has the selection."""
    from cutienator.QtCore import QUrl
    context = self._makeKeys()
    self.view.selectClientCertificate.connect(self.held.append)
    self.view.setUrl(QUrl('https://localhost:%d/' % self._serve(context)))
    self.assertTrue(self._wait(lambda: self.held))
    self.held.clear()
    self._settle()
    self._title('by nobody')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TOOLTIPS, MENUS, WINDOWS # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_tooltip(self) -> None:
    """The page says what is to be shown at the mouse, and when no more."""
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineTooltipRequest as Request)
    self.view.tooltipRequested.connect(self._take)
    self._load(FORM)
    for step in range(60):
      self._mouse('MouseMove', 80 + step % 20, 30)
      if self._wait(lambda: self.held, 0.3):
        break
    shown = self.held[0]
    self.assertIsInstance(shown, Request)
    self.assertIs(shown.type(), Request.Show)
    self.assertEqual(shown.text(), 'a tip')
    self.assertIsInstance(shown.x(), int)
    self.assertIsInstance(shown.y(), int)
    for step in range(60):
      self._mouse('MouseMove', 20 + step % 20, 150)
      if self._wait(lambda: self.held[-1].type() is Request.Hide, 0.3):
        break
    self.assertIs(self.held[-1].type(), Request.Hide)
    self.assertEqual(self.held[-1].text(), '')
    with self.assertRaises(RuntimeError):
      shown.deleteLater()

  def test_touch_menu(self) -> None:
    """What the request of the menu at a marked text says, with a stand-in:
    no test has a finger."""
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineTouchSelectionMenuRequest as Request)
    request = Request.__new__(Request)
    request.__ugly_side__ = _Touched()
    flags = request.touchSelectionCommandFlags()
    self.assertIsInstance(flags, Request.TouchSelectionCommandFlag)
    self.assertIn(Request.Cut, flags)
    self.assertNotIn(Request.Copy, flags)
    self.assertIn(Request.Paste, flags)
    self._take(request)

  def test_new_window(self) -> None:
    """The request of a new window shows it in another view, and is over
    once the functions connected have run."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineNewWindowRequest

    def opened(request: Any) -> None:
      """Has the second view show it."""
      self.assertIsInstance(request, QQuickWebEngineNewWindowRequest)
      self.assertEqual(request.requestedUrl().toString(), 'about:blank')
      for wrong in (3, 'view'):
        with self.assertRaises(DispatchException):
          request.openIn(wrong)
      request.openIn(self.second)
      self.held.append(request)

    self.view.newWindowRequested.connect(opened)
    self.view.runJavaScript(
        'window.open("about:blank").document.title = "new"')
    self.assertTrue(self._wait(lambda: self.second.title() == 'new'))
    with self.assertRaises(RuntimeError):
      self.held[0].openIn(self.second)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTINGS AND ACTIONS # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_settings(self) -> None:
    """Each setting is set the other way and back, and tells of it once each
    time."""
    from cutienator.QtWebEngineQuick import (
        QQuickWebEngineSettings as Settings)
    settings = self.view.settings()
    self.assertIsInstance(settings, Settings)
    self.assertIs(self.view.settings(), settings)
    names = [name[:-7] for name in Settings.__qt_signals__]
    self.assertEqual(len(names), 41)
    for name in names:
      told = []  # type: List[bool]
      getattr(settings, name + 'Changed').connect(
          lambda told=told: told.append(True))
      read = getattr(settings, name)
      write = getattr(settings, 'set%s%s' % (name[0].upper(), name[1:]))
      first = read()
      if isinstance(first, bool):
        other = not first  # type: Any
      elif isinstance(first, str):
        other = 'utf-8'
      else:
        other = [one for one in type(first) if one is not first][-1]
      for value in (other, other, first):
        write(value)
        self.assertEqual(read(), value, name)
      self.assertEqual(len(told), 2, name)
      with self.assertRaises(DispatchException):
        write(None)
    self.assertFalse(hasattr(Settings, 'Disallow'))
    settings.setUnknownUrlSchemePolicy('DisallowUnknownUrlSchemes')
    self.assertIs(settings.unknownUrlSchemePolicy(),
                  Settings.DisallowUnknownUrlSchemes)

  def test_settings_of_one_view(self) -> None:
    """A page goes by the settings of its own view."""
    page = '<title>a</title><script>document.title = "b"</script>'
    self.view.settings().setJavascriptEnabled(False)
    self._load(page)
    self._title('a')
    self.assertTrue(self.second.settings().javascriptEnabled())
    self.view.settings().setJavascriptEnabled(True)
    self._load(page)
    self._title('b')

  def test_local_files(self) -> None:
    """One setting says what another is that was never set."""
    from cutienator.QtWebEngineCore import (
        QWebEngineProfile, QWebEngineSettings)
    word = QWebEngineSettings.WebAttribute
    settings = self.view.settings()
    self.assertTrue(settings.localContentCanAccessFileUrls())
    settings.setLocalContentCanAccessRemoteUrls(True)
    #  What Qt says of the other is not the same in every build of it: it is
    #  what it says of the settings of a profile.
    profile = QWebEngineProfile()
    profile.settings().setAttribute(
        word.LocalContentCanAccessRemoteUrls, True)
    self.assertEqual(
        settings.localContentCanAccessFileUrls(), profile.settings(
        ).testAttribute(word.LocalContentCanAccessFileUrls))
    settings.setLocalContentCanAccessFileUrls(True)
    self.assertTrue(settings.localContentCanAccessRemoteUrls())
    self.assertTrue(settings.localContentCanAccessFileUrls())

  def test_action(self) -> None:
    """An action says whether it can be done, tells of a change, and is
    done."""
    from cutienator.QtCore import QUrl
    from cutienator.QtWebEngineQuick import QQuickWebEngineAction
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    back = self.view.action(QQuickWebEngineView.Back)
    self.assertIsInstance(back, QQuickWebEngineAction)
    self.assertIs(self.view.action(QQuickWebEngineView.Back), back)
    self.assertEqual(back.text(), 'Back')
    self.assertEqual(back.iconName(), 'go-previous')
    self.assertFalse(back.isEnabled())
    told = []  # type: List[Any]
    back.enabledChanged.connect(lambda: told.append(back.isEnabled()))
    back.triggered.connect(lambda: told.append('done'))
    for title in ('a', 'b'):
      self.view.setUrl(QUrl('data:text/html,<title>%s</title>' % title))
      self._title(title)
    self.assertTrue(self._wait(back.isEnabled))
    self.assertEqual(told, [True])
    back.trigger()
    self.assertIn('done', told)
    self._title('a')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT QT GOES ON USING  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_not_removed_by_a_program(self) -> None:
    """Each object Qt goes on using refuses to be removed or moved: until
    2026-12-17 the program ended at the next page, with the history, the
    cookie store, the client hints and the extension manager as well."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineView
    profile = self.view.profile()
    for one in (
        self.view.settings(), self.view.action(QQuickWebEngineView.Back),
        self.view.history(), profile.cookieStore(), profile.clientHints(),
        profile.extensionManager()):
      for call in (one.deleteLater, lambda one=one: one.setParent(None)):
        with self.assertRaises(RuntimeError):
          call()
    self._settle()
    self._load(TEXT)
    self.assertEqual(self.view.title(), 'Hej')
