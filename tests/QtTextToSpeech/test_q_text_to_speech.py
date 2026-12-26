"""
TestQTextToSpeech asks each function of QTextToSpeech what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLocale, QMap, QObject, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtTextToSpeech import QTextToSpeech, QVoice

from tests.charon_test import CharonTest


class TestQTextToSpeech(CharonTest):
  """The functions of QTextToSpeech."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextToSpeech()
    self.other = QTextToSpeech()

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QString QTextToSpeech::engine() const
    self.assertAnswer(one.engine(), '')
    self.assertAnswer(other.engine(), '')

  def test_voice(self) -> None:
    """What 'voice' answers."""
    one, other = self.one, self.other
    #  QVoice QTextToSpeech::voice() const
    given = one.voice()
    self.assertIs(type(given), QVoice)
    given = other.voice()
    self.assertIs(type(given), QVoice)

  def test_rate(self) -> None:
    """What 'rate' answers."""
    one, other = self.one, self.other
    #  double QTextToSpeech::rate() const
    self.assertAnswer(one.rate(), 0.0)
    self.assertAnswer(other.rate(), 0.0)

  def test_pitch(self) -> None:
    """What 'pitch' answers."""
    one, other = self.one, self.other
    #  double QTextToSpeech::pitch() const
    self.assertAnswer(one.pitch(), 0.0)
    self.assertAnswer(other.pitch(), 0.0)

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  double QTextToSpeech::volume() const
    self.assertAnswer(one.volume(), 0.0)
    self.assertAnswer(other.volume(), 0.0)

  def test_set_engine(self) -> None:
    """What 'setEngine' answers."""
    one, other = self.one, self.other
    #  bool QTextToSpeech::setEngine(const QString &engine, const QVariantMap
    #      &params)
    self.assertAnswer(
        one.setEngine(
            'Hello World',
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        False)
    self.assertAnswer(one.engine(), 'Hello World')
    self.assertAnswer(
        other.setEngine(
            'abcdefgh',
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        False)
    self.assertAnswer(other.engine(), 'abcdefgh')
    self.assertAnswer(
        one.setEngine(
            'x=1; y=2',
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        False)
    self.assertAnswer(one.engine(), 'x=1; y=2')
    self.assertAnswer(
        other.setEngine(
            'Hello World',
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        False)
    self.assertAnswer(other.engine(), 'Hello World')
    self.assertAnswer(one.setEngine('Hello World'), False)
    self.assertAnswer(one.engine(), 'Hello World')

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))

  def test_set_rate(self) -> None:
    """What 'setRate' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::setRate(double rate)
    one.setRate(1.5)
    self.assertAnswer(one.rate(), 1.0)
    other.setRate(0.25)
    self.assertAnswer(other.rate(), 0.25)

  def test_set_pitch(self) -> None:
    """What 'setPitch' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::setPitch(double pitch)
    one.setPitch(1.5)
    self.assertAnswer(one.pitch(), 1.0)
    other.setPitch(0.25)
    self.assertAnswer(other.pitch(), 0.25)

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::setVolume(double volume)
    one.setVolume(1.5)
    self.assertAnswer(one.volume(), 1.0)
    other.setVolume(0.25)
    self.assertAnswer(other.volume(), 0.25)

  def test_set_voice(self) -> None:
    """What 'setVoice' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::setVoice(const QVoice &voice)
    one.setVoice(QVoice())
    other.setVoice(QVoice())

  def test_made(self) -> None:
    """What a new QTextToSpeech answers."""
    #  QTextToSpeech::QTextToSpeech(QObject *parent)
    parent = QObject()
    made = QTextToSpeech(parent)
    parent2 = QObject()
    made = QTextToSpeech(parent2)
    made = QTextToSpeech()
    #  QTextToSpeech::QTextToSpeech(const QString &engine, QObject *parent)
    parent3 = QObject()
    made = QTextToSpeech('Hello World', parent3)
    self.assertAnswer(made.engine(), 'Hello World')
    parent4 = QObject()
    made = QTextToSpeech('abcdefgh', parent4)
    self.assertAnswer(made.engine(), 'abcdefgh')
    made = QTextToSpeech('Hello World')
    self.assertAnswer(made.engine(), 'Hello World')
    #  QTextToSpeech::QTextToSpeech(const QString &engine, const QVariantMap
    #      &params, QObject *parent)
    parent5 = QObject()
    made = QTextToSpeech(
        'Hello World',
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),
        parent5)
    self.assertAnswer(made.engine(), 'Hello World')
    parent6 = QObject()
    made = QTextToSpeech(
        'abcdefgh',
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}),
        parent6)
    self.assertAnswer(made.engine(), 'abcdefgh')
    made = QTextToSpeech(
        'Hello World',
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(made.engine(), 'Hello World')

  def test_engine_changed(self) -> None:
    """What 'engineChanged' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::engineChanged(const QString &engine)
    self.assertEmits(one.engineChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.engineChanged, ('abcdefgh',), ('abcdefgh',))

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::stateChanged(QTextToSpeech::State state)
    self.assertEmits(
        one.stateChanged,
        (QTextToSpeech.State.Speaking,),
        (QTextToSpeech.State.Speaking,))
    self.assertEmits(
        other.stateChanged,
        (QTextToSpeech.State.Synthesizing,),
        (QTextToSpeech.State.Synthesizing,))

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::errorOccurred(QTextToSpeech::ErrorReason error,
    #      const QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QTextToSpeech.ErrorReason.Initialization, 'Hello World'),
        (QTextToSpeech.ErrorReason.Initialization, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QTextToSpeech.ErrorReason.Playback, 'abcdefgh'),
        (QTextToSpeech.ErrorReason.Playback, 'abcdefgh'))

  def test_locale_changed(self) -> None:
    """What 'localeChanged' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::localeChanged(const QLocale &locale)
    self.assertEmits(
        one.localeChanged,
        (QLocale(QLocale.Language.German, QLocale.Country.Germany),),
        (QLocale('de_DE'),))
    self.assertEmits(
        other.localeChanged,
        (QLocale(QLocale.Language.English, QLocale.Country.UnitedStates),),
        (QLocale('en_US'),))

  def test_rate_changed(self) -> None:
    """What 'rateChanged' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::rateChanged(double rate)
    self.assertEmits(one.rateChanged, (1.5,), (1.5,))
    self.assertEmits(other.rateChanged, (0.25,), (0.25,))

  def test_pitch_changed(self) -> None:
    """What 'pitchChanged' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::pitchChanged(double pitch)
    self.assertEmits(one.pitchChanged, (1.5,), (1.5,))
    self.assertEmits(other.pitchChanged, (0.25,), (0.25,))

  def test_volume_changed(self) -> None:
    """What 'volumeChanged' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::volumeChanged(double volume)
    self.assertEmits(one.volumeChanged, (1.5,), (1.5,))
    self.assertEmits(other.volumeChanged, (0.25,), (0.25,))

  def test_saying_word(self) -> None:
    """What 'sayingWord' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::sayingWord(const QString &word, qsizetype id,
    #      qsizetype start, qsizetype length)
    self.assertEmits(
        one.sayingWord, ('Hello World', 2, 3, 5), ('Hello World', 2, 3, 5))
    self.assertEmits(
        other.sayingWord, ('abcdefgh', 3, 5, 7), ('abcdefgh', 3, 5, 7))

  def test_about_to_synthesize(self) -> None:
    """What 'aboutToSynthesize' answers."""
    one, other = self.one, self.other
    #  void QTextToSpeech::aboutToSynthesize(qsizetype id)
    self.assertEmits(one.aboutToSynthesize, (2,), (2,))
    self.assertEmits(other.aboutToSynthesize, (3,), (3,))
