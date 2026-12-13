"""
QTextToSpeechEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTextToSpeech/qtexttospeechengine.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QTextToSpeech, QVoice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QLocale, QMetaObject, QVariant
  from ..QtMultimedia import QAudioFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioFormat = WAIT['QAudioFormat']
  QByteArray = WAIT['QByteArray']
  QLocale = WAIT['QLocale']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextToSpeechEngine(QObject):
  """
  The cute side of Qt's QTextToSpeechEngine: a plain Python object standing
  in front of one C++ QTextToSpeechEngine.

  It is built on the cute 'QObject', as Qt's QTextToSpeechEngine is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextToSpeechEngine that has a ritual and that
  Python can call so far, 29 names in all: 'metaObject', 'tr',
  'capabilities', 'availableLocales', 'availableVoices', 'say', 'synthesize',
  'stop', 'pause', 'resume', 'rate', 'setRate', 'pitch', 'setPitch',
  'locale', 'setLocale', 'volume', 'setVolume', 'voice', 'setVoice', 'state',
  'errorReason', 'errorString', 'createVoice', 'voiceData', 'stateChanged',
  'errorOccurred', 'sayingWord', 'synthesized'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTextToSpeechEngine::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QTextToSpeechEngine::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QTextToSpeechEngine::~QTextToSpeechEngine()': the destructor:
    Python never removes a C++ QTextToSpeechEngine.

  What has no ritual
  ------------------

  2 of the 35 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QTextToSpeechEngine is created by 'QTextToSpeechEngine(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextToSpeechEngine.
  - Qt tells when it has removed the C++ QTextToSpeechEngine. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QTextToSpeechEngine::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#tr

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
    #  QString QTextToSpeechEngine::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN19QTextToSpeechEngine2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str, QLocale, QVoice.Gender, QVoice.Age, QVariant)
  def createVoice(
      name: str,
      locale: QLocale,
      gender: QVoice.Gender,
      age: QVoice.Age,
      data: QVariant,
  ) -> QVoice:
    """
    Calls Qt's 'QVoice QTextToSpeechEngine::createVoice(const QString &name,
    const QLocale &locale, QVoice::Gender gender, QVoice::Age age, const
    QVariant &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#createVoice

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    gender : QVoice.Gender
      Passed on as its number.

    age : QVoice.Age
      Passed on as its number.

    data : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVoice
      A new cute QVoice around the copy Qt gave back. Python owns it.
    """
    #  QVoice QTextToSpeechEngine::createVoice(const QString &name, const
    #      QLocale &locale, QVoice::Gender gender, QVoice::Age age, const
    #      QVariant &data)
    address = Rituals.callFrom(
        'QtTextToSpeech',
        'ritual_ZN19QTextToSpeechEngine11createVoiceERK7QStringRK7QLocaleN6'
        'QVoice6GenderENS6_3AgeERK8QVariant',
        name, CuteMixin._valueOf(locale), gender.value, age.value,
        CuteMixin._valueOf(data),
    )
    return QVoice._cuteOwning(address)

  @staticmethod
  @overload(QVoice)
  def voiceData(voice: QVoice) -> QVariant:
    """
    Calls Qt's 'QVariant QTextToSpeechEngine::voiceData(const QVoice
    &voice)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#voiceData

    Parameters
    ----------

    voice : QVoice
      Passed on as a value: Qt reads the C++ QVoice, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QTextToSpeechEngine::voiceData(const QVoice &voice)
    address = Rituals.callFrom(
        'QtTextToSpeech',
        'ritual_ZN19QTextToSpeechEngine9voiceDataERK6QVoice',
        CuteMixin._valueOf(voice),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextToSpeechEngine'
  #  The signals Qt declares in QTextToSpeechEngine, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'stateChanged', 'errorOccurred', 'sayingWord', 'synthesized',
  )

  #  A C++ QTextToSpeechEngine Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTextToSpeechEngine'

  #  The functions Qt calls itself that QTextToSpeechEngine is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'capabilities': (
          ('_ZNK19QTextToSpeechEngine12capabilitiesEv',
           ('int', 'flags', 'QtTextToSpeech:QTextToSpeech.Capability'),
           ()),
      ),
      'availableLocales': (
          ('_ZNK19QTextToSpeechEngine16availableLocalesEv',
           ('address', 'list', 'QList|QtCore:QLocale'),
           ()),
      ),
      'availableVoices': (
          ('_ZNK19QTextToSpeechEngine15availableVoicesEv',
           ('address', 'list', 'QList|QtTextToSpeech:QVoice'),
           ()),
      ),
      'say': (
          ('_ZN19QTextToSpeechEngine3sayERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'synthesize': (
          ('_ZN19QTextToSpeechEngine10synthesizeERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'stop': (
          ('_ZN19QTextToSpeechEngine4stopEN13QTextToSpeech12BoundaryHintE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtTextToSpeech:QTextToSpeech.BoundaryHint'),
           )),
      ),
      'pause': (
          ('_ZN19QTextToSpeechEngine5pauseEN13QTextToSpeech12BoundaryHintE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtTextToSpeech:QTextToSpeech.BoundaryHint'),
           )),
      ),
      'resume': (
          ('_ZN19QTextToSpeechEngine6resumeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'rate': (
          ('_ZNK19QTextToSpeechEngine4rateEv',
           ('double', 'number', ''),
           ()),
      ),
      'setRate': (
          ('_ZN19QTextToSpeechEngine7setRateEd',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'pitch': (
          ('_ZNK19QTextToSpeechEngine5pitchEv',
           ('double', 'number', ''),
           ()),
      ),
      'setPitch': (
          ('_ZN19QTextToSpeechEngine8setPitchEd',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'locale': (
          ('_ZNK19QTextToSpeechEngine6localeEv',
           ('address', 'value', 'QtCore:QLocale'),
           ()),
      ),
      'setLocale': (
          ('_ZN19QTextToSpeechEngine9setLocaleERK7QLocale',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QLocale'),
           )),
      ),
      'volume': (
          ('_ZNK19QTextToSpeechEngine6volumeEv',
           ('double', 'number', ''),
           ()),
      ),
      'setVolume': (
          ('_ZN19QTextToSpeechEngine9setVolumeEd',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'voice': (
          ('_ZNK19QTextToSpeechEngine5voiceEv',
           ('address', 'value', 'QtTextToSpeech:QVoice'),
           ()),
      ),
      'setVoice': (
          ('_ZN19QTextToSpeechEngine8setVoiceERK6QVoice',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtTextToSpeech:QVoice'),
           )),
      ),
      'state': (
          ('_ZNK19QTextToSpeechEngine5stateEv',
           ('int', 'enum', 'QtTextToSpeech:QTextToSpeech.State'),
           ()),
      ),
      'errorReason': (
          ('_ZNK19QTextToSpeechEngine11errorReasonEv',
           ('int', 'enum', 'QtTextToSpeech:QTextToSpeech.ErrorReason'),
           ()),
      ),
      'errorString': (
          ('_ZNK19QTextToSpeechEngine11errorStringEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTextToSpeechEngine::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTextToSpeechEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QTextToSpeechEngine10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def capabilities(self) -> QTextToSpeech.Capabilities:
    """
    Calls Qt's 'QTextToSpeech::Capabilities
    QTextToSpeechEngine::capabilities() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#capabilities

    Returns
    -------

    QTextToSpeech.Capabilities
      The value standing for the combination Qt gave back.
    """
    #  QTextToSpeech::Capabilities QTextToSpeechEngine::capabilities() const
    ritual = 'ritual_ZNK19QTextToSpeechEngine12capabilitiesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QTextToSpeechEngine12capabilitiesEv'
    return QTextToSpeech.Capabilities(self.uglySide.call(ritual))

  @AbstractCute
  def availableLocales(self) -> QList[QLocale]:
    """
    Qt's 'QList<QLocale> QTextToSpeechEngine::availableLocales() const', an
    abstract method: a class built on QTextToSpeechEngine writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#availableLocales

    Returns
    -------

    QList[QLocale]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().availableLocales()': Qt has no
      'availableLocales' of its own to run.
    """
    #  QList<QLocale> QTextToSpeechEngine::availableLocales() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'availableLocales' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK19QTextToSpeechEngine16availableLocalesEv',
    )
    from ..QtCore import QLocale
    return QList[QLocale]._cuteOwning(address)

  @AbstractCute
  def availableVoices(self) -> QList[QVoice]:
    """
    Qt's 'QList<QVoice> QTextToSpeechEngine::availableVoices() const', an
    abstract method: a class built on QTextToSpeechEngine writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#availableVoices

    Returns
    -------

    QList[QVoice]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().availableVoices()': Qt has no
      'availableVoices' of its own to run.
    """
    #  QList<QVoice> QTextToSpeechEngine::availableVoices() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'availableVoices' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK19QTextToSpeechEngine15availableVoicesEv',
    )
    return QList[QVoice]._cuteOwning(address)

  @AbstractCute
  def rate(self) -> float:
    """
    Qt's 'double QTextToSpeechEngine::rate() const', an abstract method: a
    class built on QTextToSpeechEngine writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#rate

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().rate()': Qt has no 'rate' of its own
      to run.
    """
    #  double QTextToSpeechEngine::rate() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'rate' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK19QTextToSpeechEngine4rateEv')

  @AbstractCute
  def pitch(self) -> float:
    """
    Qt's 'double QTextToSpeechEngine::pitch() const', an abstract method: a
    class built on QTextToSpeechEngine writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#pitch

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().pitch()': Qt has no 'pitch' of its own
      to run.
    """
    #  double QTextToSpeechEngine::pitch() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'pitch' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK19QTextToSpeechEngine5pitchEv')

  @AbstractCute
  def locale(self) -> QLocale:
    """
    Qt's 'QLocale QTextToSpeechEngine::locale() const', an abstract method: a
    class built on QTextToSpeechEngine writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().locale()': Qt has no 'locale' of its
      own to run.
    """
    #  QLocale QTextToSpeechEngine::locale() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'locale' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK19QTextToSpeechEngine6localeEv')
    from ..QtCore import QLocale
    return QLocale._cuteOwning(address)

  @AbstractCute
  def volume(self) -> float:
    """
    Qt's 'double QTextToSpeechEngine::volume() const', an abstract method: a
    class built on QTextToSpeechEngine writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#volume

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().volume()': Qt has no 'volume' of its
      own to run.
    """
    #  double QTextToSpeechEngine::volume() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'volume' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK19QTextToSpeechEngine6volumeEv')

  @AbstractCute
  def voice(self) -> QVoice:
    """
    Qt's 'QVoice QTextToSpeechEngine::voice() const', an abstract method: a
    class built on QTextToSpeechEngine writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#voice

    Returns
    -------

    QVoice
      A new cute QVoice around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().voice()': Qt has no 'voice' of its own
      to run.
    """
    #  QVoice QTextToSpeechEngine::voice() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'voice' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK19QTextToSpeechEngine5voiceEv')
    return QVoice._cuteOwning(address)

  @AbstractCute
  def state(self) -> QTextToSpeech.State:
    """
    Qt's 'QTextToSpeech::State QTextToSpeechEngine::state() const', an
    abstract method: a class built on QTextToSpeechEngine writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#state

    Returns
    -------

    QTextToSpeech.State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QTextToSpeech.State(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().state()': Qt has no 'state' of its own
      to run.
    """
    #  QTextToSpeech::State QTextToSpeechEngine::state() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'state' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QTextToSpeech.State(self.uglySide.call(
        'ritual_ZNK19QTextToSpeechEngine5stateEv',
    ))

  @AbstractCute
  def errorReason(self) -> QTextToSpeech.ErrorReason:
    """
    Qt's 'QTextToSpeech::ErrorReason QTextToSpeechEngine::errorReason()
    const', an abstract method: a class built on QTextToSpeechEngine writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#errorReason

    Returns
    -------

    QTextToSpeech.ErrorReason
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QTextToSpeech.ErrorReason(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().errorReason()': Qt has no
      'errorReason' of its own to run.
    """
    #  QTextToSpeech::ErrorReason QTextToSpeechEngine::errorReason() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'errorReason' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QTextToSpeech.ErrorReason(self.uglySide.call(
        'ritual_ZNK19QTextToSpeechEngine11errorReasonEv',
    ))

  @AbstractCute
  def errorString(self) -> str:
    """
    Qt's 'QString QTextToSpeechEngine::errorString() const', an abstract
    method: a class built on QTextToSpeechEngine writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#errorString

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().errorString()': Qt has no
      'errorString' of its own to run.
    """
    #  QString QTextToSpeechEngine::errorString() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'errorString' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK19QTextToSpeechEngine11errorStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  @AbstractCute
  def setRate(self, rate: float) -> bool:
    """
    Qt's 'bool QTextToSpeechEngine::setRate(double rate)', an abstract
    method: a class built on QTextToSpeechEngine writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#setRate

    Parameters
    ----------

    rate : float
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().setRate(rate)': Qt has no 'setRate' of
      its own to run.
    """
    #  bool QTextToSpeechEngine::setRate(double rate)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'setRate' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine7setRateEd', rate,
    )

  @overload(float)
  @AbstractCute
  def setPitch(self, pitch: float) -> bool:
    """
    Qt's 'bool QTextToSpeechEngine::setPitch(double pitch)', an abstract
    method: a class built on QTextToSpeechEngine writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#setPitch

    Parameters
    ----------

    pitch : float
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().setPitch(pitch)': Qt has no 'setPitch'
      of its own to run.
    """
    #  bool QTextToSpeechEngine::setPitch(double pitch)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'setPitch' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine8setPitchEd', pitch,
    )

  @overload(QLocale)
  @AbstractCute
  def setLocale(self, locale: QLocale) -> bool:
    """
    Qt's 'bool QTextToSpeechEngine::setLocale(const QLocale &locale)', an
    abstract method: a class built on QTextToSpeechEngine writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#setLocale

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().setLocale(locale)': Qt has no
      'setLocale' of its own to run.
    """
    #  bool QTextToSpeechEngine::setLocale(const QLocale &locale)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'setLocale' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine9setLocaleERK7QLocale',
        self._valueOf(locale),
    )

  @overload(float)
  @AbstractCute
  def setVolume(self, volume: float) -> bool:
    """
    Qt's 'bool QTextToSpeechEngine::setVolume(double volume)', an abstract
    method: a class built on QTextToSpeechEngine writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().setVolume(volume)': Qt has no
      'setVolume' of its own to run.
    """
    #  bool QTextToSpeechEngine::setVolume(double volume)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'setVolume' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine9setVolumeEd', volume,
    )

  @overload(QVoice)
  @AbstractCute
  def setVoice(self, voice: QVoice) -> bool:
    """
    Qt's 'bool QTextToSpeechEngine::setVoice(const QVoice &voice)', an
    abstract method: a class built on QTextToSpeechEngine writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#setVoice

    Parameters
    ----------

    voice : QVoice
      Passed on as a value: Qt reads the C++ QVoice, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().setVoice(voice)': Qt has no 'setVoice'
      of its own to run.
    """
    #  bool QTextToSpeechEngine::setVoice(const QVoice &voice)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'setVoice' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine8setVoiceERK6QVoice',
        self._valueOf(voice),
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
    Calls Qt's 'QTextToSpeechEngine::QTextToSpeechEngine(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#QTextToSpeechEngine

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTextToSpeechEngine::QTextToSpeechEngine(QObject *parent)
    self._noteCreation(QTextToSpeechEngine, lambda: Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN19QTextToSpeechEngineC1EP7QObject',
        self._addressOf(parent),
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

  @overload(str)
  @AbstractCute
  def say(self, text: str) -> None:
    """
    Qt's 'void QTextToSpeechEngine::say(const QString &text)', an abstract
    method: a class built on QTextToSpeechEngine writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#say

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().say(text)': Qt has no 'say' of its own
      to run.
    """
    #  void QTextToSpeechEngine::say(const QString &text)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'say' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN19QTextToSpeechEngine3sayERK7QString', text)

  @overload(str)
  @AbstractCute
  def synthesize(self, text: str) -> None:
    """
    Qt's 'void QTextToSpeechEngine::synthesize(const QString &text)', an
    abstract method: a class built on QTextToSpeechEngine writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#synthesize

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().synthesize(text)': Qt has no
      'synthesize' of its own to run.
    """
    #  void QTextToSpeechEngine::synthesize(const QString &text)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'synthesize' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine10synthesizeERK7QString', text,
    )

  @overload(QTextToSpeech.BoundaryHint)
  @AbstractCute
  def stop(self, boundaryHint: QTextToSpeech.BoundaryHint) -> None:
    """
    Qt's 'void QTextToSpeechEngine::stop(QTextToSpeech::BoundaryHint
    boundaryHint)', an abstract method: a class built on QTextToSpeechEngine
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#stop

    Parameters
    ----------

    boundaryHint : QTextToSpeech.BoundaryHint
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().stop(boundaryHint)': Qt has no 'stop'
      of its own to run.
    """
    #  void QTextToSpeechEngine::stop(QTextToSpeech::BoundaryHint
    #      boundaryHint)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'stop' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine4stopEN13QTextToSpeech12BoundaryHint'
        'E',
        boundaryHint.value,
    )

  @overload(QTextToSpeech.BoundaryHint)
  @AbstractCute
  def pause(self, boundaryHint: QTextToSpeech.BoundaryHint) -> None:
    """
    Qt's 'void QTextToSpeechEngine::pause(QTextToSpeech::BoundaryHint
    boundaryHint)', an abstract method: a class built on QTextToSpeechEngine
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#pause

    Parameters
    ----------

    boundaryHint : QTextToSpeech.BoundaryHint
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().pause(boundaryHint)': Qt has no
      'pause' of its own to run.
    """
    #  void QTextToSpeechEngine::pause(QTextToSpeech::BoundaryHint
    #      boundaryHint)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'pause' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine5pauseEN13QTextToSpeech12BoundaryHin'
        'tE',
        boundaryHint.value,
    )

  @AbstractCute
  def resume(self) -> None:
    """
    Qt's 'void QTextToSpeechEngine::resume()', an abstract method: a class
    built on QTextToSpeechEngine writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtexttospeechengine.html#resume

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QTextToSpeechEngine, as 'super().resume()': Qt has no 'resume' of its
      own to run.
    """
    #  void QTextToSpeechEngine::resume()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QTextToSpeechEngine has no 'resume' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN19QTextToSpeechEngine6resumeEv')

  @overload(QTextToSpeech.State)
  def stateChanged(self, state: QTextToSpeech.State) -> None:
    """
    Calls Qt's 'void QTextToSpeechEngine::stateChanged(QTextToSpeech::State
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#stateChanged

    Parameters
    ----------

    state : QTextToSpeech.State
      Passed on as its number.
    """
    #  void QTextToSpeechEngine::stateChanged(QTextToSpeech::State state)
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine12stateChangedEN13QTextToSpeech5Stat'
        'eE',
        state.value,
    )

  @overload(QTextToSpeech.ErrorReason, str)
  def errorOccurred(
      self,
      error: QTextToSpeech.ErrorReason,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QTextToSpeechEngine::errorOccurred(QTextToSpeech::ErrorReason error,
    const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#errorOccurred

    Parameters
    ----------

    error : QTextToSpeech.ErrorReason
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextToSpeechEngine::errorOccurred(QTextToSpeech::ErrorReason
    #      error, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine13errorOccurredEN13QTextToSpeech11Er'
        'rorReasonERK7QString',
        error.value, errorString,
    )

  @overload(str, int, int)
  def sayingWord(self, word: str, start: int, length: int) -> None:
    """
    Calls Qt's 'void QTextToSpeechEngine::sayingWord(const QString &word,
    qsizetype start, qsizetype length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#sayingWord

    Parameters
    ----------

    word : str
      Passed on as it is: a QString is made of it for the call.

    start : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QTextToSpeechEngine::sayingWord(const QString &word, qsizetype
    #      start, qsizetype length)
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine10sayingWordERK7QStringxx',
        word, start, length,
    )

  @overload(QAudioFormat, QByteArray)
  def synthesized(self, format: QAudioFormat, data: QByteArray) -> None:
    """
    Calls Qt's 'void QTextToSpeechEngine::synthesized(const QAudioFormat
    &format, const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttospeechengine.html#synthesized

    Parameters
    ----------

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QTextToSpeechEngine::synthesized(const QAudioFormat &format,
    #      const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN19QTextToSpeechEngine11synthesizedERK12QAudioFormatRK10QB'
        'yteArray',
        self._valueOf(format), self._valueOf(data),
    )
