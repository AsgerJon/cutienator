"""
TestLedgerP344SmallEnds checks small ends found while the tests of the class
files were written by hand: the native event of three widgets of QtHelp
(P344), the place 'cursorToX' takes (P349), the aspects of Qt 3D by their
names (P358), a formatter that knows no range yet (P359), an object Qt needs
while an exception waits (P362), and the events of a state machine, which
stay the program's own (P363).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import subprocess
import sys
from typing import Any, List

from cutienator.QtCore import QByteArray
from cutienator.occult import Rituals

from worktoy.work_test import BaseTest

#  An engine, and an aspect by its name, before a class of its package.
ASPECTS = """
from cutienator.QtGui import QGuiApplication
from cutienator.Qt3DCore import QAspectEngine
app = QGuiApplication([])
engine = QAspectEngine()
for name in ('input', 'logic', 'animation'):
  engine.registerAspect(name)
  print(name, type(engine.aspect(name)).__name__)
"""


class TestLedgerP344SmallEnds(BaseTest):
  """TestLedgerP344SmallEnds checks each of them once."""

  def _need(self, *partNames: str) -> None:
    """Skips a test whose package of Qt is not installed here."""
    for partName in partNames:
      if partName not in Rituals.getInstalledParts():
        self.skipTest('%s is not installed here' % partName)

  def _makeApp(self) -> None:
    """Makes the application, one with widgets where there are any, as the
    tests come in any order."""
    if 'QtWidgets' in Rituals.getInstalledParts():
      from cutienator.QtWidgets import QApplication as Application
    else:
      from cutienator.QtGui import QGuiApplication as Application
    self.app = Application.instance() or Application([])

  def test_native_event_of_help_widgets(self) -> None:
    """Each takes the function of a program, and Qt calls it."""
    self._need('QtHelp', 'QtWidgets')
    from cutienator import QtHelp
    from cutienator.QtWidgets import QWidget
    self._makeApp()
    ritual = 'ritual_ZN7QWidget11nativeEventERK10QByteArrayPvPx'
    #  QHelpSearchResultWidget has it too; only its search engine makes one.
    for name in ('QHelpSearchQueryWidget', 'QHelpFilterSettingsWidget'):
      with self.subTest(name=name):
        told = []

        class Own(getattr(QtHelp, name)):
          """Hears what the system sends."""

          def nativeEvent(self, kind: QByteArray, message: int) -> object:
            """Notes the kind."""
            told.append(bytes(kind))
            return super().nativeEvent(kind, message)

        one, result, word = Own(), ctypes.c_longlong(), QByteArray(b'word')
        self.assertFalse(Rituals.callFrom(
            'QtWidgets', ritual, one.uglySide.getAddress(),
            QWidget._valueOf(word), None, ctypes.addressof(result)))
        self.assertEqual(told, [b'word'])

  def test_place_of_a_cursor(self) -> None:
    """A place between the letters of one sign goes on to its end, and is
    given back in the number it was read from."""
    self._need('QtGui')
    from cutienator.QtGui import QTextLayout, QTextLine
    self._makeApp()
    #  An 'e' with an accent of its own behind it: one sign, two letters.
    layout = QTextLayout('ae\u0301b')
    layout.beginLayout()
    line = layout.createLine()
    layout.endLayout()
    for asked, taken in ((0, 0), (1, 1), (2, 3), (3, 3), (9, 4)):
      with self.subTest(asked=asked):
        place = ctypes.c_int(asked)
        x = line.cursorToX(place)
        self.assertEqual(place.value, taken)
        self.assertEqual(x, line.cursorToX(taken))
        self.assertEqual(
            line.cursorToX(ctypes.c_int(asked), QTextLine.Edge.Leading), x)

  def test_aspects_by_name(self) -> None:
    """An engine knows the aspects of packages the program has not used."""
    self._need('Qt3DCore', 'Qt3DInput', 'Qt3DLogic', 'Qt3DAnimation')
    done = subprocess.run(
        [sys.executable, '-B', '-c', ASPECTS], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=60)
    self.assertEqual(
        (done.returncode, done.stdout.decode().split()),
        (0, ['input', 'QInputAspect', 'logic', 'QLogicAspect', 'animation',
             'QAnimationAspect']), done.stderr.decode()[-400:])

  def test_formatter_without_a_range(self) -> None:
    """The lines of an axis are worked out once its range is known; before,
    C++ makes a list of no size and ends."""
    for partName in ('QtDataVisualization', 'QtGraphs'):
      if partName not in Rituals.getInstalledParts():
        continue
      self._makeApp()
      package = __import__('cutienator.' + partName, fromlist=['QObject'])
      with self.subTest(partName=partName):
        axis = package.QValue3DAxis()
        one = package.QLogValue3DAxisFormatter()
        with self.assertRaises(RuntimeError):
          one.recalculate()
        axis.setRange(1., 100.)
        axis.setFormatter(one)
        with self.assertRaises(RuntimeError):
          one.recalculate()
        self.assertEqual(len([*axis.labels()]), 3)
        one.recalculate()
        self.assertEqual(len([*axis.labels()]), 3)

  def test_an_object_qt_needs(self) -> None:
    """An abstract method that gives an object is asked while an exception
    waits, as Qt has none of its own to run and reads what it is given:
    'QLayout::indexOf' asks 'itemAt(i)->widget()' of one after the other. The
    first exception is the one raised, and any other function is not asked
    meanwhile."""
    self._need('QtWidgets')
    from cutienator.QtCore import QSize
    from cutienator.QtWidgets import QLayout, QLayoutItem, QSpacerItem
    from cutienator.QtWidgets import QWidget
    self._makeApp()
    asked = []  # type: List[Any]

    class Gap(QSpacerItem):
      """Raises as Qt asks which widget it is."""

      def widget(self) -> Any:
        """Raises."""
        asked.append('widget')
        raise KeyError('of the item')

    class Row(QLayout):
      """Has two of them."""

      def __init__(self) -> None:
        """They are its own."""
        super().__init__()
        self.gaps = [Gap(1, 1), Gap(1, 1)]

      def addItem(self, item: QLayoutItem) -> None:
        """Takes no more."""

      def count(self) -> int:
        """How many."""
        asked.append('count')
        return 2

      def itemAt(self, index: int) -> Any:
        """One of them; it calls Qt on the way, and that goes well."""
        asked.append(index)
        self.assertion = self.gaps[0].sizeHint().width()
        return self.gaps[index]

      def takeAt(self, index: int) -> Any:
        """Gives none away."""

      def sizeHint(self) -> QSize:
        """What it wants."""
        return QSize(1, 1)

    row, page = Row(), QWidget()
    for _ in range(2):
      del asked[:]
      with self.assertRaisesRegex(KeyError, 'of the item'):
        QLayout.indexOf(row, page)
      self.assertEqual(asked, ['count', 0, 'widget', 1])
    self.assertEqual(row.assertion, 1)
    #  Nothing is left waiting.
    self.assertFalse(Rituals.hasKeptException())
    self.assertEqual(QLayout.indexOf(row, row.gaps[1]), 1)

  def test_event_a_service_is_given(self) -> None:
    """Qt hands a service of a program an event for good: it is the
    program's, and goes with its Python object."""
    self._need('QtScxml')
    from cutienator.QtScxml import QScxmlEvent, QScxmlInvokableService
    from cutienator.QtScxml import QScxmlStateMachine
    from cutienator.QtCore import QBuffer, QIODevice
    self._makeApp()
    data = QBuffer()
    data.setData(QByteArray(
        b'<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0">'
        b'<state id="a"/></scxml>'))
    data.open(QIODevice.OpenModeFlag.ReadOnly)
    machine, kept = QScxmlStateMachine.fromData(data, 'one.scxml'), []

    class Service(QScxmlInvokableService):
      """Keeps what it is given."""

      def start(self) -> bool:
        """It has nothing to begin."""
        return True

      def id(self) -> str:
        """What it is called by."""
        return 'mine'

      def name(self) -> str:
        """What it is called."""
        return 'Mine'

      def postEvent(self, event: QScxmlEvent) -> None:
        """Keeps it."""
        kept.append(event)

    service, event = Service(machine, None), QScxmlEvent()
    event.setName('hello')
    given = Rituals.callFrom(
        'QtScxml', 'ritual_ZN11QScxmlEventC1ERKS_',
        QScxmlEvent._valueOf(event))
    Rituals.callFrom(
        'QtScxml',
        'ritual_ZN22QScxmlInvokableService9postEventEP11QScxmlEvent',
        service.uglySide.getAddress(), given)
    self.assertEqual([one.name() for one in kept], ['hello'])
    self.assertEqual(kept[0].uglySide.getAddress(), given)
    self.assertTrue(kept[0].uglySide.isOwned())
    #  The machine takes a copy: the event may be read and sent again.
    machine.start()
    for _ in range(3):
      machine.submitEvent(event)
      self.app.processEvents()
      self.assertEqual(event.name(), 'hello')
      self.assertTrue(event.uglySide.isOwned())
