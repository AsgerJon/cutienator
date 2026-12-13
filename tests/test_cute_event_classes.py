"""
TestCuteEventClasses tests 'EventClasses' against real Qt: the cute class
'findRealClass' gives an event by its type, for the 14 types that went
into 'EventClasses.CLASSES' on 2026-12-12 (finding 34): each made here
and asked for as a 'QEvent', and those Qt makes and hands to a function
'event' of a class of the program, on a QWindow and a QGraphicsWidget.
'NativeGesture' is checked through the table alone: only a platform
makes one. A check standing on a ritual not built here yet is skipped,
naming the ritual.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  What 'Rituals' says when a ritual is not built here yet, as opposed to
#  one the compiler refused, one no sigil file lists, or a stub.
_NOT_BUILT = (
  'is not offered by',
  'which is not installed here',
  'was not built here',
  "between Qt's own '#if' lines",
)

#  The types that went into 'EventClasses.CLASSES' on 2026-12-12, with
#  the part and the class of each.
_NEW_TYPES = (
  ('WindowStateChange', 'QtGui', 'QWindowStateChangeEvent'),
  ('NativeGesture', 'QtGui', 'QNativeGestureEvent'),
  ('Scroll', 'QtGui', 'QScrollEvent'),
  ('ScrollPrepare', 'QtGui', 'QScrollPrepareEvent'),
  ('OrientationChange', 'QtGui', 'QScreenOrientationChangeEvent'),
  ('PlatformSurface', 'QtGui', 'QPlatformSurfaceEvent'),
  ('ApplicationStateChange', 'QtGui', 'QApplicationStateChangeEvent'),
  ('ChildWindowAdded', 'QtGui', 'QChildWindowEvent'),
  ('ChildWindowRemoved', 'QtGui', 'QChildWindowEvent'),
  ('IconDrag', 'QtGui', 'QIconDragEvent'),
  ('ToolBarChange', 'QtGui', 'QToolBarChangeEvent'),
  ('QueryWhatsThis', 'QtGui', 'QHelpEvent'),
  ('GraphicsSceneMove', 'QtWidgets', 'QGraphicsSceneMoveEvent'),
  ('GraphicsSceneResize', 'QtWidgets', 'QGraphicsSceneResizeEvent'),
)


def _makeApp() -> Any:
  """Gives the application of the tests, made once: a QApplication, which
  a QGraphicsWidget wants, where none was made before."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _events() -> List[Tuple[str, Callable]]:
  """Gives, for each type 'EventClasses.CLASSES' took on 2026-12-12 but
  'NativeGesture', a function making an event of it."""
  from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
  from cutienator.QtGui import (
    QApplicationStateChangeEvent, QChildWindowEvent, QHelpEvent,
    QIconDragEvent, QPlatformSurfaceEvent, QScreenOrientationChangeEvent,
    QScrollEvent, QScrollPrepareEvent, QToolBarChangeEvent,
    QWindowStateChangeEvent)
  from cutienator.QtWidgets import (
    QGraphicsSceneMoveEvent, QGraphicsSceneResizeEvent)
  started = QScrollEvent.ScrollState.ScrollStarted
  surface = QPlatformSurfaceEvent.SurfaceEventType.SurfaceCreated
  return [
    ('WindowStateChange',
     lambda: QWindowStateChangeEvent(Qt.WindowState.WindowNoState)),
    ('QueryWhatsThis',
     lambda: QHelpEvent(
         QEvent.Type.QueryWhatsThis, QPoint(1, 2), QPoint(3, 4))),
    ('Scroll',
     lambda: QScrollEvent(QPointF(0, 0), QPointF(0, 0), started)),
    ('ScrollPrepare', lambda: QScrollPrepareEvent(QPointF(1, 1))),
    ('OrientationChange',
     lambda: QScreenOrientationChangeEvent(
         None, Qt.ScreenOrientation.PortraitOrientation)),
    ('PlatformSurface', lambda: QPlatformSurfaceEvent(surface)),
    ('ApplicationStateChange',
     lambda: QApplicationStateChangeEvent(
         Qt.ApplicationState.ApplicationActive)),
    ('ChildWindowAdded',
     lambda: QChildWindowEvent(QEvent.Type.ChildWindowAdded, None)),
    ('ChildWindowRemoved',
     lambda: QChildWindowEvent(QEvent.Type.ChildWindowRemoved, None)),
    ('IconDrag', lambda: QIconDragEvent()),
    ('ToolBarChange', lambda: QToolBarChangeEvent(True)),
    ('GraphicsSceneMove', lambda: QGraphicsSceneMoveEvent()),
    ('GraphicsSceneResize', lambda: QGraphicsSceneResizeEvent()),
  ]


class TestCuteEventClasses(BaseTest):
  """The types 'EventClasses.CLASSES' took on 2026-12-12."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, a QApplication where none was made before."""
    cls.app = _makeApp()

  def _orSkip(self, call: Callable) -> Any:
    """
    Gives what 'call' gives, or skips the test where it stands on a ritual
    the target files here do not have yet, naming the ritual; any other
    NotImplementedError fails the test: a stub's, one of a ritual no
    sigil file lists, or one 'summon' left out of its target file.
    """
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      found = re.search(r"'(ritual_\w+)'", said)
      if found is None:
        raise
      if not any(words in said for words in _NOT_BUILT):
        raise
      self.skipTest('needs the ritual %s of the next four horsemen run: %s'
                    % (found.group(1), said[:160]))

  def test_the_table_of_the_new_types(self) -> None:
    """Each type taken on 2026-12-12 gives its part and class, by its
    number, 'NativeGesture' as well, which only a platform makes."""
    from cutienator.QtCore import QEvent
    from cutienator.cute import EventClasses
    table = EventClasses._getTable()
    for typeName, part, className in _NEW_TYPES:
      with self.subTest(type=typeName):
        number = getattr(QEvent.Type, typeName).value
        self.assertEqual(table[number], (part, className))
        self.assertIn(typeName, EventClasses.CLASSES[part][className])

  def test_events_made_here(self) -> None:
    """An event of each type made here, asked for as a 'QEvent', is of
    the cute class it was made of."""
    from cutienator.QtCore import QEvent
    from cutienator.cute import EventClasses
    made = _events()
    self.assertEqual(
        {name for name, _ in made},
        {name for name, _, _ in _NEW_TYPES} - {'NativeGesture'})
    for typeName, make in made:
      with self.subTest(type=typeName):
        event = self._orSkip(make)
        self.assertEqual(event.type(), getattr(QEvent.Type, typeName))
        address = event.uglySide.getAddress()
        self.assertIs(
            self._orSkip(
                lambda: EventClasses.findRealClass(QEvent, address)),
            type(event))

  def test_an_event_of_another_type_stays(self) -> None:
    """An event of a type 'CLASSES' does not name stays of the class
    asked for."""
    from cutienator.QtCore import QEvent
    from cutienator.cute import EventClasses
    event = self._orSkip(lambda: QEvent(QEvent.Type.LayoutRequest))
    address = event.uglySide.getAddress()
    self.assertIs(EventClasses.findRealClass(QEvent, address), QEvent)

  def test_events_qt_hands_over(self) -> None:
    """The events Qt makes and hands to 'event' of a class of the program
    come as their own cute class, and read as it: the surface made and
    about to go and the child windows of a QWindow, and the moves and
    resizes of a QGraphicsWidget. On the offscreen platform the state of
    the window, too, which it changes at once. Run in a process of its
    own where the application here is no QApplication."""
    from cutienator.QtWidgets import QApplication
    if not isinstance(self.app, QApplication):
      self._inAProcessOfItsOwn('test_events_qt_hands_over')
      return
    from cutienator.QtCore import QEvent, QPointF, QSizeF
    from cutienator.QtGui import (
      QChildWindowEvent, QGuiApplication, QPlatformSurfaceEvent,
      QWindow, QWindowStateChangeEvent)
    from cutienator.QtWidgets import (
      QGraphicsScene, QGraphicsSceneMoveEvent, QGraphicsSceneResizeEvent,
      QGraphicsWidget)
    seen = []  # type: List[Tuple[Any, type, Any]]

    def note(event: QEvent) -> None:
      """Notes an event of a type looked for, its class and a reading
      only its class offers."""
      kind = event.type()
      if kind == QEvent.Type.PlatformSurface:
        seen.append((kind, type(event), event.surfaceEventType()))
      elif kind in (QEvent.Type.ChildWindowAdded,
                    QEvent.Type.ChildWindowRemoved):
        seen.append((kind, type(event), type(event.child())))
      elif kind == QEvent.Type.WindowStateChange:
        seen.append((kind, type(event), event.oldState()))
      elif kind == QEvent.Type.GraphicsSceneMove:
        seen.append((kind, type(event), event.newPos().x()))
      elif kind == QEvent.Type.GraphicsSceneResize:
        seen.append((kind, type(event), event.newSize().width()))

    class Window(QWindow):
      """A window noting the events Qt hands it."""

      def event(self, event: QEvent) -> bool:
        """Notes the event, and has Qt handle it."""
        note(event)
        return super().event(event)

    class Widget(QGraphicsWidget):
      """A graphics widget noting the events Qt hands it."""

      def event(self, event: QEvent) -> bool:
        """Notes the event, and has Qt handle it."""
        note(event)
        return super().event(event)

    window = self._orSkip(Window)
    window.create()
    child = QWindow()
    child.setParent(window)
    child.setParent(None)
    offscreen = QGuiApplication.platformName() == 'offscreen'
    if offscreen:
      window.showMaximized()
      QApplication.processEvents()
    window.destroy()
    scene = QGraphicsScene()
    widget = Widget()
    scene.addItem(widget)
    widget.setPos(QPointF(5, 5))
    widget.resize(QSizeF(30, 40))
    QApplication.processEvents()
    surface = QPlatformSurfaceEvent.SurfaceEventType
    wanted = [
      (QEvent.Type.PlatformSurface, QPlatformSurfaceEvent,
       surface.SurfaceCreated),
      (QEvent.Type.ChildWindowAdded, QChildWindowEvent, QWindow),
      (QEvent.Type.ChildWindowRemoved, QChildWindowEvent, QWindow),
      (QEvent.Type.PlatformSurface, QPlatformSurfaceEvent,
       surface.SurfaceAboutToBeDestroyed),
      (QEvent.Type.GraphicsSceneMove, QGraphicsSceneMoveEvent, 5.0),
      (QEvent.Type.GraphicsSceneResize, QGraphicsSceneResizeEvent, 30.0),
    ]
    for one in wanted:
      with self.subTest(event=one[0]):
        self.assertIn(one, seen)
    if offscreen:
      from cutienator.QtCore import Qt
      self.assertIn(
          (QEvent.Type.WindowStateChange, QWindowStateChangeEvent,
           Qt.WindowState.WindowNoState), seen)

  def _inAProcessOfItsOwn(self, testName: str) -> None:
    """Runs one test of this class in a process of its own, whose first
    application is a QApplication, and passes where it passes there."""
    import cutienator
    found = os.path.dirname(os.path.dirname(os.path.abspath(
        cutienator.__file__)))
    paths = [found] + [
        os.path.abspath(each)
        for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
        if each]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    #  The folder this module is found in by its name, as 'tests' for
    #  'test_cute_event_classes', or the repository for
    #  'tests.test_cute_event_classes'.
    folder = os.path.dirname(os.path.abspath(__file__))
    for _ in range(__name__.count('.')):
      folder = os.path.dirname(folder)
    name = '%s.%s.%s' % (__name__, type(self).__name__, testName)
    done = subprocess.run(
        [sys.executable, '-B', '-m', 'unittest', '-v', name],
        cwd=folder, env=env, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, universal_newlines=True, timeout=600)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    self.assertIn('\nOK', done.stdout)
    if 'skipped' in done.stdout:
      self.skipTest('the process of its own skipped: %s' % (
          done.stdout.strip().splitlines()[-1]))
