"""
TestOwnEngine has a program write an engine that speaks, in notes. By hand:
Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QLocale, QVariant

from tests.kept_test import KeptTest


class TestOwnEngine(KeptTest):
  """QTextToSpeechEngine."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    if 'QtTextToSpeech' not in Rituals.getInstalledParts():
      raise SkipTest('QtTextToSpeech is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def engine(self) -> Any:
    """Gives one."""
    from cutienator.QtTextToSpeech import QTextToSpeech, QTextToSpeechEngine
    from cutienator.QtTextToSpeech import QVoice
    danish = QLocale(QLocale.Language.Danish)

    class Own(QTextToSpeechEngine):
      """Notes what it is to say."""

      def __init__(self) -> None:
        """It is ready."""
        super().__init__()
        self.notes, self.kept = [], {  # type: Any
            'rate': .0, 'pitch': .0, 'volume': 1., 'locale': danish}
        self.now = QTextToSpeech.State.Ready
        self.mine = self.createVoice(
            'Karen', danish, QVoice.Gender.Unknown, QVoice.Age.Senior,
            QVariant('inside'))
        self.kept['voice'] = self.mine

      def availableLocales(self) -> List[QLocale]:
        """One."""
        return [danish]

      def availableVoices(self) -> List[Any]:
        """One."""
        return [self.mine]

      def say(self, text: str) -> None:
        """Notes it, and tells of it."""
        self.notes.append(('say', text))
        self.now = QTextToSpeech.State.Speaking
        self.stateChanged.emit(self.now)
        self.sayingWord.emit(text.split()[0], 0, len(text.split()[0]))

      def synthesize(self, text: str) -> None:
        """Notes it."""
        self.notes.append(('synthesize', text))

      def stop(self, hint: Any) -> None:
        """Notes it."""
        self.notes.append(('stop', hint))
        self.now = QTextToSpeech.State.Ready
        self.stateChanged.emit(self.now)

      def pause(self, hint: Any) -> None:
        """Notes it."""
        self.notes.append(('pause', hint))

      def resume(self) -> None:
        """Notes it."""
        self.notes.append(('resume',))

      def state(self) -> Any:
        """Where it stands."""
        return self.now

      def errorReason(self) -> Any:
        """None."""
        return QTextToSpeech.ErrorReason.NoError

      def errorString(self) -> str:
        """None."""
        return ''

    def pair(name: str) -> None:
      """Writes what reads and what sets a value."""

      def read(self) -> Any:
        """Reads it."""
        return self.kept[name]

      def keep(self, value: Any) -> bool:
        """Sets it."""
        self.kept[name] = value
        return True

      space[name] = read
      space['set%s' % name.title()] = keep

    space = {}  # type: Any
    for name in ('rate', 'pitch', 'volume', 'locale', 'voice'):
      pair(name)
    return type('Whole', (Own,), space)()

  def test_spoken(self) -> None:
    """It says, and tells of it."""
    from cutienator.QtTextToSpeech import QTextToSpeech
    one, states, words = self.engine(), [], []
    one.stateChanged.connect(states.append)
    one.sayingWord.connect(lambda *args: words.append(args))
    one.say('needle in the hay')
    self.assertEqual(states, [QTextToSpeech.State.Speaking])
    self.assertEqual(words, [('needle', 0, 6)])
    hint = QTextToSpeech.BoundaryHint.Word
    one.pause(hint)
    one.resume()
    one.stop(hint)
    self.assertEqual(states[-1], QTextToSpeech.State.Ready)
    self.assertEqual(one.notes, [
        ('say', 'needle in the hay'), ('pause', hint), ('resume',),
        ('stop', hint)])
    self.assertIsInstance(one.capabilities(), QTextToSpeech.Capabilities)

  def test_voice(self) -> None:
    """The voice it made, and what lies in it."""
    from cutienator.QtTextToSpeech import QTextToSpeechEngine, QVoice
    one = self.engine()
    voice, = one.availableVoices()
    self.assertEqual((voice.name(), voice.age()),
                     ('Karen', QVoice.Age.Senior))
    self.assertEqual(voice.locale(), QLocale(QLocale.Language.Danish))
    self.assertEqual(QTextToSpeechEngine.voiceData(voice).value(), 'inside')
    self.assertTrue(one.setRate(.5))
    self.assertEqual(one.rate(), .5)
    self.assertTrue(one.setVoice(voice))
    self.assertEqual(one.voice(), voice)

  def test_told(self) -> None:
    """What only an engine tells."""
    from cutienator.QtMultimedia import QAudioFormat
    from cutienator.QtTextToSpeech import QTextToSpeech
    one, told = self.engine(), []
    one.errorOccurred.connect(lambda *args: told.append(args))
    one.synthesized.connect(
        lambda form, data: told.append((form.sampleRate(), bytes(data))))
    reason = QTextToSpeech.ErrorReason.Input
    one.errorOccurred.emit(reason, 'no words')
    form = QAudioFormat()
    form.setSampleRate(22050)
    one.synthesized.emit(form, QByteArray(b'sound'))
    self.assertEqual(told, [(reason, 'no words'), (22050, b'sound')])
