"""
TestWhatADisconnectEnds tests that a 'disconnect' that names less than one
connection ends what the program connected, and nothing of Qt's own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QMetaMethod  # NOQA
from cutienator.QtCore import QMetaObject, QObject, QTimer  # NOQA
from cutienator.QtCore import QStringListModel  # NOQA
from cutienator.QtGui import QTextDocument  # NOQA
from cutienator.QtWidgets import QApplication, QListView, QTextEdit  # NOQA

NAMED = '2objectNameChanged(QString)'
GONE = '2destroyed(QObject*)'


class Host(QObject):
  """Hears of names."""

  def __init__(self) -> None:
    """It has heard none."""
    super().__init__()
    self.heard = []

  def hears(self, name: str) -> None:
    """Called by a signal."""
    self.heard.append(name)


class TestWhatADisconnectEnds(BaseTest):
  """The ledger's P298."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _goes(one: Any) -> None:
    """Qt removes it."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _method(one: QObject, name: str) -> QMetaMethod:
    """A method of an object by its name."""
    meta = one.metaObject()
    return meta.method(meta.indexOfMethod(name))

  def _cuts(self, sender: QObject, receiver: QObject) -> tuple:
    """Each way to cut the one from the other, or its end from everybody."""
    gone = self._method(sender, 'destroyed(QObject*)')
    none = QMetaMethod()
    return (
        lambda: sender.disconnect(receiver),
        lambda: sender.disconnect(None, receiver),
        lambda: sender.disconnect(GONE),
        lambda: sender.disconnect('2destroyed()'),
        lambda: sender.disconnect(GONE, receiver),
        lambda: QObject.disconnect(sender, None, receiver, None),
        lambda: QObject.disconnect(sender, GONE, None, None),
        lambda: QObject.disconnect(sender, none, None, none),
        lambda: QObject.disconnect(sender, none, receiver, none),
        lambda: QObject.disconnect(sender, gone, None, none),
        lambda: QMetaObject.disconnect(sender, -1, None, -1),
        lambda: QMetaObject.disconnect(sender, 0, None, -1),
        lambda: QMetaObject.disconnect(sender, -1, receiver, -1),
        lambda: QMetaObject.disconnectOne(sender, 0, receiver, -1))

  def test_a_model_and_its_view(self) -> None:
    """The view hears of the end of the model."""
    for number in range(14):
      with self.subTest(number=number):
        model, view = QStringListModel(['a', 'b', 'c']), QListView()
        view.setModel(model)
        view.show()
        self.assertFalse(self._cuts(model, view)[number]())
        view.setCurrentIndex(model.index(2, 0))
        model.removeRows(1, 2)
        self.assertEqual(view.currentIndex().row(), 0)
        self._goes(model)
        self.assertFalse(view.grab().isNull())
        self._goes(view)

  def test_a_text_and_its_editor(self) -> None:
    """So does the editor of a document that goes."""
    for number in range(14):
      with self.subTest(number=number):
        text, edit = QTextDocument('abc'), QTextEdit()
        edit.setDocument(text)
        edit.show()
        for inner in (edit, *edit.findChildren(QObject)):
          self._cuts(text, inner)[number]()
        self._goes(text)
        self.assertFalse(edit.grab().isNull())
        self._goes(edit)

  def test_a_sound_and_its_engine(self) -> None:
    """So does what cutienator itself has watch an object."""
    if 'QtSpatialAudio' not in Rituals.getInstalledParts():
      self.skipTest('QtSpatialAudio is not here')
    from cutienator.QtSpatialAudio import QAmbientSound, QAudioEngine
    for number in range(14):
      with self.subTest(number=number):
        engine = QAudioEngine()
        sound = QAmbientSound(engine)
        self._cuts(sound, engine)[number]()
        self._goes(sound)
        self._goes(engine)

  def test_by_the_receiver(self) -> None:
    """Functions of it and slots of it, of this signal or of any."""
    for signal in (None, NAMED):
      one, host, other = QObject(), Host(), Host()
      timer = QTimer()
      seen = []
      one.objectNameChanged.connect(host.hears)
      one.objectNameChanged.connect(other.hears)
      one.objectNameChanged.connect(seen.append)
      QObject.connect(one, NAMED, timer, '1start()')
      one.setObjectName('a')
      self.assertTrue(timer.isActive())
      timer.stop()
      self.assertTrue(one.disconnect(signal, host))
      self.assertFalse(one.disconnect(signal, host))
      self.assertTrue(one.disconnect(signal, timer))
      self.assertFalse(one.disconnect(signal, timer))
      one.setObjectName('b')
      self.assertFalse(timer.isActive())
      self.assertEqual((host.heard, other.heard, seen),
                       (['a'], ['a', 'b'], ['a', 'b']))

  def test_by_the_signal(self) -> None:
    """All of this one, by any of its names, and none of another."""
    for cut in (lambda one: one.disconnect(GONE),
                lambda one: one.disconnect('2destroyed()'),
                lambda one: QMetaObject.disconnect(one, 0, None, -1),
                lambda one: QObject.disconnect(
                    one, self._method(one, 'destroyed(QObject*)'), None,
                    QMetaMethod())):
      one, host, timers = QObject(), Host(), [QTimer(), QTimer()]
      one.objectNameChanged.connect(host.hears)
      QObject.connect(one, GONE, timers[0], '1start()')
      QObject.connect(one, '2destroyed()', timers[1], '1start()')
      self.assertTrue(cut(one))
      self.assertFalse(cut(one))
      one.setObjectName('a')
      self.assertEqual(host.heard, ['a'])
      self._goes(one)
      self.assertFalse(any(timer.isActive() for timer in timers))

  def test_by_the_slot(self) -> None:
    """The slot of a receiver, of any signal; and one connection whole."""
    one, timer, host = QTimer(), QTimer(), Host()
    timer.setObjectName('t')
    for _ in range(2):
      QObject.connect(one, '2timeout()', timer, '1start()')
      QObject.connect(one, NAMED, timer, '1stop()')
      one.objectNameChanged.connect(host.hears)
      timer.start()
      self.assertTrue(one.disconnect(timer, '1stop()'))
      self.assertFalse(one.disconnect(timer, '1stop()'))
      one.setObjectName(one.objectName() + 'a')
      self.assertTrue(timer.isActive())
      self.assertTrue(one.disconnect('2timeout()', timer, '1start()'))
      self.assertFalse(one.disconnect('2timeout()', timer, '1start()'))
      self.assertTrue(one.disconnect(host))
    self.assertEqual(host.heard, ['a', 'aa'])

  def test_one_alone(self) -> None:
    """'disconnectOne' ends the first that fits."""
    one, first, second = QTimer(), QTimer(), QTimer()
    number = one.metaObject().indexOfMethod(NAMED[1:])
    for timer in (first, second):
      QObject.connect(one, NAMED, timer, '1start()')
    self.assertTrue(QMetaObject.disconnectOne(one, number, None, -1))
    one.setObjectName('a')
    self.assertEqual([first.isActive(), second.isActive()], [False, True])
    self.assertTrue(QMetaObject.disconnectOne(one, number, None, -1))
    self.assertFalse(QMetaObject.disconnectOne(one, number, None, -1))

  def test_what_is_not_there(self) -> None:
    """Qt says no, and ends nothing."""
    one, host, timer = QObject(), Host(), QTimer()
    one.objectNameChanged.connect(host.hears)
    for cut in (lambda: one.disconnect('2nothing()'),
                lambda: one.disconnect('objectNameChanged(QString)'),
                lambda: one.disconnect(NAMED, None, '1start()'),
                lambda: one.disconnect(timer, '1nothing()'),
                lambda: QObject.disconnect(
                    one, self._method(one, 'deleteLater()'), None,
                    QMetaMethod()),
                lambda: QMetaObject.disconnect(one, 5000, None, -1),
                lambda: QObject.disconnect(None, None, None, None)):
      self.assertFalse(cut())
    one.setObjectName('a')
    self.assertEqual(host.heard, ['a'])

  def test_the_object_is_told(self) -> None:
    """Of each connection that ended, with its signal."""
    told = []

    class Own(QObject):
      """Notes what 'disconnectNotify' is told."""

      def disconnectNotify(self, signal: QMetaMethod) -> None:
        """Called as connections end."""
        told.append(signal.name().data() if signal.isValid() else None)

    one, host = Own(), Host()
    for cut in (lambda: one.disconnect(NAMED), lambda: one.disconnect(),
                lambda: one.disconnect(host)):
      told.clear()
      for _ in range(2):
        one.objectNameChanged.connect(host.hears)
      self.assertTrue(cut())
      self.assertFalse(cut())
      self.assertEqual(told, [b'objectNameChanged'] * 2)


if __name__ == '__main__':
  unittest.main()
