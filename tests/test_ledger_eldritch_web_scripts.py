"""
TestLedgerEldritchWebScripts tests QQuickWebEngineScriptCollection of
QtWebEngineQuick, the scripts a profile or a view of Qt Quick's web engine
runs in its pages, with 'QQuickWebEngineProfile.userScripts', which hands it
out: written by hand on 2026-12-16 (the ledger's P95). With them the function
'QtWebEngineQuick.initialize', which belongs to no class.

Every profile of these tests is off the record: nothing is written into the
folders of the user, and no page comes from a network.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import sys
import time
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

PROFILE = b'''
import QtQuick
import QtWebEngine
Item {
  property int changes: 0
  property WebEngineProfile own: WebEngineProfile {
    offTheRecord: true
    userScripts.collection: [
      {name: "first", sourceCode: "1",
       injectionPoint: WebEngineScript.DocumentReady}]
    userScripts.onCollectionChanged: changes += 1
  }
}
'''
VIEW = b'''
import QtQuick
import QtWebEngine
Window {
  width: 200; height: 150; visible: true
  WebEngineView {
    objectName: "web"
    anchors.fill: parent
    property int loads: 0
    profile: WebEngineProfile { offTheRecord: true }
    onLoadingChanged: function(info) {
      if (info.status === WebEngineView.LoadSucceededStatus) loads += 1
    }
  }
}
'''


class TestLedgerEldritchWebScripts(BaseTest):
  """Tests of the scripts of Qt Quick's web engine."""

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
    from cutienator.QtCore import QCoreApplication, Qt
    from cutienator.QtGui import QGuiApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      shared = Qt.ApplicationAttribute.AA_ShareOpenGLContexts
      QCoreApplication.setAttribute(shared)
      cls.app = QGuiApplication(sys.argv[:1])
    if not isinstance(cls.app, QGuiApplication):
      raise SkipTest('the web engine needs a QGuiApplication, and another '
                     'test made a QCoreApplication')

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _profile() -> Any:
    """Gives a new profile, off the record as Qt makes it."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineProfile
    return QQuickWebEngineProfile()

  @staticmethod
  def _script(name: str, code: str) -> Any:
    """Gives a script that runs as a page is there, beside its own."""
    from cutienator.QtWebEngineCore import QWebEngineScript
    out = QWebEngineScript()
    out.setName(name)
    out.setSourceCode(code)
    out.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentReady)
    out.setWorldId(QWebEngineScript.ScriptWorldId.MainWorld)
    return out

  @staticmethod
  def _names(held: Any) -> List[str]:
    """Gives the names of all scripts there, sorted."""
    return sorted(script.name() for script in held.collection())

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

  def _made(self, text: bytes) -> Tuple[Any, Any]:
    """Gives the object of a text of QML, with its engine."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(text, QUrl())
    if 'is not installed' in component.errorString():
      raise SkipTest('the module QtWebEngine of QML is not installed here')
    self.assertFalse(component.isError(), component.errorString())
    return component.create(), engine

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """Qt hands its objects out, and a program makes none."""
    from cutienator import QtWebEngineQuick
    from cutienator.QtCore import QObject
    cls = QtWebEngineQuick.QQuickWebEngineScriptCollection
    self.assertIn('QQuickWebEngineScriptCollection',
                  QtWebEngineQuick.__all__)
    self.assertTrue(issubclass(cls, QObject))
    with self.assertRaises(EldritchError):
      cls()

  def test_each_ritual_is_used(self) -> None:
    """The ritual file, its sigil file and the class file name the same
    rituals."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    stem = 'q_quick_web_engine_script_collection'
    place = os.path.join(
        here, 'occult', 'rituals', 'QtWebEngineQuickRituals', stem)
    with open('%s.json' % place) as file:
      sigils = {*json.load(file)['sigils']}
    with open('%s.cpp' % place) as file:
      written = {*re.findall(r'\b(ritual_\w+)\(', file.read())}
    with open(os.path.join(
        here, 'QtWebEngineQuick', '_%s.py' % stem)) as file:
      named = {*re.findall(r"'(ritual_\w+)'", file.read())}
    self.assertEqual(len(sigils), 9)
    self.assertEqual(sigils, written)
    self.assertEqual(sigils, named)

  def test_initialize(self) -> None:
    """Qt's function of the namespace is one of the package."""
    from cutienator import QtWebEngineQuick
    self.assertIn('initialize', QtWebEngineQuick.__all__)
    self.assertIsNone(QtWebEngineQuick.initialize())
    with self.assertRaises(DispatchException):
      QtWebEngineQuick.initialize(1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SCRIPTS OF A PROFILE # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_profile_hands_it_out(self) -> None:
    """The same one each time, by the property too, and another for another
    profile."""
    from cutienator.QtWebEngineQuick import QQuickWebEngineScriptCollection
    profile, other = self._profile(), self._profile()
    held = profile.userScripts()
    self.assertIs(type(held), QQuickWebEngineScriptCollection)
    self.assertIs(profile.userScripts(), held)
    self.assertIs(profile.property('userScripts').value(), held)
    self.assertIsNot(other.userScripts(), held)
    held.insert(self._script('one', '1'))
    self.assertEqual(self._names(other.userScripts()), [])

  def test_insert_find_remove(self) -> None:
    """One script, a list and a tuple of them go in; they are found by name
    and by what they are, and taken out."""
    from cutienator.QtCore import QList
    from cutienator.QtWebEngineCore import QWebEngineScript
    profile = self._profile()
    held = profile.userScripts()
    one, two = self._script('a', '1'), self._script('b', '2')
    three = self._script('b', '3')
    self.assertEqual(len(held.collection()), 0)
    self.assertFalse(held.contains(one))
    self.assertIsNone(held.insert(one))
    self.assertTrue(held.contains(one))
    self.assertFalse(held.contains(two))
    held.insert([two, three])
    self.assertEqual(self._names(held), ['a', 'b', 'b'])
    self.assertIsInstance(held.collection(), QList[QWebEngineScript])
    self.assertIsInstance(held.find('b'), QList[QWebEngineScript])
    codes = sorted(script.sourceCode() for script in held.find('b'))
    self.assertEqual(codes, ['2', '3'])
    self.assertEqual(len(held.find('c')), 0)
    self.assertTrue(held.remove(two))
    self.assertFalse(held.remove(two))
    self.assertEqual(self._names(held), ['a', 'b'])
    held.clear()
    self.assertEqual(self._names(held), [])
    held.insert((one, two))
    self.assertEqual(self._names(held), ['a', 'b'])

  def test_qt_holds_copies(self) -> None:
    """A script changed after it went in, and a list that was given back,
    change nothing."""
    profile = self._profile()
    held = profile.userScripts()
    one = self._script('a', '1')
    held.insert(one)
    one.setName('other')
    self.assertEqual(self._names(held), ['a'])
    self.assertFalse(held.contains(one))
    held.collection().append(self._script('b', '2'))
    self.assertEqual(self._names(held), ['a'])

  def test_set_collection_and_the_signal(self) -> None:
    """'setCollection' puts scripts in the place of all, and tells so where
    they are others; the rest tells nothing. The signal is sent by a program
    too."""
    profile = self._profile()
    held = profile.userScripts()
    seen = []
    held.collectionChanged.connect(lambda: seen.append(1))
    one, two = self._script('a', '1'), self._script('b', '2')
    held.insert(one)
    self.assertEqual(len(seen), 0)
    held.setCollection([two])
    self.assertEqual(self._names(held), ['b'])
    self.assertEqual(len(seen), 1)
    held.setCollection([two])
    self.assertEqual(len(seen), 1)
    held.setCollection((one, two))
    self.assertEqual(self._names(held), ['a', 'b'])
    self.assertEqual(len(seen), 2)
    held.remove(one)
    held.clear()
    self.assertEqual(len(seen), 2)
    held.collectionChanged.emit()
    self.assertEqual(len(seen), 3)

  def test_heard_where_nothing_holds_it(self) -> None:
    """A connection stays though nothing holds the cute object, and what a
    connected function raises reaches the one that changed the scripts."""
    profile = self._profile()
    seen = []
    profile.userScripts().collectionChanged.connect(lambda: seen.append(1))
    gc.collect()
    profile.userScripts().setCollection([self._script('a', '1')])
    self.assertEqual(seen, [1])

    def raises() -> None:
      """Raises."""
      raise ValueError('of the program')

    profile.userScripts().collectionChanged.connect(raises)
    with self.assertRaises(ValueError):
      profile.userScripts().setCollection([])
    self.assertEqual(self._names(profile.userScripts()), [])

  def test_what_is_refused(self) -> None:
    """What is no script, None among them, never reaches C++."""
    profile = self._profile()
    held = profile.userScripts()
    for name in ('contains', 'find', 'setCollection', 'insert', 'remove'):
      for wrong in (None, 7, [7], profile):
        with self.subTest(name=name, wrong=type(wrong).__name__):
          with self.assertRaises(DispatchException):
            getattr(held, name)(wrong)
    held.insert([])
    self.assertEqual(self._names(held), [])

  def test_a_program_does_not_remove_it(self) -> None:
    """The profile goes on using it: no 'deleteLater' and no other
    parent."""
    profile = self._profile()
    held = profile.userScripts()
    for use in (held.deleteLater, lambda: held.setParent(self.app)):
      with self.assertRaises(RuntimeError) as caught:
        use()
      self.assertIn('the profile or the view', str(caught.exception))
    self.assertEqual(self._names(held), [])

  def test_it_goes_with_the_profile(self) -> None:
    """Removed by 'deleteLater', or held by nothing: each use of the scripts
    raises."""
    profile = self._profile()
    held = profile.userScripts()
    profile.deleteLater()
    self._settle()
    alone = self._profile().userScripts()
    self._settle()
    for gone in (held, alone):
      for use in (gone.collection, gone.clear, lambda: gone.insert([])):
        with self.assertRaises(RuntimeError):
          use()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WITH QML # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_profile_of_qml(self) -> None:
    """The scripts a text of QML gave a profile are read, and QML hears of
    new ones."""
    made, engine = self._made(PROFILE)
    held = made.property('own').value().userScripts()
    script, = held.collection()
    self.assertEqual(script.name(), 'first')
    self.assertEqual(script.sourceCode(), '1')
    before = made.property('changes').value()
    held.setCollection([self._script('b', '2')])
    self.assertEqual(made.property('changes').value(), before + 1)
    made.deleteLater()
    self._settle()
    with self.assertRaises(RuntimeError):
      held.collection()
    engine.deleteLater()
    self._settle()

  def test_a_script_runs_in_a_page(self) -> None:
    """One of the profile runs in the page the view loads. The view has
    scripts of its own, which go with it. Whether one of those ran is not
    asked: Qt skips them in some pages, in QML alone too."""
    from cutienator.QtCore import QObject
    from cutienator.QtWebEngineQuick import QQuickWebEngineScriptCollection
    window, engine = self._made(VIEW)
    view = window.findChild(QObject, 'web')
    profile = view.property('profile').value()
    profile.userScripts().insert(
        self._script('one', 'document.title += " profile"'))
    own = view.property('userScripts').value()
    self.assertIs(type(own), QQuickWebEngineScriptCollection)
    self.assertIsNot(own, profile.userScripts())
    self.assertEqual(self._names(own), [])
    own.insert(self._script('two', 'window.own = true'))
    self.assertEqual(self._names(own), ['two'])
    self.assertEqual(self._names(profile.userScripts()), ['one'])
    view.setProperty('url', 'data:text/html,<title>plain</title>x')
    self.assertTrue(self._wait(lambda: view.property('loads').value()))
    wanted = 'plain profile'
    self._wait(lambda: view.property('title').value() == wanted, 10.0)
    self.assertEqual(view.property('title').value(), wanted)
    window.deleteLater()
    self._settle()
    with self.assertRaises(RuntimeError):
      own.collection()
    engine.deleteLater()
    self._settle()
