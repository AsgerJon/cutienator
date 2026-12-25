"""
TestWithoutASound has the engine 'mock' of Qt speak, which says nothing
aloud. By hand: Charon leaves what works on the machine to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import unittest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEventLoop, QTimer
from cutienator.QtTextToSpeech import QTextToSpeech

STATE = QTextToSpeech.State


class TestWithoutASound(BaseTest):
  """QTextToSpeech."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine is a plugin, which an application finds."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    if 'mock' not in [*QTextToSpeech.availableEngines()]:
      raise unittest.SkipTest("this Qt has no engine 'mock'")

  def setUp(self) -> None:
    """One that is ready."""
    self.one = QTextToSpeech('mock')
    self.assertEqual(self.one.engine(), 'mock')
    self.assertEqual(self.one.state(), STATE.Ready)

  def test_what_is_set(self) -> None:
    """Fast, high and loud, each from -1 or 0 to 1."""
    for name in ('rate', 'pitch', 'volume'):
      with self.subTest(name=name):
        told = []
        getattr(self.one, name + 'Changed').connect(told.append)
        getattr(self.one, 'set%s' % name.capitalize())(.25)
        self.assertEqual(getattr(self.one, name)(), .25)
        self.assertEqual(told, [.25])

  def test_languages_and_voices(self) -> None:
    """Each language has voices of its own."""
    languages = [*self.one.availableLocales()]
    self.assertTrue(languages)
    for each in languages:
      self.one.setLocale(each)
      self.assertEqual(self.one.locale(), each)
      voices = [*self.one.availableVoices()]
      self.assertTrue(voices)
      self.one.setVoice(voices[-1])
      self.assertEqual(self.one.voice(), voices[-1])
      self.assertEqual(voices[-1].locale(), each)
    self.assertGreaterEqual(len(self.one.allVoices(None)), len(languages))

  def test_said(self) -> None:
    """It speaks until it is ready, or stopped, or held."""
    states, loop = [], QEventLoop()

    def note(state: QTextToSpeech.State) -> None:
      """Notes each state; the last one is 'Ready'."""
      states.append(state)
      if state == STATE.Ready:
        loop.quit()

    self.one.stateChanged.connect(note)
    QTimer.singleShot(30000, loop.quit)
    self.one.say('one two')
    self.assertEqual(self.one.state(), STATE.Speaking)
    loop.exec()
    self.assertEqual(states, [STATE.Speaking, STATE.Ready])
    self.one.say('one two three four')
    self.one.stop(QTextToSpeech.BoundaryHint.Immediate)
    self.assertEqual(self.one.state(), STATE.Ready)
    self.assertEqual(self.one.errorReason(),
                     QTextToSpeech.ErrorReason.NoError)

  def test_no_such_engine(self) -> None:
    """It says so, and speaks not."""
    one = QTextToSpeech('hay')
    self.assertEqual(one.state(), STATE.Error)
    self.assertNotEqual(one.errorString(), '')
