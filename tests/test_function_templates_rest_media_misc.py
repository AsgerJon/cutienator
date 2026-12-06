"""
TestFunctionTemplatesRestMediaMisc tests templates of Qt written by hand
on 2026-12-06 in QtMultimedia, QtCanvasPainter, QtTextToSpeech, QtSensors
and QtScxml: 'asKeyValueRange' of QMediaMetaData, whose range is a list
of pairs; 'findVoices', 'voiceMatches' and 'synthesize' of QTextToSpeech;
'setReading' of QSensorBackend, whose class comes after the reading;
'onEntry' and 'onExit' of QScxmlStateMachine, whose 'std::function' is a
function of Python; 'grabCanvas' of the three classes of QtCanvasPainter
that have it; and 'startImpl' of QAudioSink and QAudioSource. They run
against the real target files. Where a check stands on a ritual the
target files here do not have yet (one written by hand on 2026-12-06),
or on a part of Qt this machine does not have, it is skipped, saying so:
the four horsemen build them.

What no machine without a sound device can do is said where it is: Qt
never calls the function of 'startImpl' there, so the functions of C Qt
would call are called as Qt calls them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import pickle
import sys
import threading
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the application of the tests, made once: one of QtWidgets,
  which a widget wants, where none is there yet."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesRestMediaMisc(BaseTest):
  """Templates of the parts of Qt for sound, speech, sensors, state
  machines and the canvas painter."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet, or on a part of Qt
    that is not here."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _spin(self, done: Callable, seconds: float = 10.0) -> bool:
    """Runs Qt's events until 'done' says so or the time is up, and
    gives what 'done' says then."""
    end = time.time() + seconds
    while not done() and time.time() < end:
      self.app.processEvents()
    return done()

  def _speech(self) -> Any:
    """Gives a QTextToSpeech on Qt's own engine for tests, 'mock', or
    skips the test where this Qt has none."""
    from cutienator.QtTextToSpeech import QTextToSpeech
    if 'mock' not in [*QTextToSpeech.availableEngines()]:
      self.skipTest("this Qt has no text to speech engine 'mock'")
    return QTextToSpeech('mock')

  @staticmethod
  def _names(voices: Any) -> List[str]:
    """Gives the names of voices."""
    return [voice.name() for voice in voices]

  @staticmethod
  def _dropKept() -> None:
    """Lets go of an exception a failed check left kept, so the next
    test does not raise it."""
    from cutienator.occult import Rituals
    try:
      Rituals._raiseKept()
    except BaseException:
      pass

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMediaMetaData.asKeyValueRange   # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_meta_data_pairs(self) -> None:
    """The range is a list of pairs, each a tuple of the key and a
    QVariant of its own, in the order of 'keys'; it holds what was there
    at the call."""
    from cutienator.QtCore import QVariant
    from cutienator.QtMultimedia import QMediaMetaData
    key = QMediaMetaData.Key
    data = QMediaMetaData()
    self.assertEqual(data.asKeyValueRange(), [])
    data.insert(key.Title, QVariant('a title'))
    data.insert(key.Author, QVariant('an author'))
    data.insert(key.Duration, QVariant(5))
    pairs = data.asKeyValueRange()
    self.assertIsInstance(pairs, list)
    self.assertEqual(len(pairs), 3)
    for pair in pairs:
      self.assertIsInstance(pair, tuple)
      self.assertIsInstance(pair[0], key)
      self.assertIsInstance(pair[1], QVariant)
      self.assertTrue(pair[1].uglySide.isOwned())
    self.assertEqual([each for each, _ in pairs], [*data.keys()])
    self.assertEqual(
        {each: value.value() for each, value in pairs},
        {key.Title: 'a title', key.Author: 'an author', key.Duration: 5})
    #  As C++'s 'for (auto [key, value] : data.asKeyValueRange())'; the
    #  list stays as it was while the data is emptied.
    for each, value in data.asKeyValueRange():
      self.assertEqual(data.value(each).value(), value.value())
      data.remove(each)
    self.assertTrue(data.isEmpty())
    self.assertEqual(len(pairs), 3)
    self.assertEqual(data.asKeyValueRange(), [])
    with self.assertRaises(TypeError):
      data.asKeyValueRange(key.Title)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QTextToSpeech.findVoices, voiceMatches   # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_find_voices(self) -> None:
    """Each type of criterion alone, several together, and none; the
    voices of Qt's engine for tests are the same on every machine."""
    from cutienator.QtCore import QList, QLocale, QRegularExpression
    from cutienator.QtTextToSpeech import QVoice
    speech = self._speech()
    every = speech.findVoices()
    self.assertIsInstance(every, QList[QVoice])
    self.assertTrue(every.uglySide.isOwned())
    names = self._names(every)
    self.assertEqual(names, self._names(speech.allVoices(None)))
    self.assertIn('Bob', names)
    self.assertGreater(len(names), 4)
    female = QVoice.Gender.Female
    found = speech.findVoices(female)
    self.assertIsInstance(found, QList[QVoice])
    self.assertEqual(
        self._names(found),
        [each.name() for each in every if each.gender() == female])
    self.assertTrue(found)
    adult = QVoice.Age.Adult
    self.assertEqual(
        self._names(speech.findVoices(adult)),
        [each.name() for each in every if each.age() == adult])
    english = QLocale.Language.English
    self.assertEqual(
        self._names(speech.findVoices(english)),
        [each.name() for each in every
         if each.locale().language() == english])
    states = QLocale.Country.UnitedStates
    american = [each.name() for each in every
                if each.locale().territory() == states]
    self.assertTrue(american)
    self.assertEqual(self._names(speech.findVoices(states)), american)
    #  A locale: Qt asks the engine for its voices alone, and the locale
    #  handed over stays Python's own.
    locale = QLocale(english, states)
    self.assertEqual(self._names(speech.findVoices(locale)), american)
    self.assertTrue(locale.uglySide.isOwned())
    self.assertEqual(locale.territory(), states)
    #  The name: the whole of it, as it is written.
    self.assertEqual(self._names(speech.findVoices('Bob')), ['Bob'])
    self.assertEqual(self._names(speech.findVoices('bob')), [])
    self.assertEqual(self._names(speech.findVoices('Bo')), [])
    #  A regular expression: somewhere in the name.
    self.assertEqual(
        self._names(speech.findVoices(QRegularExpression('^An'))),
        [name for name in names if name.startswith('An')])
    self.assertEqual(
        self._names(speech.findVoices(QRegularExpression('o'))),
        [name for name in names if 'o' in name])
    #  Several, in any order: every one has to fit.
    both = [each.name() for each in every
            if each.gender() == female and each.locale().language() ==
            english]
    self.assertTrue(both)
    self.assertEqual(self._names(speech.findVoices(english, female)), both)
    self.assertEqual(self._names(speech.findVoices(female, english)), both)
    self.assertEqual(
        self._names(speech.findVoices(
            female, locale, QRegularExpression('.'), adult, 'Nobody')), [])
    first = speech.findVoices(both[0])[0]
    one = speech.findVoices(
        female, english, both[0], first.locale().territory())
    self.assertEqual(self._names(one), both[:1])
    #  What the engine speaks with is as it was.
    self.assertEqual(self._names(speech.findVoices()), names)

  def test_voice_matches(self) -> None:
    """The inner step of 'findVoices': one voice and the criteria."""
    from cutienator.QtCore import QLocale, QRegularExpression
    from cutienator.QtTextToSpeech import QVoice
    speech = self._speech()
    voice = speech.findVoices('Bob')[0]
    self.assertIs(speech.voiceMatches(voice, 'Bob'), True)
    self.assertIs(speech.voiceMatches(voice, 'Anne'), False)
    self.assertIs(speech.voiceMatches(voice, voice.gender()), True)
    self.assertIs(speech.voiceMatches(voice, voice.age()), True)
    self.assertIs(speech.voiceMatches(voice, voice.locale()), True)
    self.assertIs(
        speech.voiceMatches(voice, voice.locale().language()), True)
    self.assertIs(
        speech.voiceMatches(voice, voice.locale().territory()), True)
    self.assertIs(
        speech.voiceMatches(voice, QRegularExpression('^B.b$')), True)
    self.assertIs(
        speech.voiceMatches(voice, QRegularExpression('^b')), False)
    other = [each for each in QVoice.Gender if each != voice.gender()][0]
    self.assertIs(speech.voiceMatches(voice, other), False)
    self.assertIs(
        speech.voiceMatches(
            voice, voice.age(), 'Bob', voice.locale(), voice.gender(),
            voice.locale().language(), QRegularExpression('o'),
            voice.locale().territory()), True)
    #  The last one alone does not fit.
    self.assertIs(
        speech.voiceMatches(voice, voice.age(), 'Bob', other), False)
    self.assertIs(
        speech.voiceMatches(voice, QLocale(QLocale.Language.C)), False)

  def test_voice_criteria_refused(self) -> None:
    """What the C++ compiler refuses: a type Qt matches to nothing of a
    voice, two criteria of one type, and no criterion for
    'voiceMatches'."""
    from cutienator.QtCore import QLocale, QRegularExpression
    from cutienator.QtTextToSpeech import QVoice
    speech = self._speech()
    voice = speech.findVoices('Bob')[0]
    refused = (
        (5,), (1.5,), (True,), (None,), (b'Bob',), (object(),), (voice,),
        (QLocale,), (('Bob',),),
        ('Bob', 'Anne'), (QVoice.Age.Adult, QVoice.Age.Child),
        (QLocale(), QVoice.Gender.Male, QLocale()),
        (QLocale.Language.English, QLocale.Language.Finnish),
        (QLocale.Country.Norway, QLocale.Country.Finland),
        (QRegularExpression('a'), 'Bob', QRegularExpression('b')),
    )
    for criteria in refused:
      with self.assertRaises(TypeError):
        speech.findVoices(*criteria)
      with self.assertRaises(TypeError):
        speech.voiceMatches(voice, *criteria)
    with self.assertRaises(TypeError) as caught:
      speech.findVoices(5)
    self.assertIn('findVoices', str(caught.exception))
    self.assertIn('QVoice.Gender', str(caught.exception))
    with self.assertRaises(TypeError) as caught:
      speech.voiceMatches(voice, 'a', 'b')
    self.assertIn('voiceMatches', str(caught.exception))
    with self.assertRaises(TypeError):
      speech.voiceMatches(voice)
    with self.assertRaises(TypeError):
      speech.voiceMatches('Bob', 'Bob')
    with self.assertRaises(TypeError):
      speech.voiceMatches(None, 'Bob')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QTextToSpeech.synthesize   # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_synthesize_refused(self) -> None:
    """What cannot be called, or not with two arguments, one or none,
    never reaches Qt; and how many a function takes."""
    from cutienator.QtTextToSpeech import QTextToSpeech
    speech = self._speech()
    held = QTextToSpeech._getSynthesizeHold()[2]
    before = len(held)
    for func in (5, None, 'text', (1, 2)):
      with self.assertRaises(TypeError):
        speech.synthesize('text', func)
      with self.assertRaises(TypeError):
        speech.synthesize('text', None, func)
      with self.assertRaises(TypeError):
        speech.synthesize('text', speech, func)
    for func in (lambda a, b, c: None, lambda a, *, name: None):
      with self.assertRaises(TypeError) as caught:
        speech.synthesize('text', func)
      self.assertIn('QAudioBuffer', str(caught.exception))
    with self.assertRaises(TypeError):
      speech.synthesize('text')
    with self.assertRaises(TypeError):
      speech.synthesize('text', 5, lambda buffer: None)
    self.assertEqual(len(held), before)
    self.assertEqual(speech.state(), QTextToSpeech.State.Ready)
    count = QTextToSpeech._countSynthesizeTaken
    self.assertEqual(count(lambda format, data: None), 2)
    self.assertEqual(count(lambda buffer: None), 1)
    self.assertEqual(count(lambda: None), 0)
    self.assertEqual(count(lambda *pieces: None), 2)
    self.assertEqual(count(lambda buffer, more=None: None), 2)
    self.assertEqual(count(lambda buffer, *, name=None: None), 1)
    self.assertEqual(count([].append), 1)
    self.assertEqual(count(print), 2)

  def test_synthesize(self) -> None:
    """A function of two arguments is handed the format and the bytes
    of each piece of sound, one of one argument the buffer, one of none
    nothing; with a receiver and without; and Python holds the function
    exactly as long as Qt does."""
    from cutienator.QtCore import QByteArray, QObject
    from cutienator.QtMultimedia import QAudioBuffer, QAudioFormat
    from cutienator.QtTextToSpeech import QTextToSpeech
    speech = self._speech()
    ready = QTextToSpeech.State.Ready
    held = QTextToSpeech._getSynthesizeHold()[2]
    before = len(held)
    pieces = []
    self._orSkip(lambda: speech.synthesize(
        'one two three', lambda format, data: pieces.append((format, data))))
    self.assertEqual(len(held), before + 1)
    self.assertTrue(self._spin(lambda: pieces and speech.state() == ready))
    self.assertEqual(len(held), before)
    self.assertGreaterEqual(len(pieces), 1)
    for format, data in pieces:
      self.assertIsInstance(format, QAudioFormat)
      self.assertIsInstance(data, QByteArray)
      self.assertTrue(format.uglySide.isOwned())
      self.assertTrue(data.uglySide.isOwned())
      self.assertTrue(format.isValid())
      self.assertGreater(data.size(), 0)
      self.assertEqual(len(bytes(data)), data.size())
    #  One argument: the buffer, with the same sound.
    buffers = []
    speech.synthesize('one two three', None, buffers.append)
    self.assertTrue(self._spin(lambda: buffers and speech.state() == ready))
    self.assertEqual(len(held), before)
    self.assertEqual(len(buffers), len(pieces))
    for buffer, (format, data) in zip(buffers, pieces):
      self.assertIsInstance(buffer, QAudioBuffer)
      self.assertTrue(buffer.uglySide.isOwned())
      self.assertTrue(buffer.isValid())
      self.assertEqual(buffer.byteCount(), data.size())
      self.assertEqual(buffer.format().sampleRate(), format.sampleRate())
    #  None, and any number.
    calls, many = [], []
    speech.synthesize('one two', lambda: calls.append(None))
    self.assertTrue(self._spin(lambda: calls and speech.state() == ready))
    speech.synthesize('one two', lambda *given: many.append(given))
    self.assertTrue(self._spin(lambda: many and speech.state() == ready))
    self.assertEqual(len(calls), len(many))
    self.assertEqual({len(given) for given in many}, {2})
    #  With a receiver, and a method of an object.
    receiver = QObject()

    class Taker:
      """Takes the sound in a method."""

      def __init__(self) -> None:
        self.sizes = []

      def take(self, buffer: Any) -> None:
        """Notes the size of a piece."""
        self.sizes.append(buffer.byteCount())

    taker = Taker()
    speech.synthesize('one two', receiver, taker.take)
    self.assertTrue(
        self._spin(lambda: taker.sizes and speech.state() == ready))
    self.assertEqual(len(taker.sizes), len(calls))
    self.assertEqual(len(held), before)
    #  A second 'synthesize' lets go of the function of the first.
    first, second = [], []
    speech.synthesize('one two three four five six', first.append)
    self.assertEqual(len(held), before + 1)
    speech.synthesize('seven', second.append)
    self.assertEqual(len(held), before + 1)
    self.assertTrue(self._spin(lambda: second and speech.state() == ready))
    self.assertEqual(first, [])
    self.assertEqual(len(held), before)

  def test_synthesize_raising(self) -> None:
    """What the function raises is raised where Python was, and the
    function is let go of when the engine stops."""
    from cutienator.QtTextToSpeech import QTextToSpeech
    speech = self._speech()
    held = QTextToSpeech._getSynthesizeHold()[2]
    before = len(held)
    calls = []

    def fail(buffer: Any) -> None:
      """Raises at each piece."""
      calls.append(buffer)
      raise ValueError('from the function')

    self._orSkip(lambda: speech.synthesize('one two three', fail))
    with self.assertRaises(ValueError) as caught:
      self._spin(lambda: False)
    self.assertEqual(str(caught.exception), 'from the function')
    self.assertEqual(len(calls), 1)
    speech.stop()
    self.assertTrue(
        self._spin(lambda: speech.state() == QTextToSpeech.State.Ready))
    self.assertEqual(len(held), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QScxmlStateMachine.onEntry, onExit   # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_state_functions(self) -> None:
    """Each form gives a function taking the bool Qt hands a function
    connected to a state: 'onEntry' acts for True, 'onExit' for
    False."""
    from cutienator.QtCore import QTimer
    from cutienator.QtScxml import QScxmlStateMachine
    seen = []
    entered = QScxmlStateMachine.onEntry(lambda: seen.append('in'))
    left = QScxmlStateMachine.onExit(lambda: seen.append('out'))
    self.assertTrue(callable(entered) and callable(left))
    entered(False)
    left(True)
    self.assertEqual(seen, [])
    entered(True)
    left(False)
    self.assertEqual(seen, ['in', 'out'])
    self.assertIsNone(entered(True))
    self.assertIsNone(left(False))
    #  The name of a method, which Qt invokes.
    timer = QTimer()
    timer.setInterval(600000)
    start = QScxmlStateMachine.onEntry(timer, 'start')
    stop = QScxmlStateMachine.onExit(timer, 'stop')
    start(False)
    self.assertFalse(timer.isActive())
    start(True)
    self.assertTrue(timer.isActive())
    stop(True)
    self.assertTrue(timer.isActive())
    stop(False)
    self.assertFalse(timer.isActive())
    #  A function of the class, called with the object.
    start = QScxmlStateMachine.onEntry(timer, QTimer.start)
    stop = QScxmlStateMachine.onExit(timer, QTimer.stop)
    stop(True)
    start(False)
    self.assertFalse(timer.isActive())
    start(True)
    self.assertTrue(timer.isActive())
    stop(False)
    self.assertFalse(timer.isActive())
    given = []
    QScxmlStateMachine.onEntry(timer, given.append)(True)
    QScxmlStateMachine.onExit(timer, given.append)(False)
    self.assertEqual(len(given), 2)
    self.assertIs(given[0], timer)
    self.assertIs(given[1], timer)
    #  No object: nothing is called, as with the QPointer of C++.
    QScxmlStateMachine.onEntry(None, 'start')(True)
    QScxmlStateMachine.onExit(None, 'stop')(False)
    QScxmlStateMachine.onEntry(None, given.append)(True)
    QScxmlStateMachine.onExit(None, given.append)(False)
    self.assertEqual(len(given), 2)

  def test_state_functions_of_a_removed_object(self) -> None:
    """Once Qt has removed the receiver, nothing is called."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject, QTimer
    from cutienator.QtScxml import QScxmlStateMachine
    parent = QObject()
    child = QTimer(parent)
    given = []
    functions = (
        (QScxmlStateMachine.onEntry(child, given.append), True),
        (QScxmlStateMachine.onExit(child, given.append), False),
        (QScxmlStateMachine.onEntry(child, 'start'), True),
        (QScxmlStateMachine.onExit(child, 'stop'), False),
    )
    functions[0][0](True)
    self.assertEqual(len(given), 1)
    parent.deleteLater()
    QCoreApplication.sendPostedEvents(
        parent, QEvent.Type.DeferredDelete.value)
    self.assertTrue(child.uglySide.isGone())
    for function, entering in functions:
      self.assertIsNone(function(entering))
    self.assertEqual(len(given), 1)

  def test_state_functions_refused(self) -> None:
    """What cannot be called as C++ calls it: a functor with nothing, a
    function of a class with its object."""
    from cutienator.QtCore import QObject, QTimer
    from cutienator.QtScxml import QScxmlStateMachine
    timer = QTimer()
    for maker in (QScxmlStateMachine.onEntry, QScxmlStateMachine.onExit):
      for functor in (5, 'start', None, b'start', 1.5):
        with self.assertRaises(TypeError):
          maker(functor)
      for method in (5, None, 1.5, b'start'):
        with self.assertRaises(TypeError):
          maker(timer, method)
      with self.assertRaises(TypeError) as caught:
        maker(lambda needed: None)
      self.assertIn('nothing', str(caught.exception))
      with self.assertRaises(TypeError):
        maker(timer, lambda: None)
      with self.assertRaises(TypeError) as caught:
        maker(timer, lambda one, two: None)
      self.assertIn('receiver', str(caught.exception))
      with self.assertRaises(TypeError):
        maker()
      with self.assertRaises(TypeError):
        maker(timer)
      with self.assertRaises(TypeError):
        maker(5, 'start')
      with self.assertRaises(TypeError):
        maker(timer, 'start', 'stop')
      #  A function of a class the receiver is not of: C++'s 'const
      #  Object *receiver' refuses it, and Qt's QTimer::stop would run
      #  on what is no QTimer.
      for method in (QTimer.stop, QTimer.start):
        with self.assertRaises(TypeError) as caught:
          maker(QObject(), method)
        self.assertIn("'QTimer'", str(caught.exception))
      maker(None, QTimer.stop)(True)
      maker(None, QTimer.stop)(False)
      #  Taken: more parameters that have a value already.
      maker(lambda more=None: None)(True)
      maker(timer, lambda receiver, more=None: None)(False)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSensorBackend.setReading  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _backend(self) -> Any:
    """Gives a backend written in Python on an accelerometer, with the
    sensor; skips the test where QtSensors is not here."""
    from cutienator.QtSensors import QAccelerometer, QSensorBackend

    class Backend(QSensorBackend):
      """A backend that measures nothing."""

      def start(self) -> None:
        """Nothing to start."""

      def stop(self) -> None:
        """Nothing to stop."""

    sensor = self._orSkip(QAccelerometer)
    return Backend(sensor), sensor

  def test_sensor_reading_made(self) -> None:
    """With no reading given, three are made of the class named, each a
    child of the backend; what the backend writes into the one given
    back reaches the one the sensor shows."""
    from cutienator.QtSensors import QAccelerometerReading
    backend, sensor = self._backend()
    self.assertIsNone(backend.reading())
    made = backend.setReading(None, QAccelerometerReading)
    self.assertIsInstance(made, QAccelerometerReading)
    self.assertIs(backend.reading(), made)
    self.assertIs(made.parent(), backend)
    shown = sensor.reading()
    self.assertIsInstance(shown, QAccelerometerReading)
    self.assertIsNot(shown, made)
    self.assertIs(shown.parent(), backend)
    self.assertEqual(
        [type(child) for child in backend.children()],
        [QAccelerometerReading] * 3)
    made.setX(1.5)
    made.setY(-2.5)
    made.setZ(9.0)
    self.assertEqual(shown.x(), 0.0)
    backend.newReadingAvailable()
    self.assertEqual((shown.x(), shown.y(), shown.z()), (1.5, -2.5, 9.0))

  def test_sensor_reading_given(self) -> None:
    """A reading given is the one the backend writes into, its class
    taken from it or named after it."""
    from cutienator.QtSensors import QAccelerometerReading
    backend, sensor = self._backend()
    own = QAccelerometerReading()
    self.assertIs(backend.setReading(own), own)
    self.assertIs(backend.reading(), own)
    self.assertIsNot(sensor.reading(), own)
    self.assertIsInstance(sensor.reading(), QAccelerometerReading)
    own.setX(4.0)
    backend.newReadingAvailable()
    self.assertEqual(sensor.reading().x(), 4.0)
    second, secondSensor = self._backend()
    named = QAccelerometerReading(second)
    self.assertIs(second.setReading(named, QAccelerometerReading), named)
    self.assertIs(second.reading(), named)
    self.assertIsNot(secondSensor.reading(), named)

  def test_sensor_reading_refused(self) -> None:
    """What the C++ compiler refuses: no class to make readings of, a
    class that is none of readings, a reading of another class."""
    from cutienator.QtCore import QObject
    from cutienator.QtSensors import QAccelerometerReading, QCompassReading
    backend, sensor = self._backend()
    own = QAccelerometerReading(backend)
    backend.setReading(own)
    refused = (
        (), (None,), (5,), (QObject(),), (QAccelerometerReading,),
        (None, int), (None, QObject), (None, 'QAccelerometerReading'),
        (None, None), (own, QCompassReading), (own, QObject),
        (own, QAccelerometerReading, QAccelerometerReading),
    )
    for given in refused:
      with self.assertRaises(TypeError):
        backend.setReading(*given)
    with self.assertRaises(TypeError) as caught:
      backend.setReading(None, QObject)
    self.assertIn('QSensorReading', str(caught.exception))
    #  Nothing reached Qt: the readings are as they were.
    self.assertIs(backend.reading(), own)
    self.assertEqual(len(backend.children()), 3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  grabCanvas   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _painting(self) -> Any:
    """Gives a painter factory with its painter made, on Qt's graphics
    backend that draws nothing ('Null'), which every machine has, with
    the QRhi it stands on; skips the test where that cannot be had."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('needs a QGuiApplication, and a QCoreApplication was '
                    'made before these tests')
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    from cutienator.QtGui import QRhi, QRhiNullInitParams
    rhi = self._orSkip(lambda: QRhi.create(
        QRhi.Implementation.Null, QRhiNullInitParams()))
    if rhi is None:
      self.skipTest("Qt made no QRhi of its backend 'Null' here")
    factory = self._orSkip(QCanvasPainterFactory)
    if self._orSkip(lambda: factory.create(rhi)) is None:
      self.skipTest('Qt made no canvas painter here')
    return factory, rhi

  def test_grab_canvas_of_the_driver(self) -> None:
    """Qt hands the function the picture of the canvas, a QImage of
    Python's own; a function taking nothing is called with nothing; and
    Python holds the function exactly as long as Qt does."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    from cutienator.QtCanvasPainter import QCanvasRhiPaintDriver
    from cutienator.QtCore import QObject, QSize
    from cutienator.QtGui import QColor, QImage
    factory, rhi = self._painting()
    driver = factory.paintDriver()
    self.assertIsInstance(driver, QCanvasRhiPaintDriver)
    canvas = factory.painter().createCanvas(QSize(16, 8))
    self.assertFalse(canvas.isNull())
    held = QCanvasRhiPaintDriver._getGrabHold()[2]
    before = len(held)
    pictures = []
    self._orSkip(lambda: driver.grabCanvas(canvas, None, pictures.append))
    #  Outside a frame Qt reads the texture back before it returns.
    self.assertEqual(len(pictures), 1)
    self.assertEqual(len(held), before)
    picture = pictures[0]
    self.assertIsInstance(picture, QImage)
    self.assertTrue(picture.uglySide.isOwned())
    self.assertEqual((picture.width(), picture.height()), (16, 8))
    self.assertFalse(picture.isNull())
    #  Its pixels are its own: they are written and read after the call.
    picture.fill(QColor(10, 20, 30))
    self.assertEqual(picture.pixelColor(3, 3).green(), 20)
    #  With a context, and a function taking nothing.
    context = QObject()
    sizes, calls = [], []
    driver.grabCanvas(
        canvas, context, lambda image: sizes.append(image.width()))
    driver.grabCanvas(canvas, None, lambda: calls.append(None))
    self.assertEqual(sizes, [16])
    self.assertEqual(calls, [None])
    #  A null canvas: Qt says so on the console, calls nothing and lets
    #  go of the function.
    driver.grabCanvas(QCanvasOffscreenCanvas(), None, pictures.append)
    self.assertEqual(len(pictures), 1)
    self.assertEqual(len(held), before)

    #  What the function raises is raised where Python was.
    def fail(image: Any) -> None:
      """Raises with the picture."""
      raise KeyError('from the function')

    with self.assertRaises(KeyError):
      driver.grabCanvas(canvas, None, fail)
    self.assertEqual(len(held), before)
    #  After 'destroy' the renderer is no longer valid: C++ ends the
    #  program there, Python refuses, until 'create' again.
    factory.destroy()
    self.assertFalse(factory.isValid())
    with self.assertRaises(RuntimeError) as caught:
      driver.grabCanvas(canvas, None, pictures.append)
    self.assertIn('destroy', str(caught.exception))
    self.assertEqual(len(held), before)
    self.assertEqual(len(pictures), 1)
    factory.create(rhi)
    canvas = factory.painter().createCanvas(QSize(16, 8))
    driver.grabCanvas(canvas, None, pictures.append)
    self.assertEqual(len(pictures), 2)
    self.assertEqual(len(held), before)

  def test_grab_canvas_refused(self) -> None:
    """What cannot be called with the picture or with nothing never
    reaches Qt, of each of the three classes."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    from cutienator.QtCanvasPainter import QCanvasPainterWidget
    from cutienator.QtCanvasPainter import QCanvasRhiPaintDriver
    from cutienator.QtWidgets import QApplication
    canvas = QCanvasOffscreenCanvas()
    self.assertTrue(self._orSkip(canvas.isNull))
    held = QCanvasRhiPaintDriver._getGrabHold()[2]
    before = len(held)
    takers = [self._orSkip(QCanvasRhiPaintDriver),
              self._orSkip(QCanvasPainterItemRenderer)]
    if isinstance(self.app, QApplication):
      takers.append(self._orSkip(QCanvasPainterWidget))
    for taker in takers:
      name = type(taker).__name__
      for callback in (5, None, 'text', b'bytes'):
        with self.assertRaises(TypeError):
          taker.grabCanvas(canvas, None, callback)
      with self.assertRaises(TypeError) as caught:
        taker.grabCanvas(canvas, None, lambda one, two: None)
      self.assertIn("'%s::grabCanvas'" % name, str(caught.exception))
      with self.assertRaises(TypeError):
        taker.grabCanvas(canvas, None, lambda *, name: None)
      with self.assertRaises(TypeError):
        taker.grabCanvas(canvas, 5, lambda image: None)
      with self.assertRaises(TypeError):
        taker.grabCanvas(None, None, lambda image: None)
      with self.assertRaises(TypeError):
        taker.grabCanvas(canvas, lambda image: None)
    self.assertEqual(len(held), before)

  def test_grab_canvas_without_a_painter(self) -> None:
    """A widget Qt has not rendered and a renderer before its first
    'initialize' have no painter, a driver made by its constructor no
    renderer: C++ ends the program there, Python refuses, and holds no
    function."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    from cutienator.QtCanvasPainter import QCanvasPainterWidget
    from cutienator.QtCanvasPainter import QCanvasRhiPaintDriver
    from cutienator.QtWidgets import QApplication
    canvas = QCanvasOffscreenCanvas()
    self.assertTrue(self._orSkip(canvas.isNull))
    held = QCanvasRhiPaintDriver._getGrabHold()[2]
    before = len(held)
    pictures = []
    renderer = self._orSkip(QCanvasPainterItemRenderer)
    self.assertIsNone(renderer.painter())
    with self.assertRaises(RuntimeError) as caught:
      self._orSkip(
          lambda: renderer.grabCanvas(canvas, None, pictures.append))
    self.assertIn('painter', str(caught.exception))
    self.assertEqual(len(held), before)
    #  A driver made by its constructor never has a renderer.
    driver = self._orSkip(QCanvasRhiPaintDriver)
    with self.assertRaises(RuntimeError) as caught:
      self._orSkip(lambda: driver.grabCanvas(canvas, None, pictures.append))
    self.assertIn('renderer', str(caught.exception))
    self.assertEqual(pictures, [])
    self.assertEqual(len(held), before)
    if not isinstance(self.app, QApplication):
      self.skipTest('a widget needs a QApplication, and another '
                    'application was made before these tests')
    widget = self._orSkip(QCanvasPainterWidget)
    for callback in (pictures.append, lambda: pictures.append(None)):
      with self.assertRaises(RuntimeError) as caught:
        self._orSkip(lambda: widget.grabCanvas(canvas, None, callback))
      self.assertIn('painter', str(caught.exception))
    self.assertEqual(pictures, [])
    self.assertEqual(len(held), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAudioSink.startImpl, QAudioSource.startImpl   # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _soundFormat() -> Any:
    """Gives a format of two channels of whole numbers of 16 bits."""
    from cutienator.QtMultimedia import QAudioFormat
    made = QAudioFormat()
    made.setSampleRate(48000)
    made.setChannelCount(2)
    made.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    return made

  def test_audio_start_refused(self) -> None:
    """What cannot be called with the samples and nothing more never
    reaches Qt."""
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    for cls in (QAudioSink, QAudioSource):
      held = cls._getStartHold()[2]
      before = len(held)
      box = self._orSkip(lambda: cls(self._soundFormat()))
      for callback in (5, None, 'text', b'bytes'):
        with self.assertRaises(TypeError):
          box.startImpl(callback)
      for callback in (lambda: None, lambda one, two: None,
                       lambda samples, *, name: None):
        with self.assertRaises(TypeError) as caught:
          box.startImpl(callback)
        self.assertIn(
            "'%s::startImpl'" % cls.__name__, str(caught.exception))
      with self.assertRaises(TypeError):
        box.startImpl()
      with self.assertRaises(TypeError):
        box.startImpl(lambda samples: None, lambda samples: None)
      self.assertEqual(len(held), before)

  def test_audio_start(self) -> None:
    """The function reaches Qt. Without a sound device, as on the
    machines the tests run on, the sink and the source are null: Qt
    starts nothing, and lets go of the function before it returns. With
    one Qt starts or refuses, and is stopped at once."""
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    for cls in (QAudioSink, QAudioSource):
      held = cls._getStartHold()[2]
      before = len(held)
      box = self._orSkip(lambda: cls(self._soundFormat()))
      calls = []

      def take(samples: memoryview) -> None:
        """Notes the samples and, of a sink, writes silence."""
        calls.append((samples.format, len(samples)))
        if not samples.readonly:
          samples[:] = array.array(samples.format, [0]) * len(samples)

      self._orSkip(lambda: box.startImpl(take))
      if box.isNull():
        self.assertEqual(calls, [])
        self.assertEqual(len(held), before)

        class Taker:
          """Takes the samples in a method."""

          def take(self, samples: memoryview) -> None:
            """Takes them."""

        box.startImpl(Taker().take)
        box.startImpl(lambda samples, more=None: None)
        self.assertEqual(len(held), before)
        continue
      #  A sound device is here.
      box.stop()
      for letter, count in calls:
        self.assertEqual(letter, 'h')
        self.assertEqual(count % 2, 0)

  def test_audio_sink_samples(self) -> None:
    """The function of C that Qt calls for sound, called as Qt calls
    it: the function of Python is handed a view of Qt's own memory in
    the type of the samples, which it writes, and which is released
    after the call."""
    from cutienator.occult import Rituals
    from cutienator.QtMultimedia import QAudioSink
    hold = QAudioSink._getStartHold()
    call, held = hold[0], hold[2]
    key = next(hold[3])
    cases = (
        ('f', 0, [0.5, -0.25, 1.0]), ('B', 0x80, [1, 2, 255]),
        ('h', 0, [-3, 4, 32767]), ('i', 0, [5, -6, 2 ** 31 - 1]),
    )
    for letter, silence, values in cases:
      memory = array.array(letter, [9] * 3)
      address, count = memory.buffer_info()
      views = []

      def fill(samples: memoryview) -> None:
        """Writes the values."""
        views.append(samples)
        samples[:] = array.array(samples.format, values)

      held[key] = (fill, letter, silence)
      try:
        call(key, address, count)
        self.assertEqual(list(memory), values)
        view = views[0]
        self.assertIsInstance(view, memoryview)
        with self.assertRaises(ValueError):
          view[0]

        def fail(samples: memoryview) -> None:
          """Writes one sample and raises."""
          views.append(samples)
          samples[0] = samples[1]
          raise ValueError('from the function')

        held[key] = (fail, letter, silence)
        call(key, address, count)
        quiet = array.array('B', [silence]) * memory.itemsize * 3
        self.assertEqual(memory.tobytes(), quiet.tobytes())
        self.assertTrue(Rituals.hasKeptException())
        #  Released also where the function raised.
        with self.assertRaises(ValueError):
          views[1][0]
        #  While that is still to be raised, silence and no call.
        memory = array.array(letter, [9] * 3)
        held[key] = (fill, letter, silence)
        call(key, memory.buffer_info()[0], 3)
        self.assertEqual(memory.tobytes(), quiet.tobytes())
        self.assertEqual(len(views), 2)
        with self.assertRaises(ValueError) as caught:
          Rituals._raiseKept()
        self.assertEqual(str(caught.exception), 'from the function')
      finally:
        held.pop(key, None)
        self._dropKept()
    #  Nothing to write, and a key Qt has let go of: nothing is called.
    memory = array.array('h', [7, 7])
    call(key, memory.buffer_info()[0], 2)
    held[key] = (lambda samples: samples.__setitem__(0, 1), 'h', 0)
    try:
      call(key, memory.buffer_info()[0], 0)
      call(key, 0, 2)
    finally:
      held.pop(key, None)
    self.assertEqual(list(memory), [7, 7])
    self.assertFalse(Rituals.hasKeptException())

  def test_audio_sink_samples_kept(self) -> None:
    """What the function builds on the samples and keeps stands on
    memory that is Qt's again: where Python can tell, it says so."""
    from cutienator.occult import Rituals
    from cutienator.QtMultimedia import QAudioSink
    hold = QAudioSink._getStartHold()
    call, held = hold[0], hold[2]
    key = next(hold[3])
    memory = array.array('h', [1, 2, 3])
    kept = []
    held[key] = (lambda samples: kept.append(pickle.PickleBuffer(samples)),
                 'h', 0)
    try:
      call(key, memory.buffer_info()[0], 3)
      with self.assertRaises(RuntimeError) as caught:
        Rituals._raiseKept()
      self.assertIn('startImpl', str(caught.exception))
      self.assertIsInstance(caught.exception.__cause__, BufferError)
    finally:
      held.pop(key, None)
      for each in kept:
        each.release()
      self._dropKept()

  def test_audio_samples_on_another_thread(self) -> None:
    """Qt calls on its audio thread: the functions of C called from
    another thread than the one that made them."""
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    sink, source = QAudioSink._getStartHold(), QAudioSource._getStartHold()
    sinkKey, sourceKey = next(sink[3]), next(source[3])
    seen = []

    def fill(samples: memoryview) -> None:
      """Writes one sample."""
      seen.append(threading.current_thread().name)
      samples[0] = 1.0

    def run() -> None:
      """Calls both as Qt does."""
      memory = array.array('f', [0.0] * 4)
      sink[0](sinkKey, memory.buffer_info()[0], 4)
      seen.append(list(memory))
      source[0](sourceKey, memory.buffer_info()[0], 4)

    sink[2][sinkKey] = (fill, 'f', 0)
    source[2][sourceKey] = (lambda samples: seen.append(list(samples)), 'f')
    try:
      thread = threading.Thread(target=run, name='audio')
      thread.start()
      thread.join()
    finally:
      sink[2].pop(sinkKey, None)
      source[2].pop(sourceKey, None)
    self.assertEqual(
        seen, ['audio', [1.0, 0.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]])

  def test_audio_source_samples(self) -> None:
    """The function of C that Qt calls with sound, called as Qt calls
    it: the function of Python is handed a view of a copy of the
    samples, in their type, which cannot be written and may be kept."""
    from cutienator.occult import Rituals
    from cutienator.QtMultimedia import QAudioSource
    hold = QAudioSource._getStartHold()
    call, held = hold[0], hold[2]
    key = next(hold[3])
    cases = (
        ('f', [0.5, -0.25]), ('B', [1, 255]), ('h', [-3, 32767]),
        ('i', [5, -2 ** 31]),
    )
    try:
      for letter, values in cases:
        memory = array.array(letter, values)
        views = []
        held[key] = (views.append, letter)
        call(key, memory.buffer_info()[0], len(values))
        view = views[0]
        self.assertIsInstance(view, memoryview)
        self.assertEqual(view.format, letter)
        self.assertTrue(view.readonly)
        self.assertEqual(list(view), values)
        with self.assertRaises(TypeError):
          view[0] = view[1]
        #  A copy: what Qt does with its memory next does not show.
        memory[0] = memory[1]
        self.assertEqual(list(view), values)

      def fail(samples: memoryview) -> None:
        """Raises with the samples."""
        raise KeyError('from the function')

      memory = array.array('h', [1, 2])
      held[key] = (fail, 'h')
      call(key, memory.buffer_info()[0], 2)
      self.assertTrue(Rituals.hasKeptException())
      #  While that is still to be raised the function is not called.
      views = []
      held[key] = (views.append, 'h')
      call(key, memory.buffer_info()[0], 2)
      self.assertEqual(views, [])
      with self.assertRaises(KeyError):
        Rituals._raiseKept()
      call(key, memory.buffer_info()[0], 2)
      self.assertEqual(len(views), 1)
    finally:
      held.pop(key, None)
      self._dropKept()
