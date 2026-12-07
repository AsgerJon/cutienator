"""
QAudioSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qaudiosource.h, Qt 6.12.0. Changes made here are lost, save
#  '_dropStart', '_getStartHold', '_handSamples', 'startABIImpl',
#  'startImpl', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QAudio

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional

  from ..QtCore import QIODevice, QMetaObject
  from . import QAudioDevice, QAudioFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioFormat = WAIT['QAudioFormat']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioSource(QObject):
  """
  The cute side of Qt's QAudioSource: a plain Python object standing in front
  of one C++ QAudioSource.

  It is built on the cute 'QObject', as Qt's QAudioSource is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioSource that has a ritual and that Python can
  call so far, 26 names in all: 'metaObject', 'tr', 'isNull', 'format',
  'start', 'stop', 'reset', 'suspend', 'resume', 'setBufferSize',
  'bufferSize', 'setBufferFrameCount', 'bufferFrameCount',
  'setNativePeriodFrameCount', 'nativePeriodFrameCount', 'bytesAvailable',
  'framesAvailable', 'setVolume', 'volume', 'processedUSecs', 'elapsedUSecs',
  'error', 'state', 'stateChanged', 'startImpl', 'startABIImpl'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAudioSource that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAudioSource::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QAudioSource::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAudioSource::~QAudioSource()': the destructor: Python never
    removes a C++ QAudioSource.

  What has no ritual
  ------------------

  4 of the 37 functions Qt declares: 2 not a gap; 2 forbidden. Its 2
  templates, the form of 'start' taking a functor and its inner step
  'startImpl', have one ritual written by hand, which 'startImpl' calls;
  'start' takes no function of Python yet.

  What to expect
  --------------

  - The C++ QAudioSource is created at the first use, not by
    'QAudioSource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioSource.
  - Qt tells when it has removed the C++ QAudioSource. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'startABIImpl' is written by hand, on a ritual written by hand
    that calls it: any function of Python taking one argument is taken,
    as 'startABIImpl(function)', and Qt's variant made of it holds the
    functor of the type of sample the format of the source names. It is
    then called and held as the function of 'startImpl'.
  - Qt's template taking a functor, 'startImpl', is written by hand, on a
    ritual written by hand: any function of Python taking one argument is
    taken, as 'startImpl(function)', as the functor of the type of sample
    the format of the source names. Qt calls it on its audio thread with a
    'memoryview' of a copy of the samples, which cannot be written and may
    be kept. Python holds the function as long as Qt holds its functor, and
    what it raises is kept and raised where Python next comes back from Qt.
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
    Calls Qt's 'QString QAudioSource::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#tr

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
    #  QString QAudioSource::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN12QAudioSource2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioSource'
  #  The signals Qt declares in QAudioSource, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('stateChanged',)

  #  A C++ QAudioSource Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioSource'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioSource, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QPlatformAudioSource]:
    """
    Reads Qt's data member 'QPlatformAudioSource * QAudioSource::d'.
    """
    #  reads the data member QPlatformAudioSource * QAudioSource::d
    address = self.uglySide.call('ritual_get_12QAudioSource1d')
    from . import QPlatformAudioSource
    return QPlatformAudioSource._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAudioSource::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAudioSource::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QAudioSource10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QAudioSource::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#isNull
    """
    #  bool QAudioSource::isNull() const
    return self.uglySide.call('ritual_ZNK12QAudioSource6isNullEv')

  def format(self) -> QAudioFormat:
    """
    Calls Qt's 'QAudioFormat QAudioSource::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#format

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  QAudioFormat QAudioSource::format() const
    address = self.uglySide.call('ritual_ZNK12QAudioSource6formatEv')
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  def bufferSize(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSource::bufferSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#bufferSize
    """
    #  qsizetype QAudioSource::bufferSize() const
    return self.uglySide.call('ritual_ZNK12QAudioSource10bufferSizeEv')

  def bufferFrameCount(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSource::bufferFrameCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#bufferFrameCount
    """
    #  qsizetype QAudioSource::bufferFrameCount() const
    return self.uglySide.call('ritual_ZNK12QAudioSource16bufferFrameCountEv')

  def nativePeriodFrameCount(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSource::nativePeriodFrameCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiosource.html#nativePeriodFrameCount
    """
    #  qsizetype QAudioSource::nativePeriodFrameCount() const
    return self.uglySide.call(
        'ritual_ZNK12QAudioSource22nativePeriodFrameCountEv',
    )

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSource::bytesAvailable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#bytesAvailable
    """
    #  qsizetype QAudioSource::bytesAvailable() const
    return self.uglySide.call('ritual_ZNK12QAudioSource14bytesAvailableEv')

  def framesAvailable(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSource::framesAvailable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#framesAvailable
    """
    #  qsizetype QAudioSource::framesAvailable() const
    return self.uglySide.call('ritual_ZNK12QAudioSource15framesAvailableEv')

  def volume(self) -> float:
    """
    Calls Qt's 'qreal QAudioSource::volume() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#volume
    """
    #  qreal QAudioSource::volume() const
    return self.uglySide.call('ritual_ZNK12QAudioSource6volumeEv')

  def processedUSecs(self) -> int:
    """
    Calls Qt's 'qint64 QAudioSource::processedUSecs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#processedUSecs
    """
    #  qint64 QAudioSource::processedUSecs() const
    return self.uglySide.call('ritual_ZNK12QAudioSource14processedUSecsEv')

  def elapsedUSecs(self) -> int:
    """
    Calls Qt's 'qint64 QAudioSource::elapsedUSecs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#elapsedUSecs
    """
    #  qint64 QAudioSource::elapsedUSecs() const
    return self.uglySide.call('ritual_ZNK12QAudioSource12elapsedUSecsEv')

  def error(self) -> QAudio.Error:
    """
    Calls Qt's 'QtAudio::Error QAudioSource::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#error

    Returns
    -------

    QAudio.Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAudio.Error(number)'
      gives.
    """
    #  QtAudio::Error QAudioSource::error() const
    return QAudio.Error(self.uglySide.call(
        'ritual_ZNK12QAudioSource5errorEv',
    ))

  def state(self) -> QAudio.State:
    """
    Calls Qt's 'QtAudio::State QAudioSource::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#state

    Returns
    -------

    QAudio.State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAudio.State(number)'
      gives.
    """
    #  QtAudio::State QAudioSource::state() const
    return QAudio.State(self.uglySide.call(
        'ritual_ZNK12QAudioSource5stateEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QPlatformAudioSource) -> None:
    """
    Writes Qt's data member 'QPlatformAudioSource * QAudioSource::d'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlatformAudioSource
    if not isinstance(value, (QPlatformAudioSource, NoneType)):
      raise TypeException('d', value, QPlatformAudioSource, NoneType)
    #  writes the data member QPlatformAudioSource * QAudioSource::d
    self.uglySide.call('ritual_set_12QAudioSource1d', self._addressOf(value))

  @overload(int)
  def setBufferSize(self, bytes: int) -> None:
    """
    Calls Qt's 'void QAudioSource::setBufferSize(qsizetype bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#setBufferSize

    Parameters
    ----------

    bytes : int
      Passed on as it is.
    """
    #  void QAudioSource::setBufferSize(qsizetype bytes)
    self.uglySide.call('ritual_ZN12QAudioSource13setBufferSizeEx', bytes)

  @overload(int)
  def setBufferFrameCount(self, frames: int) -> None:
    """
    Calls Qt's 'void QAudioSource::setBufferFrameCount(qsizetype frames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiosource.html#setBufferFrameCount

    Parameters
    ----------

    frames : int
      Passed on as it is.
    """
    #  void QAudioSource::setBufferFrameCount(qsizetype frames)
    self.uglySide.call(
        'ritual_ZN12QAudioSource19setBufferFrameCountEx', frames,
    )

  @overload(int)
  def setNativePeriodFrameCount(self, frameCount: int) -> None:
    """
    Calls Qt's 'void QAudioSource::setNativePeriodFrameCount(qsizetype
    frameCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiosource.html#setNativePeriodFrameCount

    Parameters
    ----------

    frameCount : int
      Passed on as it is.
    """
    #  void QAudioSource::setNativePeriodFrameCount(qsizetype frameCount)
    self.uglySide.call(
        'ritual_ZN12QAudioSource25setNativePeriodFrameCountEx', frameCount,
    )

  @overload(float)
  def setVolume(self, volume: float) -> None:
    """
    Calls Qt's 'void QAudioSource::setVolume(qreal volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QAudioSource::setVolume(qreal volume)
    self.uglySide.call('ritual_ZN12QAudioSource9setVolumeEd', volume)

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
  @overload(QAudioFormat)
  @overload(QAudioFormat, QObject)
  @overload(QAudioFormat, NoneType)
  def __init__(
      self,
      format: Optional[QAudioFormat] = None,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QAudioSource::QAudioSource(const
    QAudioFormat &format, QObject *parent)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#QAudioSource

    Parameters
    ----------

    format : Optional[QAudioFormat]
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own. May be left out, as in Qt: a new 'QAudioFormat()' is then
      passed on.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAudioSource::QAudioSource(const QAudioFormat &format, QObject
    #      *parent)
    if format is None:
      from . import QAudioFormat
      format = QAudioFormat()
    self._noteCreation(QAudioSource, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN12QAudioSourceC1ERK12QAudioFormatP7QObject',
        self._valueOf(format), self._addressOf(parent, 'QObject'),
    ))

  @overload(QAudioDevice)
  @overload(QAudioDevice, QAudioFormat)
  @overload(QAudioDevice, QAudioFormat, QObject)
  @overload(QAudioDevice, QAudioFormat, NoneType)
  def __init__(
      self,
      audioDeviceInfo: QAudioDevice,
      format: Optional[QAudioFormat] = None,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QAudioSource::QAudioSource(const
    QAudioDevice &audioDeviceInfo, const QAudioFormat &format, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#QAudioSource

    Parameters
    ----------

    audioDeviceInfo : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    format : Optional[QAudioFormat]
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own. May be left out, as in Qt: a new 'QAudioFormat()' is then
      passed on.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAudioSource::QAudioSource(const QAudioDevice &audioDeviceInfo, const
    #      QAudioFormat &format, QObject *parent)
    if format is None:
      from . import QAudioFormat
      format = QAudioFormat()
    self._noteCreation(QAudioSource, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN12QAudioSourceC1ERK12QAudioDeviceRK12QAudioFormatP7QObjec'
        't',
        self._valueOf(audioDeviceInfo), self._valueOf(format),
        self._addressOf(parent, 'QObject'),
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

  @overload(QIODevice)
  @overload(NoneType)
  def start(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QAudioSource::start(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#start

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAudioSource::start(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN12QAudioSource5startEP9QIODevice', self._addressOf(device),
    )

  @overload()
  def start(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QAudioSource::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#start

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QAudioSource::start()
    address = self.uglySide.call('ritual_ZN12QAudioSource5startEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def stop(self) -> None:
    """
    Calls Qt's 'void QAudioSource::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#stop
    """
    #  void QAudioSource::stop()
    self.uglySide.call('ritual_ZN12QAudioSource4stopEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QAudioSource::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#reset
    """
    #  void QAudioSource::reset()
    self.uglySide.call('ritual_ZN12QAudioSource5resetEv')

  def suspend(self) -> None:
    """
    Calls Qt's 'void QAudioSource::suspend()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#suspend
    """
    #  void QAudioSource::suspend()
    self.uglySide.call('ritual_ZN12QAudioSource7suspendEv')

  def resume(self) -> None:
    """
    Calls Qt's 'void QAudioSource::resume()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#resume
    """
    #  void QAudioSource::resume()
    self.uglySide.call('ritual_ZN12QAudioSource6resumeEv')

  @overload(QAudio.State)
  def stateChanged(self, state: QAudio.State) -> None:
    """
    Calls Qt's 'void QAudioSource::stateChanged(QAudio::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#stateChanged

    Parameters
    ----------

    state : QAudio.State
      Passed on as its number.
    """
    #  void QAudioSource::stateChanged(QAudio::State state)
    self.uglySide.call(
        'ritual_ZN12QAudioSource12stateChangedEN6QAudio5StateE', state.value,
    )

  def startABIImpl(self, a0: Callable[[memoryview], Any]) -> None:
    """
    Starts the source with a function that takes the sound, as Qt's
    'void QAudioSource::startABIImpl(QtAudioPrivate::AudioSourceCallback
    &&a0)' does with a function of C++, the step between Qt's
    'start(Callback &&cb)' and 'startImpl': 'source.startABIImpl(take)'.
    Written by hand, on a ritual written by hand, which calls Qt's
    'startABIImpl' itself.

    C++'s 'AudioSourceCallback' is a std::variant of four functors, one
    for each type of sample, and Qt starts only with the one of the
    'sampleFormat' of the 'format' of the source. A function of Python
    takes samples of any type, so the variant made of it holds the
    functor of that format, as 'startImpl' says. C++ moves the variant
    in; Python keeps its function, which Qt calls through the functor.

    Qt calls the function as it calls that of 'startImpl', on its audio
    thread, with a 'memoryview' of a copy of the samples, which cannot
    be written and may be kept. What it raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt, and Python holds it as long as Qt holds its functor: see
    'startImpl'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#start

    Parameters
    ----------

    a0 : Callable[[memoryview], Any]
      Any function of Python taking the samples.

    Raises
    ------

    TypeException
      'a0' cannot be called.

    TypeError
      'a0' cannot be called with one argument, which the C++ compiler
      refuses. Neither reaches C++.
    """
    import ctypes
    import inspect
    from collections.abc import Callable
    from . import QAudioFormat
    if not callable(a0):
      raise TypeException('a0', a0, Callable)
    #  What the C++ compiler asks of the functor: it takes the samples.
    #  A function Python cannot read the parameters of is taken as it is.
    try:
      signature = inspect.signature(a0)
    except (TypeError, ValueError):
      signature = None
    if signature is not None:
      try:
        signature.bind(None)
      except TypeError as typeError:
        infoSpec = """Qt's 'QAudioSource::startABIImpl' calls the
        function with the samples and nothing more, which %r does not
        take: %s."""
        info = infoSpec % (a0, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    #  The letter of the samples as 'struct' and 'memoryview' write it,
    #  as 'startImpl' has it.
    sampleFormat = self.format().sampleFormat()
    letter = {
        QAudioFormat.SampleFormat.UInt8: 'B',
        QAudioFormat.SampleFormat.Int16: 'h',
        QAudioFormat.SampleFormat.Int32: 'i',
    }.get(sampleFormat, 'f')
    hold = QAudioSource._getStartHold()
    key = next(hold[3])
    hold[2][key] = (a0, letter)
    try:
      self.uglySide.call(
          'ritual_cute_audio_source_start_abi',
          ctypes.cast(hold[0], ctypes.c_void_p).value,
          ctypes.cast(hold[1], ctypes.c_void_p).value,
          key, sampleFormat.value)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        hold[2].pop(key, None)
      raise

  def startImpl(self, callback: Callable[[memoryview], Any]) -> None:
    """
    Starts the source with a function that takes the sound, as Qt's
    template 'void QAudioSource::startImpl<T>(T &&callback)', the inner
    step of Qt's 'start(Callback &&cb)': 'source.startImpl(take)'.
    Written by hand, on a ritual written by hand.

    C++'s 'T' is one of four functors, by the type of the samples it
    takes, and Qt starts only with the one of the 'sampleFormat' of the
    'format' of the source. A function of Python takes samples of any
    type, so it is handed over as the functor of that format: of
    'float' for Float, 'quint8' for UInt8, 'qint16' for Int16 and
    'qint32' for Int32. For a format that names no type of sample
    (Unknown) it is handed over as that of 'float', which Qt refuses as
    it refuses every other ('error' then gives OpenError).

    Qt's library offers the template under no name of its own on every
    system, so the ritual calls 'start(Callback &&cb)' with a functor of
    C++ around the function, which hands it to 'startABIImpl' and that
    to this template.

    Qt calls the function on its audio thread, each time it has sound,
    with a 'memoryview' of the samples, one after the other for each
    channel of a frame, of the format 'f', 'B', 'h' or 'i'. C++ only
    reads its samples, in Qt's own memory, for the call alone; the view
    cannot be written either, and stands on a copy that is Python's own,
    so it may be kept.

    What the function raises is kept by 'Rituals.keepException' and
    raised where Python next comes back from Qt; while it is still to be
    raised the function is not called, and the sound Qt has then is not
    handed over. Python holds the function as long as Qt holds its
    functor: until 'stop', 'reset', the next start, or the end of the
    source; and no longer than this call where Qt does not start.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosource.html#start

    Parameters
    ----------

    callback : Callable[[memoryview], Any]
      Any function of Python taking the samples.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    TypeError
      'callback' cannot be called with one argument, which the C++
      compiler refuses. Neither reaches C++.
    """
    import ctypes
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    from . import QAudioFormat
    if not callable(callback):
      raise TypeException('callback', callback, Callable)
    #  What the C++ compiler asks of the functor: it takes the samples.
    #  A function Python cannot read the parameters of is taken as it is.
    try:
      signature = inspect.signature(callback)
    except (TypeError, ValueError):
      signature = None
    if signature is not None:
      try:
        signature.bind(None)
      except TypeError as typeError:
        infoSpec = """Qt's 'QAudioSource::startImpl' calls the function
        with the samples and nothing more, which %r does not take: %s."""
        info = infoSpec % (callback, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    #  The letter of the samples as 'struct' and 'memoryview' write it.
    sampleFormat = self.format().sampleFormat()
    letter = {
        QAudioFormat.SampleFormat.UInt8: 'B',
        QAudioFormat.SampleFormat.Int16: 'h',
        QAudioFormat.SampleFormat.Int32: 'i',
    }.get(sampleFormat, 'f')
    hold = QAudioSource._getStartHold()
    key = next(hold[3])
    hold[2][key] = (callback, letter)
    try:
      self.uglySide.call(
          'ritual_cute_audio_source_start',
          ctypes.cast(hold[0], ctypes.c_void_p).value,
          ctypes.cast(hold[1], ctypes.c_void_p).value,
          key, sampleFormat.value)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        hold[2].pop(key, None)
      raise

  @staticmethod
  def _getStartHold() -> list:
    """Gives what 'startImpl' holds, made at the first call and kept as
    long as the program runs, as C++ keeps only the addresses of the
    first two: the function of C Qt calls with sound, the one it calls
    when it lets go of a function, the functions of Python Qt may still
    call, by key, and the counter the keys come from. Written by
    hand."""
    import ctypes
    import itertools
    kept = QAudioSource._getStartHold.__dict__
    found = kept.get('hold', None)
    if found is None:
      callType = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ssize_t)
      dropType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      made = [
          callType(QAudioSource._handSamples),
          dropType(QAudioSource._dropStart), dict(), itertools.count(1)]
      #  This function's own dictionary holds it. 'setdefault' keeps the
      #  first one made and gives that one to everyone, also where two
      #  threads come here at once: no function of C goes while Qt may
      #  hold its address.
      found = kept.setdefault('hold', made)
    return found

  @staticmethod
  def _handSamples(key: int, data: int, count: int) -> None:
    """Calls for Qt, on its audio thread, the function 'startImpl' holds
    under a key, with a view of a copy of the 'count' samples Qt has at
    'data'. Not called while an exception is still to be raised.
    Whatever is raised is kept by 'Rituals.keepException'. Written by
    hand."""
    import ctypes
    import struct
    try:
      link = QAudioSource._getStartHold()[2].get(key, None)
      if link is None or Rituals.hasKeptException():
        return
      function, letter = link
      size = max(count, 0) * struct.calcsize(letter)
      copied = ctypes.string_at(data, size) if data else b''
      function(memoryview(copied).cast(letter))
    except BaseException as exception:
      Rituals.keepException(exception)

  @staticmethod
  def _dropStart(key: int) -> None:
    """Lets go of the function 'startImpl' holds under a key, when Qt
    lets go of its functor. Written by hand."""
    QAudioSource._getStartHold()[2].pop(key, None)
