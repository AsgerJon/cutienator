"""
CalledByName is what the tests are built on that call what Qt calls of a
widget Qt made itself, as one QUiLoader gives: a filter takes each event
before the widget does and hands it to the function of the widget by its
name. It has to do and to look as without the filter.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from contextlib import contextmanager
from types import FunctionType
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple

from cutienator.QtCore import QCoreApplication, QEvent, QObject, QPointF
from cutienator.QtWidgets import QApplication, QWidget
from cutienator.occult import Rituals

from tests.handed_on import HandedOn

KIND = QEvent.Type
#  The function each event comes to.
FUNCTIONS = {
    KIND.KeyPress: 'keyPressEvent', KIND.KeyRelease: 'keyReleaseEvent',
    KIND.MouseButtonPress: 'mousePressEvent',
    KIND.MouseButtonRelease: 'mouseReleaseEvent',
    KIND.MouseButtonDblClick: 'mouseDoubleClickEvent',
    KIND.MouseMove: 'mouseMoveEvent', KIND.Wheel: 'wheelEvent',
    KIND.FocusIn: 'focusInEvent', KIND.FocusOut: 'focusOutEvent',
    KIND.Paint: 'paintEvent', KIND.Resize: 'resizeEvent',
    KIND.Move: 'moveEvent', KIND.Show: 'showEvent', KIND.Hide: 'hideEvent',
    KIND.DragEnter: 'dragEnterEvent', KIND.DragMove: 'dragMoveEvent',
    KIND.DragLeave: 'dragLeaveEvent', KIND.Drop: 'dropEvent',
    KIND.TabletPress: 'tabletEvent', KIND.TabletMove: 'tabletEvent',
    KIND.TabletRelease: 'tabletEvent', KIND.Timer: 'timerEvent',
}  # type: Dict[Any, str]
STEPS = List[Tuple[str, Callable[[Any, QWidget], Any]]]


class Handing(QObject):
  """Stands before a widget, and hands its events to its functions."""

  def __init__(self, one: Any, target: QWidget, base: type,
               *names: str) -> None:
    """Takes the events of 'target' for the functions of 'one', as 'base'
    has them."""
    super().__init__()
    self.one, self.target, self.names = one, target, names
    self.base = base
    self.taken = []  # type: List[str]
    target.installEventFilter(self)

  def isStill(self) -> bool:
    """Whether nothing came since the last question; forgets what did."""
    count = len(self.taken)
    del self.taken[:]
    return not count

  def eventFilter(self, watched: QObject, event: QEvent) -> bool:
    """Calls the function itself, and keeps Qt from doing it."""
    if watched is not self.target:
      return False
    name = FUNCTIONS.get(event.type(), '')
    if name in self.names:
      self.taken.append(name)
      getattr(self.base, name)(self.one, event)
      return True
    if 'event' in self.names:
      self.taken.append('event')
      return self.base.event(self.one, event)
    return False


@contextmanager
def asQts(one: Any) -> Iterator[Any]:
  """
  Has the functions of a class of Qt go the way they go for an object Qt
  made: Python asks C++, and C++ asks the object, which here is one of a
  program. For the classes of which Qt hands out no object at all, so that a
  call by the name goes through C++ and comes back to the program.
  """
  one.uglySide.__is_ours__ = False
  try:
    yield one
  finally:
    one.uglySide.__is_ours__ = True


def written(base: type, **answers: Any) -> type:
  """Gives a class of a program built on 'base' that writes the functions
  named and all that 'base' leaves open. Each notes its arguments in 'heard'
  and gives the answer named, or what that gives where it is a function."""

  def write(name: str, answer: Any) -> Callable:
    """Gives the function for a name."""

    def own(self, *args: Any) -> Any:
      """Notes the call, and answers."""
      heard.append((name, args))
      return answer(*args) if isinstance(answer, FunctionType) else answer

    own.__name__ = name
    return own

  heard = []  # type: List[Any]
  missing = type.__getattribute__(base, '__missing_implementations__')
  names = {each.partition('(')[0]: None for each in missing}
  names.update(answers)
  space = {name: write(name, answer) for name, answer in names.items()}
  space.update({'__module__': __name__, 'heard': heard,
                '__qualname__': 'Own%s' % base.__name__})
  return type(base)('Own%s' % base.__name__, (base,), space)


class CalledByName(HandedOn):
  """Gives widgets Qt made, and compares two of them."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application; a cursor that blinks looks otherwise
    each time."""
    super().setUpClass()
    if 'QtUiTools' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtUiTools is not installed')
    from cutienator.QtUiTools import QUiLoader
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.app.setCursorFlashTime(0)
    cls.loader = QUiLoader()

  @classmethod
  def made(cls, name: str, parent: Any = None) -> Any:
    """Gives a widget of a class of Qt that Qt itself makes."""
    one = cls.loader.createWidget(name, parent, 'one')
    if one is None:
      raise unittest.SkipTest('Qt has no %s here' % name)
    return one

  def stepsOf(self, names: Tuple[str, ...]) -> STEPS:
    """Gives a step for each event the functions take."""

    def step(create: Callable[[], QEvent]) -> Callable:
      """Gives what sends one of them."""

      def send(one: Any, target: QWidget) -> bool:
        """Sends it."""
        event = create()
        QCoreApplication.sendEvent(target, event)
        return event.isAccepted()

      return send

    held = []  # type: List[Any]
    events, out = self.events(QPointF(20.0, 15.0), held), []
    for name in names:
      if name == 'paintEvent':
        out.append((name, lambda one, _: one.grab().toImage()))
      elif name != 'event':
        out.extend((name, step(create)) for create in events[name])
    return out

  def assertByName(self, make: Callable[[], Any], names: Tuple[str, ...],
                   look: Callable[[Any], Any],
                   steps: Optional[STEPS] = None,
                   base: Optional[type] = None,
                   ofTarget: Callable[[Any], QWidget] = lambda one: one
                   ) -> Dict[str, Any]:
    """
    Sends the same events to two widgets, the second with a filter that
    calls each function by its name, and asserts that both look the same.

    Parameters
    ----------

    make : Callable[[], Any]
      Gives a widget Qt made, ready.

    names : Tuple[str, ...]
      The functions, each one of 'events' where there are no steps.

    look : Callable[[Any], Any]
      Gives what the widget stands at.

    steps : Optional[STEPS]
      What is done, each with its name and a function that is given the
      widget and the one the events come to. Left out, it is one event for
      each function.

    base : Optional[type]
      The class whose functions are called, where that is not the class of
      the widget.

    ofTarget : Callable[[Any], QWidget]
      Gives the widget the events come to, where that is a part of it.

    Returns
    -------

    Dict[str, Any]
      What the widgets stood at, by the name of the step.
    """
    both = []  # type: List[List[Any]]
    for isByName in (False, True):
      one = make()
      target, said = ofTarget(one), []
      hand = Handing(
          one, target, base or type(one), *names) if isByName else None
      said.append(('at first', None, look(one)))
      for name, step in steps or self.stepsOf(names):
        answer = step(one, target)
        said.append((name, answer, look(one)))
      both.append(said)
      if hand is not None:
        self.assertEqual({*names} - {*hand.taken}, set())
        target.removeEventFilter(hand)
      one.hide()
    for (name, wanted, stood), (_, given, stands) in zip(*both):
      with self.subTest(name=name):
        self.assertEqual(stands, stood)
        self.assertTrue(given == wanted, 'it answers otherwise')
    return {name: stood for name, _, stood in both[0]}
