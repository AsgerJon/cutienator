"""
TestLedgerP162Forms tests forms of functions cutienator had in another form
alone, which nothing had counted as missing until 2026-12-17 (the ledger's
P162): 'menu.addAction("Open", self.open)', 'QThreadPool.start(function)',
'QShortcut(keys, window, function)' and others; and five functions that read
an address as a number or handed a number over as one (P164).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import tempfile
import threading
import time
import weakref
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

MACHINE = b"""
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" initial="red"
  datamodel="null">
  <state id="red"><transition event="go" target="green"/></state>
  <state id="green"><transition event="stop" target="red"/></state>
</scxml>
"""


class _Thing:
  """An object of a program whose method is handed over."""

  def __init__(self, seen: List[Any]) -> None:
    """Remembers the list it notes into."""
    self.seen = seen

  def take(self, *args) -> None:
    """Notes what it is handed."""
    self.seen.append(args)


class TestLedgerP162Forms(BaseTest):
  """Tests of the forms that were missing."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  def _spin(self, until: Callable, seconds: float = 10.0) -> None:
    """Runs the loop of events until something holds."""
    end = time.monotonic() + seconds
    while not until() and time.monotonic() < end:
      self.app.processEvents()
      time.sleep(0.002)

  def _remove(self, item: Any) -> None:
    """Has Qt remove an object now."""
    from cutienator.QtCore import QCoreApplication, QEvent
    item.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)

  def _waitGone(self, weak: Any) -> None:
    """Waits until nothing holds an object of the program any more. Qt
    removes what held it by 'deleteLater', which no loop runs here."""
    from cutienator.QtCore import QCoreApplication, QEvent

    def gone() -> bool:
      """Removes what is to be removed, and looks."""
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
      return True if weak() is None else False

    self._spin(gone)
    self.assertIsNone(weak())

  #@ ACTIONS AND SHORTCUTS

  def test_add_action(self) -> None:
    """Each of the four shapes, with a function and with an object in front
    of it, in a QMenu, a QMenuBar, a QToolBar and a QWidget."""
    from cutienator.QtCore import QObject
    from cutienator.QtGui import QIcon, QKeySequence
    from cutienator.QtWidgets import QMenu, QMenuBar, QToolBar, QWidget
    seen = []  # type: List[Any]
    thing, there = _Thing(seen), QObject()
    for cls in (QMenu, QMenuBar, QToolBar, QWidget):
      with self.subTest(cls.__name__):
        held = cls()
        for front in (('a',), (QIcon(), 'a')):
          for keys in ((), ('Ctrl+K',), (QKeySequence('Ctrl+K'),)):
            for context in ((), (there,)):
              action = held.addAction(*front, *keys, *context, thing.take)
              self.assertEqual(action.text(), 'a')
              self.assertEqual(action.shortcut().toString(),
                               'Ctrl+K' if keys else '')
              self.assertIs(held.actions()[-1], action)
              action.trigger()
              self.assertEqual(seen, [(False,)])
              seen.clear()

  def test_add_action_goes_with_an_object(self) -> None:
    """The connection ends with the object; a type of connection is taken;
    and one that cannot be made leaves no action behind."""
    from cutienator.QtCore import QObject, Qt
    from cutienator.QtWidgets import QMenu
    seen = []  # type: List[Any]
    menu, there = QMenu(), QObject()
    action = menu.addAction('a', there, lambda: seen.append('a'))
    action.trigger()
    self._remove(there)
    action.trigger()
    self.assertEqual(seen, ['a'])
    kind = Qt.ConnectionType
    action = menu.addAction(
        'b', menu, lambda: seen.append('b'), kind.QueuedConnection)
    action.trigger()
    self.assertEqual(seen, ['a'])
    self._spin(lambda: len(seen) > 1)
    self.assertEqual(seen, ['a', 'b'])
    count = len(menu.actions())
    with self.assertRaises(ValueError):
      menu.addAction('c', menu, print,
                     kind.QueuedConnection | kind.DirectConnection)
    self.assertEqual(len(menu.actions()), count)
    with self.assertRaises(DispatchException):
      menu.addAction('d', object())

  def test_add_action_of_a_menu(self) -> None:
    """The keys last, as QMenu has it beside; and a class of a program that
    writes 'addAction' itself is called once."""
    from cutienator.QtWidgets import QMenu
    seen = []  # type: List[Any]

    class Own(QMenu):
      """Notes each call."""

      def addAction(self, *args) -> Any:
        """Notes how many arguments there are."""
        seen.append(len(args))
        return super().addAction(*args)

    menu = Own()
    action = menu.addAction('a', lambda: seen.append('a'), 'Ctrl+A')
    self.assertEqual(action.shortcut().toString(), 'Ctrl+A')
    action.trigger()
    self.assertEqual(seen, [3, 'a'])

  def test_shortcuts(self) -> None:
    """A function, an object and a function, and two of each; a standard key
    brings all the keys the system has for it."""
    from cutienator.QtCore import QObject, Qt
    from cutienator.QtGui import QKeySequence, QShortcut
    from cutienator.QtWidgets import QWidget
    seen = []  # type: List[Any]
    window = QWidget()
    left, right = QObject(), QObject()

    def one() -> None:
      """The first function."""
      seen.append(1)

    def two() -> None:
      """The second function."""
      seen.append(2)

    where = Qt.ShortcutContext
    for args, first, second in (
        ((one,), [1], []), ((left, one), [1], []),
        ((left, one, two), [1], [2]), ((left, one, right, two), [1], [2])):
      for more in ((), (where.ApplicationShortcut,)):
        short = QShortcut('Ctrl+K', window, *args, *more)
        self.assertEqual(short.key().toString(), 'Ctrl+K')
        self.assertIs(short.context(),
                      more[0] if more else where.WindowShortcut)
        self.assertIs(short.parent(), window)
        for signal, wanted in ((short.activated, first),
                               (short.activatedAmbiguously, second)):
          signal.emit()
          self.assertEqual(seen, wanted)
          seen.clear()
    short = QShortcut('Ctrl+L', window, left, one, right, two)
    self._remove(left)
    short.activated.emit()
    short.activatedAmbiguously.emit()
    self.assertEqual(seen, [2])
    key = QKeySequence.StandardKey.Copy
    short = QShortcut(key, window, one)
    self.assertEqual([x.toString() for x in short.keys()],
                     [x.toString() for x in QKeySequence.keyBindings(key)])
    with self.assertRaises(DispatchException):
      QShortcut('Ctrl+M', window, one, two)

  def test_timer(self) -> None:
    """'callOnTimeout' of a QTimer with an object in front."""
    from cutienator.QtCore import QObject, Qt, QTimer
    seen = []  # type: List[Any]
    timer, there = QTimer(), QObject()
    self.assertTrue(timer.callOnTimeout(lambda: seen.append('alone')))
    self.assertTrue(timer.callOnTimeout(there, lambda: seen.append('with')))
    timer.callOnTimeout(there, lambda: seen.append('late'),
                        Qt.ConnectionType.QueuedConnection)
    timer.timeout.emit()
    self.assertEqual(seen, ['alone', 'with'])
    self._spin(lambda: len(seen) > 2)
    self.assertEqual(seen, ['alone', 'with', 'late'])
    self._remove(there)
    timer.timeout.emit()
    self.assertEqual(seen[3:], ['alone'])

  #@ FUNCTIONS QT CALLS ELSEWHERE

  def test_thread_pool(self) -> None:
    """A function is run by a thread of the pool, by its rank, or refused at
    once by a pool with no thread free, and let go either way."""
    from cutienator.QtCore import QThreadPool
    seen = []  # type: List[Any]
    pool, held = QThreadPool(), threading.Event()
    pool.setMaxThreadCount(1)
    pool.start(held.wait)
    thing = _Thing(seen)
    weak = weakref.ref(thing)
    self.assertFalse(pool.tryStart(thing.take))
    del thing
    gc.collect()
    self.assertIsNone(weak())
    for rank in (1, 3, 2):
      pool.start(lambda rank=rank: seen.append(rank), rank)
    held.set()
    self.assertTrue(pool.waitForDone())
    self.assertEqual(seen, [3, 2, 1])
    seen.clear()
    self.assertTrue(pool.tryStart(
        lambda: seen.append(threading.get_ident())))
    self.assertTrue(pool.waitForDone())
    pool.reserveThread()
    pool.startOnReservedThread(lambda: seen.append(threading.get_ident()))
    self.assertTrue(pool.waitForDone())
    self.assertEqual(len(seen), 2)
    self.assertNotIn(threading.get_ident(), seen)
    for wrong, error in ((3, DispatchException),
                         (lambda one: one, TypeError)):
      with self.assertRaises(error):
        pool.start(wrong)

  def test_thread_pool_raising(self) -> None:
    """What a function of the pool raises comes out where Python next comes
    back from Qt."""
    from cutienator.QtCore import QThreadPool
    pool = QThreadPool()

    def wrong() -> None:
      """Raises."""
      raise ValueError('in the pool')

    with self.assertRaises(ValueError):
      pool.start(wrong)
      pool.waitForDone()
      pool.activeThreadCount()

  def test_look_up_host(self) -> None:
    """The address of this computer is looked up, which asks no server; the
    function is let go once called, and where its object went first."""
    if 'QtNetwork' not in Rituals.getInstalledParts():
      raise SkipTest('QtNetwork is not installed here')
    from cutienator.QtCore import QObject
    from cutienator.QtNetwork import QHostInfo
    seen = []  # type: List[Any]
    there = QObject()
    for context in ((), (there,), (None,)):
      thing = _Thing(seen)
      weak = weakref.ref(thing)
      number = QHostInfo.lookupHost('127.0.0.1', *context, thing.take)
      del thing
      self._spin(lambda: seen)
      (info,), = seen
      seen.clear()
      self.assertEqual(info.lookupId(), number)
      self.assertEqual([one.toString() for one in info.addresses()],
                       ['127.0.0.1'])
      self._waitGone(weak)
    QHostInfo.lookupHost('127.0.0.1', lambda: seen.append('nothing'))
    self._spin(lambda: seen)
    self.assertEqual(seen, ['nothing'])
    seen.clear()
    thing = _Thing(seen)
    weak = weakref.ref(thing)
    QHostInfo.lookupHost('127.0.0.1', there, thing.take)
    del thing
    self._remove(there)
    self._waitGone(weak)
    self.assertEqual(seen, [])

  def test_state_machine(self) -> None:
    """A state entered and left, an event, and both no more once the
    connection ended or its object went."""
    if 'QtScxml' not in Rituals.getInstalledParts():
      raise SkipTest('QtScxml is not installed here')
    from cutienator.QtCore import QBuffer, QIODevice, QObject
    from cutienator.QtScxml import QScxmlStateMachine
    seen, events = [], []  # type: List[Any], List[Any]
    device = QBuffer()
    device.setData(MACHINE.strip())
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    machine = QScxmlStateMachine.fromData(device)
    self.assertEqual(len(machine.parseErrors()), 0)
    there = QObject()
    made = machine.connectToState('green', seen.append)
    self.assertTrue(made)
    self.assertTrue(machine.connectToState(
        'red', there, QScxmlStateMachine.onExit(
            lambda: seen.append('out of red'))))
    self.assertTrue(machine.connectToEvent(
        'go', lambda event: events.append(event.name())))
    self.assertTrue(machine.connectToEvent(
        '*', lambda: events.append('any')))
    self.assertFalse(machine.connectToState('blue', seen.append))
    machine.start()
    self._spin(lambda: machine.isActive('red'))
    machine.submitEvent('go')
    self._spin(lambda: len(seen) > 1 and len(events) > 1)
    self.assertEqual(sorted(map(str, seen)), ['True', 'out of red'])
    self.assertEqual(sorted(events), ['any', 'go'])
    machine.submitEvent('stop')
    self._spin(lambda: len(seen) > 2)
    self.assertIs(seen[2], False)
    self.assertTrue(QObject.disconnect(made))
    self._remove(there)
    machine.submitEvent('go')
    self._spin(lambda: machine.isActive('green'))
    self.assertEqual(len(seen), 3)

  #@ OTHER FORMS

  def test_values_of_the_core(self) -> None:
    """A version of any number of parts, the type of the system, the order of
    the Tab key."""
    from cutienator.QtCore import QList, QOperatingSystemVersion
    from cutienator.QtCore import QVersionNumber
    from cutienator.QtWidgets import QPushButton, QWidget
    self.assertEqual(QVersionNumber([6, 12, 0, 1]).toString(), '6.12.0.1')
    self.assertEqual(QVersionNumber(QList[int]([1, 2])),
                     QVersionNumber(1, 2))
    self.assertTrue(QVersionNumber([]).isNull())
    with self.assertRaises(DispatchException):
      QVersionNumber(['a'])
    now = QOperatingSystemVersion.current()
    kinds = QOperatingSystemVersion.OSType
    self.assertTrue(now.isAnyOfType([kinds.Windows, now.type()]))
    self.assertFalse(now.isAnyOfType(
        [one for one in kinds if one != now.type()]))
    with self.assertRaises(TypeException):
      now.isAnyOfType([3])
    window = QWidget()
    boxes = [QPushButton(name, window) for name in 'abcd']
    order = [boxes[2], boxes[0], boxes[1]]
    QWidget.setTabOrder(order)
    found, at = [], window.nextInFocusChain()
    while at is not window:
      found.append(at)
      at = at.nextInFocusChain()
    self.assertEqual([one.text() for one in found], ['c', 'a', 'b', 'd'])
    with self.assertRaises(TypeException):
      QWidget.setTabOrder([boxes[0], None])

  def test_time_zones(self) -> None:
    """The zones of a country, which a member of QLocale.Country names: it
    was taken for a number of seconds. And a zone of the program's own."""
    from cutienator.QtCore import QDate, QDateTime, QLocale, QTime
    from cutienator.QtCore import QTimeZone
    land = QLocale.Country
    names = [bytes(one.data()) for one in
             QTimeZone.availableTimeZoneIds(land.Denmark)]
    self.assertIn(b'Europe/Copenhagen', names)
    self.assertLess(len(names), 5)
    romance = b'Romance Standard Time'
    self.assertEqual(QTimeZone.windowsIdToDefaultIanaId(
        romance, land.Denmark).data(), b'Europe/Copenhagen')
    self.assertIn(b'Europe/Copenhagen', [
        bytes(one.data()) for one in QTimeZone.windowsIdToIanaIds(
            romance, land.Denmark)])
    zone = QTimeZone(b'Own/Zone', 5400, 'Own time', 'OWN', land.Denmark,
                     'words')
    self.assertTrue(zone.isValid())
    self.assertIs(zone.territory(), land.Denmark)
    self.assertEqual(zone.comment(), 'words')
    when = QDateTime(QDate(2026, 12, 17), QTime(12, 0), zone)
    self.assertEqual(when.toUTC().time().toString(), '10:30:00')
    self.assertEqual(zone.abbreviation(when), 'OWN')
    self.assertIs(QTimeZone(b'Own/Zone', 5400, 'Own', 'OWN').territory(),
                  land.AnyTerritory)

  def test_numbers_by_address(self) -> None:
    """What these five functions gave was the place of a number in memory, or
    they handed Qt a number as such a place, which ended the program."""
    from cutienator.QtCore import QDateTime, QFile, QFileDevice, QFileInfo
    from cutienator.QtCore import QLocale, QTimeZone
    from cutienator.QtGui import QFileSystemModel
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a')
      with open(path, 'w') as out:
        out.write('a')
      os.utime(path, (1000000000, 1100000000))
      info, wanted = QFileInfo(path), QFile.permissions(path)
      self.assertEqual(info.permissions(), wanted)
      self.assertTrue(
          info.permissions() & QFileDevice.Permission.ReadOwner)
      times = QFileDevice.FileTime
      for kind, seconds in ((times.FileAccessTime, 1000000000),
                            (times.FileModificationTime, 1100000000)):
        self.assertEqual(
            info.fileTime(kind), QDateTime.fromSecsSinceEpoch(seconds))
        inUtc = info.fileTime(
            kind, QTimeZone(QTimeZone.Initialization.UTC))
        self.assertEqual(inUtc.toSecsSinceEpoch(), seconds)
        self.assertEqual(inUtc.offsetFromUtc(), 0)
      model = QFileSystemModel()
      model.setRootPath(folder)
      self.assertEqual(model.permissions(model.index(path)), wanted)
    zone = QTimeZone(b'Europe/Copenhagen')
    if zone.isValid():
      self.assertIs(zone.territory(), QLocale.Country.Denmark)

  def test_network(self) -> None:
    """A subnet and a pair of credentials, each a tuple as Qt's own functions
    give it."""
    if 'QtNetwork' not in Rituals.getInstalledParts():
      raise SkipTest('QtNetwork is not installed here')
    from cutienator.QtNetwork import QHostAddress
    near = QHostAddress('10.1.2.3')
    for text, wanted in (('10.0.0.0/8', True), ('11.0.0.0/8', False)):
      self.assertIs(near.isInSubnet(QHostAddress.parseSubnet(text)), wanted)
    with self.assertRaises(DispatchException):
      near.isInSubnet(('a', 'b'))
    if 'QtNetworkAuth' not in Rituals.getInstalledParts():
      return
    from cutienator.QtNetworkAuth import QOAuth1
    auth = QOAuth1(self.app)
    auth.setClientCredentials(('id', 'secret'))
    auth.setTokenCredentials(('token', 'other'))
    self.assertEqual(auth.clientCredentials(), ('id', 'secret'))
    self.assertEqual(auth.tokenCredentials(), ('token', 'other'))

  def test_points_of_a_chart(self) -> None:
    """One setting of one point is set, and taken off."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise SkipTest('QtCharts is not installed here')
    from cutienator.QtCharts import QLineSeries, QXYSeries
    from cutienator.QtGui import QColor
    series = QLineSeries()
    for place in range(3):
      series.append(place, place)
    kind = QXYSeries.PointConfiguration
    series.setPointConfiguration(1, kind.Color, QColor('red'))
    series.setPointConfiguration(1, kind.Size, 7)
    series.setPointConfiguration(2, kind.Size, 8)
    held = dict(series.pointConfiguration(1))
    self.assertEqual(held[kind.Color].value(), QColor('red'))
    self.assertEqual(held[kind.Size].value(), 7)
    series.clearPointConfiguration(1, kind.Size)
    self.assertEqual([*dict(series.pointConfiguration(1))], [kind.Color])
    series.clearPointsConfiguration(kind.Size)
    self.assertEqual(len(series.pointConfiguration(2)), 0)
    self.assertEqual(len(series.pointConfiguration(1)), 1)
    series.clearPointsConfiguration()
    self.assertEqual(len(series.pointConfiguration(1)), 0)

  def test_geometry(self) -> None:
    """An attribute and one of a morph target, said in words."""
    if 'QtQuick3D' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick3D is not installed here')
    from cutienator.QtQuick3D import QQuick3DGeometry
    kinds = QQuick3DGeometry.Attribute
    shape = QQuick3DGeometry()
    shape.addAttribute(kinds.Semantic.NormalSemantic, 12,
                       kinds.ComponentType.F32Type)
    made = shape.attribute(0)
    self.assertIs(made.semantic, kinds.Semantic.NormalSemantic)
    self.assertEqual(made.offset, 12)
    self.assertIs(made.componentType, kinds.ComponentType.F32Type)
    place = kinds.Semantic.PositionSemantic
    shape.addTargetAttribute(1, place, 8)
    shape.addTargetAttribute(2, place, 8, 24)
    self.assertEqual([shape.targetAttribute(x).stride for x in (0, 1)],
                     [0, 24])
    self.assertEqual(shape.targetAttribute(1).targetId, 2)

  def test_matrix_of_a_shader(self) -> None:
    """'setUniformValue' takes what 'QMatrix4x4.normalMatrix' gives, by the
    name of the uniform and by its place. No OpenGL is here: what reaches C++
    is looked at."""
    if 'QtOpenGL' not in Rituals.getInstalledParts():
      raise SkipTest('QtOpenGL is not installed here')
    from cutienator.QtGui import QMatrix4x4
    from cutienator.QtOpenGL import QOpenGLShaderProgram
    asked = []  # type: List[Any]

    class Noting:
      """Stands in the place of the C++ side."""

      def call(self, *args) -> None:
        """Notes what is asked."""
        asked.append(args)

    made = QOpenGLShaderProgram.__new__(QOpenGLShaderProgram)
    object.__setattr__(made, '__ugly_side__', Noting())
    matrix = QMatrix4x4().normalMatrix()
    made.setUniformValue(3, matrix)
    made.setUniformValue('normals', matrix)
    self.assertEqual([one[1] for one in asked], [3, b'normals'])
    for one in asked:
      self.assertIn('QGenericMatrixILi3ELi3EfE', one[0])
