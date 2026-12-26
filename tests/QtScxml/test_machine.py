"""
TestMachine runs a machine of states written as SCXML: which state it is in,
which events move it, and who is told. By hand: Charon makes no machine, as
each comes from a text.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication
from cutienator.QtCore import QIODevice, QMap, QVariant
from cutienator.QtScxml import QScxmlEvent, QScxmlStateMachine

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

LAMP = b"""<?xml version="1.0"?>
<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0" name="Lamp"
       initial="off" datamodel="null">
  <state id="off"><transition event="press" target="on"/></state>
  <state id="on"><onentry><log label="lamp" expr="'lit'"/></onentry>
    <transition event="press" target="off"/>
    <transition event="break" target="broken"/>
    <state id="dim"/></state>
  <final id="broken"/>
</scxml>"""


class TestMachine(KeptTest, InFolder):
  """QScxmlStateMachine."""

  @classmethod
  def setUpClass(cls) -> None:
    """A machine runs in an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def machine(self) -> QScxmlStateMachine:
    """Reads the lamp from memory."""
    device = QBuffer()
    device.setData(QByteArray(LAMP))
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadOnly))
    one = QScxmlStateMachine.fromData(device, 'lamp.scxml')
    self.assertEqual([each.toString() for each in one.parseErrors()], [])
    return one

  def test_states(self) -> None:
    """From one state to the next, and to the end."""
    one, told, stable = self.machine(), [], []  # type: Any, List, List
    self.assertEqual(one.name(), 'Lamp')
    self.assertEqual(
        [*one.stateNames(False)], ['off', 'on', 'dim', 'broken'])
    self.assertFalse(one.isRunning())
    self.assertFalse(one.isInitialized())
    self.assertFalse(one.isInvoked())
    self.assertNotEqual(one.sessionId(), '')
    link = one.connectToState('on', told.append)
    self.assertTrue(link)
    one.reachedStableState.connect(lambda: stable.append(1))
    ended = []  # type: List[int]
    one.finished.connect(lambda: ended.append(1))
    self.assertTrue(one.init())
    self.assertTrue(one.isInitialized())
    one.start()
    self.until(lambda: one.isActive('off'))
    self.assertTrue(one.isRunning())
    one.submitEvent('press')
    self.until(lambda: one.isActive('on'))
    self.assertIn('dim', [*one.activeStateNames()])
    self.until(lambda: told == [True])
    event = QScxmlEvent()
    event.setName('press')
    one.submitEvent(event)
    self.until(lambda: told == [True, False])
    self.assertTrue(one.isActive('off'))
    one.submitEvent('press', QVariant(5))
    self.until(lambda: one.isActive('on'))
    one.submitEvent('break')
    self.until(lambda: ended)
    self.assertFalse(one.isRunning())
    self.assertGreaterEqual(len(stable), 3)

  def test_events_heard(self) -> None:
    """A function that hears of events by their name."""
    one, heard = self.machine(), []  # type: Any, List[str]
    one.connectToEvent('press', lambda event: heard.append(event.name()))
    one.start()
    self.until(lambda: one.isActive('off'))
    one.submitEvent('press')
    self.until(lambda: one.isActive('on'))
    one.submitEvent('other')
    self.app.processEvents()
    self.assertEqual(heard, ['press'])
    one.stop()
    self.until(lambda: not one.isRunning())

  def test_file(self) -> None:
    """The same from a file, and one that is wrong."""
    self.write('lamp.scxml', LAMP)
    one = QScxmlStateMachine.fromFile('%s/lamp.scxml' % self.folder)
    self.assertEqual(len(one.parseErrors()), 0)
    one.setInitialValues(QMap[str, QVariant]({'a': QVariant(1)}))
    self.assertEqual(one.initialValues()['a'].toInt()[0], 1)
    self.write('bad.scxml', LAMP.replace(b'target="on"', b'target="none"'))
    one = QScxmlStateMachine.fromFile('%s/bad.scxml' % self.folder)
    self.assertGreater(len(one.parseErrors()), 0)
    self.assertIn('none', one.parseErrors()[0].description())
