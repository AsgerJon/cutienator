"""
QTextToSpeech binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTextToSpeech/qtexttospeech.h, Qt 6.12.0. Changes made here are lost,
#  save '_callSynthesized', '_countSynthesizeTaken', '_dropSynthesized',
#  '_findVoiceCriteria', '_getSynthesizeHold', 'findVoices', 'synthesize',
#  'voiceMatches', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QObject, QStringList, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Never, Optional

  from ..QtCore import QLocale, QMetaObject, QVariant
  from . import QTextToSpeechPrivate, QVoice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLocale = WAIT['QLocale']
  QVariant = WAIT['QVariant']
  QVoice = WAIT['QVoice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextToSpeech(QObject):
  """
  The cute side of Qt's QTextToSpeech: a plain Python object standing in
  front of one C++ QTextToSpeech.

  It is built on the cute 'QObject', as Qt's QTextToSpeech is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextToSpeech that has a ritual and that Python can
  call so far, 40 names in all: 'metaObject', 'tr', 'd_func', 'setEngine',
  'engine', 'engineCapabilities', 'state', 'errorReason', 'errorString',
  'availableLocales', 'locale', 'voice', 'availableVoices', 'rate', 'pitch',
  'volume', 'availableEngines', 'say', 'enqueue', 'stop', 'pause', 'resume',
  'setLocale', 'setRate', 'setPitch', 'setVolume', 'setVoice',
  'engineChanged', 'stateChanged', 'errorOccurred', 'localeChanged',
  'rateChanged', 'pitchChanged', 'volumeChanged', 'voiceChanged',
  'sayingWord', 'aboutToSynthesize', 'allVoices', 'synthesizeImpl',
  'synthesize'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTextToSpeech::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QTextToSpeech::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QTextToSpeechPrivate *QTextToSpeech::d_func() const': takes
    in Python what 'QTextToSpeechPrivate *QTextToSpeech::d_func()' takes.
  - Qt's 'QTextToSpeech::~QTextToSpeech()': the destructor: Python never
    removes a C++ QTextToSpeech.

  What has no ritual
  ------------------

  6 of the 54 functions Qt declares: 2 a template, 'findVoices' and
  'voiceMatches', which are written by hand in Python; 2 not a gap; 2
  forbidden. The 2 templates of 'synthesize' have one ritual written by
  hand.

  What to expect
  --------------

  - The C++ QTextToSpeech is created at the first use, not by
    'QTextToSpeech(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextToSpeech.
  - Qt tells when it has removed the C++ QTextToSpeech. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's templates taking any number of arguments, 'findVoices' and its
    inner step 'voiceMatches', are written by hand, in Python as Qt's
    inline lines: the criteria are the arguments, each matched to what
    its type says, as 'findVoices(QLocale.Language.English,
    QVoice.Gender.Female, "Mary")'. A criterion of a type Qt matches to
    nothing of a voice, and a second one of a type, are refused with
    'TypeError' and never reach C++.
  - Qt's templates taking a functor, the two forms of 'synthesize', are
    written by hand, on a ritual written by hand: any function of Python
    is taken, as 'synthesize(text, receiver, function)' and
    'synthesize(text, function)'. One taking two arguments is handed the
    QAudioFormat and the QByteArray of each piece of sound, one taking
    one the QAudioBuffer. Python holds the function as long as Qt holds
    its functor, and what it raises is raised where Python was.
  """

  #  The enums Qt writes inside QTextToSpeech, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class BoundaryHint(CuteNum, scoped=True):
    """
    The enum 'QTextToSpeech::BoundaryHint' of Qt, with the 5 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Default = Kee[int](0)
    Immediate = Kee[int](1)
    Word = Kee[int](2)
    Sentence = Kee[int](3)
    Utterance = Kee[int](4)

  class Capability(CuteFlags, scoped=True):
    """
    The flags enum 'QTextToSpeech::Capability' of Qt, with the 5 names Qt
    gives in it. Qt names the type of its combinations
    'QTextToSpeech::Capabilities'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    NULL = 0x0
    Speak = 0x1
    PauseResume = 0x2
    WordByWordProgress = 0x4
    Synthesize = 0x8

  Capabilities = Capability

  class ErrorReason(CuteNum, scoped=True):
    """
    The enum 'QTextToSpeech::ErrorReason' of Qt, with the 5 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NoError = Kee[int](0)
    Initialization = Kee[int](1)
    Configuration = Kee[int](2)
    Input = Kee[int](3)
    Playback = Kee[int](4)

  class State(CuteNum):
    """
    The enum 'QTextToSpeech::State' of Qt, with the 5 names Qt gives in it.
    """

    Ready = Kee[int](0)
    Speaking = Kee[int](1)
    Paused = Kee[int](2)
    Error = Kee[int](3)
    Synthesizing = Kee[int](4)

  class SynthesizeOverload(CuteNum, scoped=True):
    """
    The enum 'QTextToSpeech::SynthesizeOverload' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    AudioFormatByteArray = Kee[int](0)
    AudioBuffer = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QTextToSpeech::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextToSpeech::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN13QTextToSpeech2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def availableEngines() -> QStringList:
    """
    Calls Qt's 'QStringList QTextToSpeech::availableEngines()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeech.html#availableEngines

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QTextToSpeech::availableEngines()
    address = Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN13QTextToSpeech16availableEnginesEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextToSpeech'
  #  The signals Qt declares in QTextToSpeech, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'engineChanged', 'stateChanged', 'errorOccurred', 'localeChanged',
      'rateChanged', 'pitchChanged', 'volumeChanged', 'voiceChanged',
      'sayingWord', 'aboutToSynthesize',
  )

  #  A C++ QTextToSpeech Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTextToSpeech'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTextToSpeech::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTextToSpeech::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QTextToSpeech10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def engine(self) -> str:
    """
    Calls Qt's 'QString QTextToSpeech::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#engine

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextToSpeech::engine() const
    return self.uglySide.call('ritual_ZNK13QTextToSpeech6engineEv')

  def engineCapabilities(self) -> Capabilities:
    """
    Calls Qt's 'QTextToSpeech::Capabilities
    QTextToSpeech::engineCapabilities() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeech.html#engineCapabilities

    Returns
    -------

    Capabilities
      The value standing for the combination Qt gave back.
    """
    #  QTextToSpeech::Capabilities QTextToSpeech::engineCapabilities() const
    return QTextToSpeech.Capabilities(self.uglySide.call(
        'ritual_ZNK13QTextToSpeech18engineCapabilitiesEv',
    ))

  def state(self) -> State:
    """
    Calls Qt's 'QTextToSpeech::State QTextToSpeech::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#state

    Returns
    -------

    State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
    """
    #  QTextToSpeech::State QTextToSpeech::state() const
    return QTextToSpeech.State(self.uglySide.call(
        'ritual_ZNK13QTextToSpeech5stateEv',
    ))

  def errorReason(self) -> ErrorReason:
    """
    Calls Qt's 'QTextToSpeech::ErrorReason QTextToSpeech::errorReason()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#errorReason

    Returns
    -------

    ErrorReason
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ErrorReason(number)'
      gives.
    """
    #  QTextToSpeech::ErrorReason QTextToSpeech::errorReason() const
    return QTextToSpeech.ErrorReason(self.uglySide.call(
        'ritual_ZNK13QTextToSpeech11errorReasonEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QTextToSpeech::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextToSpeech::errorString() const
    return self.uglySide.call('ritual_ZNK13QTextToSpeech11errorStringEv')

  def availableLocales(self) -> QList[QLocale]:
    """
    Calls Qt's 'QList<QLocale> QTextToSpeech::availableLocales() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeech.html#availableLocales

    Returns
    -------

    QList[QLocale]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QLocale> QTextToSpeech::availableLocales() const
    address = self.uglySide.call(
        'ritual_ZNK13QTextToSpeech16availableLocalesEv',
    )
    from ..QtCore import QLocale
    return QList[QLocale]._cuteOwning(address)

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QTextToSpeech::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QTextToSpeech::locale() const
    address = self.uglySide.call('ritual_ZNK13QTextToSpeech6localeEv')
    from ..QtCore import QLocale
    return QLocale._cuteOwning(address)

  def voice(self) -> QVoice:
    """
    Calls Qt's 'QVoice QTextToSpeech::voice() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#voice

    Returns
    -------

    QVoice
      A new cute QVoice around the copy Qt gave back. Python owns it.
    """
    #  QVoice QTextToSpeech::voice() const
    address = self.uglySide.call('ritual_ZNK13QTextToSpeech5voiceEv')
    from . import QVoice
    return QVoice._cuteOwning(address)

  def availableVoices(self) -> QList[QVoice]:
    """
    Calls Qt's 'QList<QVoice> QTextToSpeech::availableVoices() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#availableVoices

    Returns
    -------

    QList[QVoice]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QVoice> QTextToSpeech::availableVoices() const
    address = self.uglySide.call(
        'ritual_ZNK13QTextToSpeech15availableVoicesEv',
    )
    from . import QVoice
    return QList[QVoice]._cuteOwning(address)

  def rate(self) -> float:
    """
    Calls Qt's 'double QTextToSpeech::rate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#rate
    """
    #  double QTextToSpeech::rate() const
    return self.uglySide.call('ritual_ZNK13QTextToSpeech4rateEv')

  def pitch(self) -> float:
    """
    Calls Qt's 'double QTextToSpeech::pitch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#pitch
    """
    #  double QTextToSpeech::pitch() const
    return self.uglySide.call('ritual_ZNK13QTextToSpeech5pitchEv')

  def volume(self) -> float:
    """
    Calls Qt's 'double QTextToSpeech::volume() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#volume
    """
    #  double QTextToSpeech::volume() const
    return self.uglySide.call('ritual_ZNK13QTextToSpeech6volumeEv')

  @overload(QLocale)
  @overload(NoneType)
  def allVoices(self, locale: Optional[QLocale]) -> QList[QVoice]:
    """
    Calls Qt's 'QList<QVoice> QTextToSpeech::allVoices(const QLocale *locale)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#allVoices

    Parameters
    ----------

    locale : Optional[QLocale]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QVoice]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QVoice> QTextToSpeech::allVoices(const QLocale *locale) const
    address = self.uglySide.call(
        'ritual_ZNK13QTextToSpeech9allVoicesEPK7QLocale',
        self._addressOf(locale),
    )
    from . import QVoice
    return QList[QVoice]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(str, QMap[str, QVariant])
  def setEngine(
      self,
      engine: str,
      params: Optional[QMap[str, QVariant]] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QTextToSpeech::setEngine(const QString &engine, const
    QVariantMap &params)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#setEngine

    Parameters
    ----------

    engine : str
      Passed on as it is: a QString is made of it for the call.

    params : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.
    """
    #  bool QTextToSpeech::setEngine(const QString &engine, const QVariantMap
    #      &params)
    if params is None:
      from ..QtCore import QVariant
      params = QMap[str, QVariant]()
    return self.uglySide.call(
        'ritual_ZN13QTextToSpeech9setEngineERK7QStringRK4QMapIS0_8QVariantE',
        engine, self._valueOf(params),
    )

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QTextToSpeech::setLocale(const QLocale &locale)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QTextToSpeech::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech9setLocaleERK7QLocale',
        self._valueOf(locale),
    )

  @overload(float)
  def setRate(self, rate: float) -> None:
    """
    Calls Qt's 'void QTextToSpeech::setRate(double rate)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#setRate

    Parameters
    ----------

    rate : float
      Passed on as it is.
    """
    #  void QTextToSpeech::setRate(double rate)
    self.uglySide.call('ritual_ZN13QTextToSpeech7setRateEd', rate)

  @overload(float)
  def setPitch(self, pitch: float) -> None:
    """
    Calls Qt's 'void QTextToSpeech::setPitch(double pitch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#setPitch

    Parameters
    ----------

    pitch : float
      Passed on as it is.
    """
    #  void QTextToSpeech::setPitch(double pitch)
    self.uglySide.call('ritual_ZN13QTextToSpeech8setPitchEd', pitch)

  @overload(float)
  def setVolume(self, volume: float) -> None:
    """
    Calls Qt's 'void QTextToSpeech::setVolume(double volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QTextToSpeech::setVolume(double volume)
    self.uglySide.call('ritual_ZN13QTextToSpeech9setVolumeEd', volume)

  @overload(QVoice)
  def setVoice(self, voice: QVoice) -> None:
    """
    Calls Qt's 'void QTextToSpeech::setVoice(const QVoice &voice)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#setVoice

    Parameters
    ----------

    voice : QVoice
      Passed on as a value: Qt reads the C++ QVoice, which stays Python's
      own.
    """
    #  void QTextToSpeech::setVoice(const QVoice &voice)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech8setVoiceERK6QVoice', self._valueOf(voice),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QTextToSpeech::QTextToSpeech(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#QTextToSpeech

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTextToSpeech::QTextToSpeech(QObject *parent)
    self._noteCreation(QTextToSpeech, lambda: Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN13QTextToSpeechC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(str)
  @overload(str, QObject)
  @overload(str, NoneType)
  def __init__(self, engine: str, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QTextToSpeech::QTextToSpeech(const
    QString &engine, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#QTextToSpeech

    Parameters
    ----------

    engine : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTextToSpeech::QTextToSpeech(const QString &engine, QObject *parent)
    self._noteCreation(QTextToSpeech, lambda: Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN13QTextToSpeechC1ERK7QStringP7QObject',
        engine, self._addressOf(parent, 'QObject'),
    ))

  @overload(str, QMap[str, QVariant])
  @overload(str, QMap[str, QVariant], QObject)
  @overload(str, QMap[str, QVariant], NoneType)
  def __init__(
      self,
      engine: str,
      params: QMap[str, QVariant],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTextToSpeech::QTextToSpeech(const
    QString &engine, const QVariantMap &params, QObject *parent)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#QTextToSpeech

    Parameters
    ----------

    engine : str
      Passed on as it is: a QString is made of it for the call.

    params : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTextToSpeech::QTextToSpeech(const QString &engine, const QVariantMap
    #      &params, QObject *parent)
    self._noteCreation(QTextToSpeech, lambda: Rituals.callFrom(
        'QtTextToSpeech',
        'ritual_ZN13QTextToSpeechC1ERK7QStringRK4QMapIS0_8QVariantEP7QObjec'
        't',
        engine, self._valueOf(params), self._addressOf(parent, 'QObject'),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def d_func(self) -> Optional[QTextToSpeechPrivate]:
    """
    Calls Qt's 'QTextToSpeechPrivate *QTextToSpeech::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#d_func

    Returns
    -------

    Optional[QTextToSpeechPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextToSpeechPrivate *QTextToSpeech::d_func()
    address = self.uglySide.call('ritual_ZN13QTextToSpeech6d_funcEv')
    from . import QTextToSpeechPrivate
    return QTextToSpeechPrivate._cuteAt(address)

  @overload(str)
  def say(self, text: str) -> None:
    """
    Calls Qt's 'void QTextToSpeech::say(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#say

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextToSpeech::say(const QString &text)
    self.uglySide.call('ritual_ZN13QTextToSpeech3sayERK7QString', text)

  @overload(str)
  def enqueue(self, text: str) -> int:
    """
    Calls Qt's 'qsizetype QTextToSpeech::enqueue(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#enqueue

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  qsizetype QTextToSpeech::enqueue(const QString &text)
    return self.uglySide.call(
        'ritual_ZN13QTextToSpeech7enqueueERK7QString', text,
    )

  @overload()
  @overload(BoundaryHint)
  def stop(self, boundaryHint: BoundaryHint = BoundaryHint.Default) -> None:
    """
    Calls Qt's 'void QTextToSpeech::stop(QTextToSpeech::BoundaryHint
    boundaryHint)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#stop

    Parameters
    ----------

    boundaryHint : BoundaryHint
      Passed on as its number. May be left out, as in Qt: it is then
      BoundaryHint.Default.
    """
    #  void QTextToSpeech::stop(QTextToSpeech::BoundaryHint boundaryHint)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech4stopENS_12BoundaryHintE',
        boundaryHint.value,
    )

  @overload()
  @overload(BoundaryHint)
  def pause(self, boundaryHint: BoundaryHint = BoundaryHint.Default) -> None:
    """
    Calls Qt's 'void QTextToSpeech::pause(QTextToSpeech::BoundaryHint
    boundaryHint)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#pause

    Parameters
    ----------

    boundaryHint : BoundaryHint
      Passed on as its number. May be left out, as in Qt: it is then
      BoundaryHint.Default.
    """
    #  void QTextToSpeech::pause(QTextToSpeech::BoundaryHint boundaryHint)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech5pauseENS_12BoundaryHintE',
        boundaryHint.value,
    )

  def resume(self) -> None:
    """
    Calls Qt's 'void QTextToSpeech::resume()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#resume
    """
    #  void QTextToSpeech::resume()
    self.uglySide.call('ritual_ZN13QTextToSpeech6resumeEv')

  @overload(str)
  def engineChanged(self, engine: str) -> None:
    """
    Calls Qt's 'void QTextToSpeech::engineChanged(const QString &engine)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#engineChanged

    Parameters
    ----------

    engine : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextToSpeech::engineChanged(const QString &engine)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech13engineChangedERK7QString', engine,
    )

  @overload(State)
  def stateChanged(self, state: State) -> None:
    """
    Calls Qt's 'void QTextToSpeech::stateChanged(QTextToSpeech::State
    state)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#stateChanged

    Parameters
    ----------

    state : State
      Passed on as its number.
    """
    #  void QTextToSpeech::stateChanged(QTextToSpeech::State state)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech12stateChangedENS_5StateE', state.value,
    )

  @overload(ErrorReason, str)
  def errorOccurred(self, error: ErrorReason, errorString: str) -> None:
    """
    Calls Qt's 'void QTextToSpeech::errorOccurred(QTextToSpeech::ErrorReason
    error, const QString &errorString)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#errorOccurred

    Parameters
    ----------

    error : ErrorReason
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextToSpeech::errorOccurred(QTextToSpeech::ErrorReason error,
    #      const QString &errorString)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech13errorOccurredENS_11ErrorReasonERK7QStrin'
        'g',
        error.value, errorString,
    )

  @overload(QLocale)
  def localeChanged(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QTextToSpeech::localeChanged(const QLocale &locale)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#localeChanged

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QTextToSpeech::localeChanged(const QLocale &locale)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech13localeChangedERK7QLocale',
        self._valueOf(locale),
    )

  @overload(float)
  def rateChanged(self, rate: float) -> None:
    """
    Calls Qt's 'void QTextToSpeech::rateChanged(double rate)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#rateChanged

    Parameters
    ----------

    rate : float
      Passed on as it is.
    """
    #  void QTextToSpeech::rateChanged(double rate)
    self.uglySide.call('ritual_ZN13QTextToSpeech11rateChangedEd', rate)

  @overload(float)
  def pitchChanged(self, pitch: float) -> None:
    """
    Calls Qt's 'void QTextToSpeech::pitchChanged(double pitch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#pitchChanged

    Parameters
    ----------

    pitch : float
      Passed on as it is.
    """
    #  void QTextToSpeech::pitchChanged(double pitch)
    self.uglySide.call('ritual_ZN13QTextToSpeech12pitchChangedEd', pitch)

  @overload(float)
  def volumeChanged(self, volume: float) -> None:
    """
    Calls Qt's 'void QTextToSpeech::volumeChanged(double volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#volumeChanged

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QTextToSpeech::volumeChanged(double volume)
    self.uglySide.call('ritual_ZN13QTextToSpeech13volumeChangedEd', volume)

  @overload(QVoice)
  def voiceChanged(self, voice: QVoice) -> None:
    """
    Calls Qt's 'void QTextToSpeech::voiceChanged(const QVoice &voice)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#voiceChanged

    Parameters
    ----------

    voice : QVoice
      Passed on as a value: Qt reads the C++ QVoice, which stays Python's
      own.
    """
    #  void QTextToSpeech::voiceChanged(const QVoice &voice)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech12voiceChangedERK6QVoice',
        self._valueOf(voice),
    )

  @overload(str, int, int, int)
  def sayingWord(self, word: str, id: int, start: int, length: int) -> None:
    """
    Calls Qt's 'void QTextToSpeech::sayingWord(const QString &word, qsizetype
    id, qsizetype start, qsizetype length)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#sayingWord

    Parameters
    ----------

    word : str
      Passed on as it is: a QString is made of it for the call.

    id : int
      Passed on as it is.

    start : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QTextToSpeech::sayingWord(const QString &word, qsizetype id,
    #      qsizetype start, qsizetype length)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech10sayingWordERK7QStringxxx',
        word, id, start, length,
    )

  @overload(int)
  def aboutToSynthesize(self, id: int) -> None:
    """
    Calls Qt's 'void QTextToSpeech::aboutToSynthesize(qsizetype id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeech.html#aboutToSynthesize

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QTextToSpeech::aboutToSynthesize(qsizetype id)
    self.uglySide.call('ritual_ZN13QTextToSpeech17aboutToSynthesizeEx', id)

  @overload(
      str, WAIT['QtPrivate.QSlotObjectBase'], QObject, SynthesizeOverload,
  )
  @overload(
      str, WAIT['QtPrivate.QSlotObjectBase'], NoneType, SynthesizeOverload,
  )
  @overload(str, NoneType, QObject, SynthesizeOverload)
  @overload(str, NoneType, NoneType, SynthesizeOverload)
  def synthesizeImpl(
      self,
      text: str,
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      context: Optional[QObject],
      overload: SynthesizeOverload,
  ) -> None:
    """
    Calls Qt's 'void QTextToSpeech::synthesizeImpl(const QString &text,
    QtPrivate::QSlotObjectBase *slotObj, const QObject *context,
    SynthesizeOverload overload)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#synthesizeImpl

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    overload : SynthesizeOverload
      Passed on as its number.
    """
    #  void QTextToSpeech::synthesizeImpl(const QString &text,
    #      QtPrivate::QSlotObjectBase *slotObj, const QObject *context,
    #      SynthesizeOverload overload)
    self.uglySide.call(
        'ritual_ZN13QTextToSpeech14synthesizeImplERK7QStringPN9QtPrivate15Q'
        'SlotObjectBaseEPK7QObjectNS_18SynthesizeOverloadE',
        text, self._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        self._addressOf(context, 'QObject'), overload.value,
    )

  def findVoices(self, *args: Any) -> QList[QVoice]:
    """
    Gives the voices of the engine that fit every criterion given, as
    Qt's template 'QList<QVoice> QTextToSpeech::findVoices<Args...>(Args
    &&...args) const': 'findVoices(QLocale.Language.English,
    QVoice.Gender.Female)', and 'findVoices()' for every voice. Written by
    hand, in Python as Qt's inline lines, on 'allVoices' and
    'voiceMatches' and no ritual of its own.

    What a criterion is matched to is the type of it, as in C++:

    - a QLocale: the locale of the voice. Qt then asks the engine for
      the voices of that locale alone;
    - a QLocale.Language: the language of that locale;
    - a QLocale.Country, Qt's 'QLocale::Territory': its territory;
    - a QVoice.Gender and a QVoice.Age: the gender and the age;
    - a str: the name, the whole of it;
    - a QRegularExpression: the name, which it has to match somewhere.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#findVoices

    Parameters
    ----------

    *args : Any
      The criteria, in any order, at most one of each type.

    Returns
    -------

    QList[QVoice]
      A new cute list of the voices. Python owns it. It is empty where
      the object has no engine.

    Raises
    ------

    TypeError
      A criterion is of a type Qt matches to nothing of a voice, or two
      are of one type: what the C++ compiler refuses ("Type cannot be
      matched to a QVoice property!", "Using multiple criteria of the
      same type is not supported"). Nothing reaches C++ then.
    """
    from ..QtCore import QLocale
    from . import QVoice
    QTextToSpeech._findVoiceCriteria('findVoices', args)
    #  The voices of the locale given, or of every locale. Qt reads the
    #  locale during the call and keeps nothing of it, so it is handed
    #  over as a value and stays Python's own.
    locale = None
    for arg in args:
      if isinstance(arg, QLocale):
        locale = self._valueOf(arg)
    #  QList<QVoice> QTextToSpeech::allVoices(const QLocale *locale) const
    voices = QList[QVoice]._cuteOwning(self.uglySide.call(
        'ritual_ZNK13QTextToSpeech9allVoicesEPK7QLocale', locale))
    if not args:
      return voices
    return QList[QVoice]([
        voice for voice in voices if self.voiceMatches(voice, *args)])

  @overload(str, object)
  def synthesize(self, text: str, func: Callable) -> None:
    """
    Has the engine make the sound of a text and hand it to a function,
    as Qt's template 'void QTextToSpeech::synthesize<Functor>(const
    QString &text, Functor &&func)', the form without a receiver: it is
    'synthesize(text, None, func)'; see there. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#synthesize
    """
    self.synthesize(text, None, func)

  @overload(str, QObject, object)
  @overload(str, NoneType, object)
  def synthesize(
      self,
      text: str,
      receiver: Optional[QObject],
      func: Callable,
  ) -> None:
    """
    Has the engine make the sound of a text and hand it to a function, as
    Qt's template 'void QTextToSpeech::synthesize<Functor>(const QString
    &text, const QObject *receiver, Functor &&func)':
    'tts.synthesize("Hello", receiver, lambda buffer: ...)'. Written by
    hand, on a ritual written by hand, which calls Qt's template with a
    functor of C++ around the function.

    The sound comes in pieces, and Qt calls the function with each, in
    the thread of the receiver, or of this object without one. What the
    function is handed goes by how many arguments it takes, where C++
    goes by their types:

    - two (or any number): the QAudioFormat of the piece and its bytes,
      a QByteArray;
    - one: the piece as a QAudioBuffer, made of the two as Qt makes it;
    - none: nothing, as Qt calls a functor of C++ that takes nothing.

    Each is a copy of Python's own, which the function may keep. What
    the function raises is raised where Python was, by
    'Rituals.keepException', and it is not called again while that is
    still to be raised.

    Python holds the function as long as Qt holds its functor: until the
    engine is done with the text and those enqueued after it, until the
    next 'synthesize', or, where the receiver is removed first, as long
    as the object lives, without calling it.

    As in C++ with Qt 6.12.0: a 'synthesize' that comes while the engine
    is still at the text of another puts its text after that one, and
    its function takes the pieces of both from then on; and Qt hands
    every piece once more than before, to it and to the function of
    every later 'synthesize' of this object.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeech.html#synthesize

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object: the function is then called in the thread of this object.

    func : Callable
      Any function of Python taking two arguments, one or none.

    Raises
    ------

    TypeException
      'func' cannot be called.

    TypeError
      'func' cannot be called with two arguments, with one or with none,
      which the C++ compiler refuses ("Incompatible functor signature,
      must be either (QAudioFormat, QByteArray) or (QAudioBuffer)!").
      Neither reaches C++.
    """
    import ctypes
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(func):
      raise TypeException('func', func, Callable)
    count = QTextToSpeech._countSynthesizeTaken(func)
    context = self._addressOf(receiver, 'QObject')
    hold = QTextToSpeech._getSynthesizeHold()
    key = next(hold[3])
    hold[2][key] = (func, count)
    try:
      self.uglySide.call(
          'ritual_cute_text_to_speech_synthesize', text, context,
          ctypes.cast(hold[0], ctypes.c_void_p).value,
          ctypes.cast(hold[1], ctypes.c_void_p).value,
          key, 1 if count == 1 else 0)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        hold[2].pop(key, None)
      raise

  @staticmethod
  def _countSynthesizeTaken(func: Callable) -> int:
    """
    Gives how many of the two things Qt hands a function of 'synthesize'
    it takes, 2, 1 or 0: as many as it has parameters taken by place, 2
    for one taking any number, and 2 for one Python cannot read the
    parameters of, as a function of C. Written by hand.

    Raises
    ------

    TypeError
      The function cannot be called with two arguments, one or none: it
      needs more than two, or one by its name.
    """
    import inspect
    try:
      parameters = [*inspect.signature(func).parameters.values()]
    except (TypeError, ValueError):
      return 2
    taken, needed, named = 0, 0, False
    for parameter in parameters:
      free = parameter.default is parameter.empty
      if parameter.kind == parameter.VAR_POSITIONAL:
        taken = 2
      elif parameter.kind == parameter.KEYWORD_ONLY:
        #  Qt hands nothing over by a name: the function needs this one
        #  or does without it.
        named = named or free
      elif parameter.kind != parameter.VAR_KEYWORD:
        taken += 1
        needed += 1 if free else 0
    if named or needed > 2:
      infoSpec = """Qt's 'QTextToSpeech::synthesize' takes a function of
      two arguments, a QAudioFormat and a QByteArray, of one, a
      QAudioBuffer, or of none, not %r, which needs other arguments."""
      raise TypeError(' '.join((infoSpec % (func,)).split()))
    return min(taken, 2)

  @staticmethod
  def _getSynthesizeHold() -> list:
    """Gives what 'synthesize' holds, made at the first call and kept as
    long as the program runs, as C++ keeps only the addresses of the
    first two: the function of C Qt calls with a piece of sound, the one
    it calls when it lets go of a function, the functions of Python Qt
    may still call, by key, and the counter the keys come from. Written
    by hand."""
    import ctypes
    import itertools
    kept = QTextToSpeech._getSynthesizeHold.__dict__
    found = kept.get('hold', None)
    if found is None:
      callType = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
      dropType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      made = [
          callType(QTextToSpeech._callSynthesized),
          dropType(QTextToSpeech._dropSynthesized), dict(),
          itertools.count(1)]
      #  This function's own dictionary holds it. 'setdefault' keeps the
      #  first one made and gives that one to everyone, also where two
      #  threads come here at once: no function of C goes while Qt may
      #  hold its address.
      found = kept.setdefault('hold', made)
    return found

  @staticmethod
  def _callSynthesized(key: int, first: int, second: int) -> None:
    """Calls for Qt the function 'synthesize' holds under a key, with a
    piece of sound: 'first' and 'second' are where the copies lie that
    the ritual made for Python, of the QAudioFormat and the QByteArray,
    or of the QAudioBuffer and nothing. They are Python's own from here,
    handed on or not. Whatever is raised is kept by
    'Rituals.keepException'. Written by hand."""
    try:
      from ..QtCore import QByteArray
      from ..QtMultimedia import QAudioBuffer, QAudioFormat
      if second:
        given = (
            QAudioFormat._cuteOwning(first), QByteArray._cuteOwning(second))
      else:
        given = (QAudioBuffer._cuteOwning(first),)
      link = QTextToSpeech._getSynthesizeHold()[2].get(key, None)
      if link is None or Rituals.hasKeptException():
        return
      function, count = link
      function(*given[:count])
    except BaseException as exception:
      Rituals.keepException(exception)

  @staticmethod
  def _dropSynthesized(key: int) -> None:
    """Lets go of the function 'synthesize' holds under a key, when Qt
    lets go of its functor. Written by hand."""
    QTextToSpeech._getSynthesizeHold()[2].pop(key, None)

  def voiceMatches(self, voice: QVoice, *args: Any) -> bool:
    """
    Says whether a voice fits every criterion given, as Qt's template
    'bool QTextToSpeech::voiceMatches<Arg0, Args...>(const QVoice &voice,
    Arg0 &&arg0, Args &&...args) const', the inner step of 'findVoices':
    'voiceMatches(voice, QVoice.Age.Adult, "Bob")'. Written by hand, in
    Python as Qt's inline lines, on the cute functions of QVoice and
    QLocale and no ritual of its own.

    What a criterion is matched to is the type of it; see 'findVoices'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeech.html#voiceMatches

    Parameters
    ----------

    voice : QVoice
      The voice.

    *args : Any
      The criteria, at least one, in any order, at most one of each type.

    Raises
    ------

    TypeException
      'voice' is no QVoice.

    TypeError
      No criterion is given, one is of a type Qt matches to nothing of a
      voice, or two are of one type: what the C++ compiler refuses.
    """
    from worktoy.waitaminute import TypeException
    from . import QVoice
    if not isinstance(voice, QVoice):
      raise TypeException('voice', voice, QVoice)
    kinds = QTextToSpeech._findVoiceCriteria('voiceMatches', args)
    if not kinds:
      infoSpec = """Qt's 'QTextToSpeech::voiceMatches' takes a voice and
      at least one criterion to match it to."""
      raise TypeError(' '.join(infoSpec.split()))
    for kind, arg in zip(kinds, args):
      if kind == 'QLocale':
        matches = voice.locale() == arg
      elif kind == 'QLocale::Language':
        matches = voice.locale().language() == arg
      elif kind == 'QLocale::Territory':
        matches = voice.locale().territory() == arg
      elif kind == 'QVoice::Gender':
        matches = voice.gender() == arg
      elif kind == 'QVoice::Age':
        matches = voice.age() == arg
      elif kind == 'QString':
        matches = voice.name() == arg
      else:
        matches = arg.match(voice.name()).hasMatch()
      if not matches:
        return False
    return True

  @staticmethod
  def _findVoiceCriteria(taker: str, args: tuple) -> List[str]:
    """
    Gives, for each criterion of 'findVoices' and 'voiceMatches', the
    type of C++ it stands for, which says what of a voice it is matched
    to. Written by hand.

    Raises
    ------

    TypeError
      A criterion is of a type Qt matches to nothing of a voice, or two
      are of one type, which the C++ compiler refuses.
    """
    from ..QtCore import QLocale, QRegularExpression
    from . import QVoice
    known = (
        (QLocale, 'QLocale'), (QLocale.Language, 'QLocale::Language'),
        (QLocale.Country, 'QLocale::Territory'),
        (QVoice.Gender, 'QVoice::Gender'), (QVoice.Age, 'QVoice::Age'),
        (str, 'QString'), (QRegularExpression, 'QRegularExpression'))
    kinds = []  # type: List[str]
    for arg in args:
      for cls, kind in known:
        if isinstance(arg, cls):
          break
      else:
        infoSpec = """Qt's 'QTextToSpeech::%s' cannot match a '%s' to a
        property of a voice. It takes a QLocale, a QLocale.Language, a
        QLocale.Country (Qt's Territory), a QVoice.Gender, a QVoice.Age,
        a str for the name and a QRegularExpression."""
        info = infoSpec % (taker, type(arg).__name__)
        raise TypeError(' '.join(info.split()))
      if kind in kinds:
        infoSpec = """Qt's 'QTextToSpeech::%s' takes one criterion of a
        type, not two of '%s'."""
        raise TypeError(' '.join((infoSpec % (taker, kind)).split()))
      kinds.append(kind)
    return kinds
