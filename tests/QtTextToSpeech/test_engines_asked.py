"""
TestEnginesAsked asks an engine that speaks what Qt asks of it, through C++,
and has a plugin of a program give such an engine. By hand: Charon has no
object of a class that is all abstract, and leaves what works on devices.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Optional
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QLocale, QMap, QObject
from cutienator.QtCore import QString, QVariant
from cutienator.occult import Rituals

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts
from tests.charon_test import CharonTest
from tests.noted_test import plain

if 'QtTextToSpeech' not in Rituals.getInstalledParts():
  raise SkipTest('QtTextToSpeech is not installed here')

from cutienator.QtTextToSpeech import QTextToSpeech, QTextToSpeechEngine
from cutienator.QtTextToSpeech import QTextToSpeechPlugin, QVoice

STATE, WRONG = QTextToSpeech.State, QTextToSpeech.ErrorReason
HINT, CAN = QTextToSpeech.BoundaryHint, QTextToSpeech.Capability
DANISH, GERMAN = (QLocale(QLocale.Language.Danish),
                  QLocale(QLocale.Language.German))


def seen(one: Any) -> Any:
  """Gives what is compared of a thing that is handed over."""
  if isinstance(one, QLocale):
    return one.name()
  if isinstance(one, QVoice):
    return one.name(), one.locale().name(), one.age(), one.gender()
  if hasattr(one, '__iter__') and type(one).__name__.startswith('QList'):
    return [seen(each) for each in one]
  if isinstance(one, list):
    return [seen(each) for each in one]
  return plain(one)


class TestEnginesAsked(AskedThroughQt, CharonTest):
  """QTextToSpeechEngine and QTextToSpeechPlugin."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def voice(name: str, locale: QLocale) -> QVoice:
    """Gives a voice, which only an engine makes."""
    return QTextToSpeechEngine.createVoice(
        name, locale, QVoice.Gender.Female, QVoice.Age.Senior,
        QVariant('inside'))

  def test_asked(self) -> None:
    """Each question and each word comes to the program, and what it
    answers to Qt."""
    karen, hans = self.voice('Karen', DANISH), self.voice('Hans', GERMAN)
    self.assertAsked(
        QTextToSpeechEngine,
        ('capabilities', (), CAN.Speak | CAN.Synthesize),
        ('availableLocales', (), [DANISH, GERMAN]),
        ('availableVoices', (), [karen, hans]),
        ('say', ('needle',), None), ('synthesize', ('straw',), None),
        ('stop', (HINT.Immediate,), None), ('pause', (HINT.Word,), None),
        ('pause', (HINT.Sentence,), None), ('resume', (), None),
        ('rate', (), .25), ('setRate', (-.5,), True),
        ('setRate', (.75,), False), ('pitch', (), -.75),
        ('setPitch', (.125,), True), ('setPitch', (.5,), False),
        ('volume', (), .625), ('setVolume', (.375,), True),
        ('setVolume', (.25,), False), ('locale', (), GERMAN),
        ('setLocale', (DANISH,), True), ('setLocale', (GERMAN,), False),
        ('voice', (), hans), ('setVoice', (karen,), True),
        ('setVoice', (hans,), False), ('state', (), STATE.Speaking),
        ('state', (), STATE.Paused), ('errorReason', (), WRONG.Input),
        ('errorReason', (), WRONG.NoError),
        ('errorString', (), 'no words'), look=seen)

  def test_as_qt_has_it(self) -> None:
    """An engine that says nothing of what it can do gives nothing: Qt
    then looks what its plugin says of it."""
    one = self.assertAsked(QTextToSpeechEngine, ('rate', (), .5))
    with asQts(one):
      found = QTextToSpeechEngine.capabilities(one)
    self.assertIsInstance(found, QTextToSpeech.Capabilities)
    for each in (CAN.Speak, CAN.PauseResume, CAN.WordByWordProgress,
                 CAN.Synthesize):
      self.assertFalse(found & each, each.name)

  def test_plugin(self) -> None:
    """A plugin of a program gives the engine it made, and is handed what
    it is to have; Qt's own has none to give."""

    class Plugin(QTextToSpeechPlugin):
      """Makes an engine that is of the parent it is handed."""

      def createTextToSpeechEngine(
          self, words: Any, parent: Optional[QObject],
          wrong: Optional[QString]) -> Any:
        """Notes what came, and gives it."""
        notes.append(({name: words[name].value() for name in words.keys()},
                      parent, wrong is None))
        return engine

    notes = []  # type: Any
    engine = self.assertAsked(QTextToSpeechEngine, ('pitch', (), .5))
    one, parent = Plugin(), QObject()
    words = QMap[str, QVariant]({'voice': QVariant('Karen')})
    ask = QTextToSpeechPlugin.createTextToSpeechEngine
    with asQts(one):
      self.assertIs(ask(one, words, parent, None), engine)
      self.assertIs(ask(one, words, None, QString('')), engine)
    self.assertEqual(notes, [({'voice': 'Karen'}, parent, True),
                             ({'voice': 'Karen'}, None, False)])
    plain_ = QTextToSpeechPlugin()
    self.takeForQts(plain_)
    self.assertIsNone(
        plain_.createTextToSpeechEngine(words, parent, None))
