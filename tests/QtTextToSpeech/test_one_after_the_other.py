"""
TestOneAfterTheOther has the engine 'mock' of Qt, which says nothing aloud,
speak what waits in its line, be held and go on; and a program write what
finds an engine. By hand: Charon leaves what works on the machine to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from copy import copy
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QDataStream
from cutienator.QtCore import QDebug, QIODevice, QLocale, QMap, QObject
from cutienator.QtCore import QString, QVariant

from tests.kept_test import KeptTest

if 'QtTextToSpeech' not in Rituals.getInstalledParts():
  raise SkipTest('QtTextToSpeech is not installed here')

from cutienator.QtTextToSpeech import QTextToSpeech  # noqa: E402
from cutienator.QtTextToSpeech import QTextToSpeechPlugin  # noqa: E402
from cutienator.QtTextToSpeech import QVoice  # noqa: E402

STATE, HINT = QTextToSpeech.State, QTextToSpeech.BoundaryHint
CAN = QTextToSpeech.Capability


class TestOneAfterTheOther(KeptTest):
  """QTextToSpeech, QVoice and QTextToSpeechPlugin."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine is a plugin, which an application finds."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def speaker(self) -> QTextToSpeech:
    """Gives one that is ready, and says each word quickly."""
    if 'mock' not in [*QTextToSpeech.availableEngines()]:
      raise SkipTest("this Qt has no engine 'mock'")
    one = QTextToSpeech('mock')
    one.setRate(1.)
    self.assertEqual(one.state(), STATE.Ready)
    return one

  def test_able(self) -> None:
    """What the engine can do."""
    able = self.speaker().engineCapabilities()
    for each in (CAN.Speak, CAN.PauseResume, CAN.WordByWordProgress,
                 CAN.Synthesize):
      self.assertTrue(able & each)

  def test_in_line(self) -> None:
    """Each text waits for the one before it, and has a number."""
    one, begun, words = self.speaker(), [], []
    one.aboutToSynthesize.connect(begun.append)
    one.sayingWord.connect(lambda *args: words.append(args))
    self.assertEqual(one.enqueue('needle hay'), 0)
    self.assertEqual(one.state(), STATE.Speaking)
    self.assertEqual(one.enqueue('straw'), 1)
    #  Nothing to say is no text.
    self.assertEqual(one.enqueue(''), -1)
    self.assertEqual(begun, [0])
    self.until(lambda: len(words) == 3)
    self.until(lambda: one.state() == STATE.Ready)
    #  Qt tells of the next one before it has counted on: C++ hears the
    #  same.
    self.assertEqual(begun, [0, 0])
    self.assertEqual(words, [
        ('needle', 0, 0, 6), ('hay', 0, 7, 3), ('straw', 1, 0, 5)])

  def test_held(self) -> None:
    """It is held after a word, and goes on with the next."""
    one, states, words = self.speaker(), [], []
    one.stateChanged.connect(states.append)
    one.sayingWord.connect(lambda word, *_: words.append(word))
    #  Nothing is said yet: there is nothing to hold.
    one.pause()
    self.assertEqual(one.state(), STATE.Ready)
    one.say('needle hay straw')
    one.pause(HINT.Word)
    self.until(lambda: one.state() == STATE.Paused)
    self.assertEqual(words, ['needle'])
    one.resume()
    self.assertEqual(one.state(), STATE.Speaking)
    self.until(lambda: one.state() == STATE.Ready)
    self.assertEqual(words, ['needle', 'hay', 'straw'])
    self.assertEqual(states, [
        STATE.Speaking, STATE.Paused, STATE.Speaking, STATE.Ready])

  def test_voice(self) -> None:
    """A voice is copied, written and read again."""
    one, told = self.speaker(), []
    british = QLocale(QLocale.Language.English,
                      QLocale.Country.UnitedKingdom)
    one.setLocale(british)
    first, second = one.availableVoices()
    self.assertEqual((first.name(), second.name()), ('Bob', 'Anne'))
    self.assertEqual(second.language(), QLocale.Language.English)
    self.assertEqual(QVoice().language(), QLocale().language())
    one.voiceChanged.connect(lambda each: told.append(each.name()))
    one.setVoice(second)
    self.assertEqual(told, ['Anne'])
    one.voiceChanged.emit(first)
    self.assertEqual(told, ['Anne', 'Bob'])
    self.assertEqual(one.voice(), second)
    said = []
    for write in (lambda stream: stream << second, second.__rlshift__):
      data = QByteArray()
      stream = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
      self.assertIs(write(stream), stream)
      said.append(bytes(data))
      back = QVoice()
      QDataStream(data) >> back
      self.assertEqual(back, second)
      self.assertNotEqual(back, first)
      self.assertEqual((back.name(), back.age(), back.gender()),
                       ('Anne', second.age(), second.gender()))
    self.assertEqual(said[0], said[1])
    text = QByteArray()
    debug = QDebug(text)
    second.__rlshift__(debug)
    del debug
    wanted = 'gender: %s, age: %s; data: ' % (
        QVoice.genderName(second.gender()), QVoice.ageName(second.age()))
    self.assertTrue(bytes(text).startswith(b'QVoice(name: Anne, locale: '))
    self.assertIn(wanted.encode(), bytes(text))

  def test_plugin(self) -> None:
    """What finds an engine: Qt's own finds none, and says nothing."""

    class Own(QTextToSpeechPlugin):
      """Notes what it is asked for, and hands it on."""

      def createTextToSpeechEngine(self, given: Any, parent: Any,
                                   error: Any) -> Any:
        """Notes it."""
        notes.append((given['voice'].value(), parent, error))
        return super().createTextToSpeechEngine(given, parent, error)

    notes = []  # type: List[Any]
    given, above, text = QMap[str, QVariant](), QObject(), QString('hay')
    given.insert('voice', QVariant('needle'))
    self.assertIsNone(Own().createTextToSpeechEngine(given, above, text))
    self.assertEqual(notes, [('needle', above, text)])
    self.assertEqual(str(text), 'hay')
    for one in (QTextToSpeechPlugin(), copy(QTextToSpeechPlugin()),
                QTextToSpeechPlugin(QTextToSpeechPlugin())):
      self.assertIsNone(one.createTextToSpeechEngine(given, None, None))
