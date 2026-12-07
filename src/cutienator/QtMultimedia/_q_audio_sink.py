"""
QAudioSink binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qaudiosink.h, Qt 6.12.0. Changes made here are lost, save
#  '_dropStart', '_fillSamples', '_getStartHold', 'startABIImpl',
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


class QAudioSink(QObject):
  """
  The cute side of Qt's QAudioSink: a plain Python object standing in front
  of one C++ QAudioSink.

  It is built on the cute 'QObject', as Qt's QAudioSink is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioSink that has a ritual and that Python can
  call so far, 26 names in all: 'metaObject', 'tr', 'isNull', 'format',
  'start', 'stop', 'reset', 'suspend', 'resume', 'setBufferSize',
  'bufferSize', 'setBufferFrameCount', 'bufferFrameCount',
  'setNativePeriodFrameCount', 'nativePeriodFrameCount', 'bytesFree',
  'framesFree', 'processedUSecs', 'elapsedUSecs', 'error', 'state',
  'setVolume', 'volume', 'stateChanged', 'startImpl', 'startABIImpl'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAudioSink that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAudioSink::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QAudioSink::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAudioSink::~QAudioSink()': the destructor: Python never removes a
    C++ QAudioSink.

  What has no ritual
  ------------------

  4 of the 37 functions Qt declares: 2 not a gap; 2 forbidden. Its 2
  templates, the form of 'start' taking a functor and its inner step
  'startImpl', have one ritual written by hand, which 'startImpl' calls;
  'start' takes no function of Python yet.

  What to expect
  --------------

  - The C++ QAudioSink is created at the first use, not by 'QAudioSink(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioSink.
  - Qt tells when it has removed the C++ QAudioSink. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'startABIImpl' is written by hand, on a ritual written by hand
    that calls it: any function of Python taking one argument is taken,
    as 'startABIImpl(function)', and Qt's variant made of it holds the
    functor of the type of sample the format of the sink names. It is
    then called and held as the function of 'startImpl'.
  - Qt's template taking a functor, 'startImpl', is written by hand, on a
    ritual written by hand: any function of Python taking one argument is
    taken, as 'startImpl(function)', as the functor of the type of sample
    the format of the sink names. Qt calls it on its audio thread with a
    'memoryview' of the samples to write, good for the call alone. Python
    holds the function as long as Qt holds its functor, and what it raises
    is kept and raised where Python next comes back from Qt.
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
    Calls Qt's 'QString QAudioSink::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#tr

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
    #  QString QAudioSink::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN10QAudioSink2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioSink'
  #  The signals Qt declares in QAudioSink, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('stateChanged',)

  #  A C++ QAudioSink Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioSink'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioSink, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QPlatformAudioSink]:
    """
    Reads Qt's data member 'QPlatformAudioSink * QAudioSink::d'.
    """
    #  reads the data member QPlatformAudioSink * QAudioSink::d
    address = self.uglySide.call('ritual_get_10QAudioSink1d')
    from . import QPlatformAudioSink
    return QPlatformAudioSink._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAudioSink::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAudioSink::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QAudioSink10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QAudioSink::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#isNull
    """
    #  bool QAudioSink::isNull() const
    return self.uglySide.call('ritual_ZNK10QAudioSink6isNullEv')

  def format(self) -> QAudioFormat:
    """
    Calls Qt's 'QAudioFormat QAudioSink::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#format

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  QAudioFormat QAudioSink::format() const
    address = self.uglySide.call('ritual_ZNK10QAudioSink6formatEv')
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  def bufferSize(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSink::bufferSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#bufferSize
    """
    #  qsizetype QAudioSink::bufferSize() const
    return self.uglySide.call('ritual_ZNK10QAudioSink10bufferSizeEv')

  def bufferFrameCount(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSink::bufferFrameCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#bufferFrameCount
    """
    #  qsizetype QAudioSink::bufferFrameCount() const
    return self.uglySide.call('ritual_ZNK10QAudioSink16bufferFrameCountEv')

  def nativePeriodFrameCount(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSink::nativePeriodFrameCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiosink.html#nativePeriodFrameCount
    """
    #  qsizetype QAudioSink::nativePeriodFrameCount() const
    return self.uglySide.call(
        'ritual_ZNK10QAudioSink22nativePeriodFrameCountEv',
    )

  def bytesFree(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSink::bytesFree() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#bytesFree
    """
    #  qsizetype QAudioSink::bytesFree() const
    return self.uglySide.call('ritual_ZNK10QAudioSink9bytesFreeEv')

  def framesFree(self) -> int:
    """
    Calls Qt's 'qsizetype QAudioSink::framesFree() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#framesFree
    """
    #  qsizetype QAudioSink::framesFree() const
    return self.uglySide.call('ritual_ZNK10QAudioSink10framesFreeEv')

  def processedUSecs(self) -> int:
    """
    Calls Qt's 'qint64 QAudioSink::processedUSecs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#processedUSecs
    """
    #  qint64 QAudioSink::processedUSecs() const
    return self.uglySide.call('ritual_ZNK10QAudioSink14processedUSecsEv')

  def elapsedUSecs(self) -> int:
    """
    Calls Qt's 'qint64 QAudioSink::elapsedUSecs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#elapsedUSecs
    """
    #  qint64 QAudioSink::elapsedUSecs() const
    return self.uglySide.call('ritual_ZNK10QAudioSink12elapsedUSecsEv')

  def error(self) -> QAudio.Error:
    """
    Calls Qt's 'QtAudio::Error QAudioSink::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#error

    Returns
    -------

    QAudio.Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAudio.Error(number)'
      gives.
    """
    #  QtAudio::Error QAudioSink::error() const
    return QAudio.Error(self.uglySide.call('ritual_ZNK10QAudioSink5errorEv'))

  def state(self) -> QAudio.State:
    """
    Calls Qt's 'QtAudio::State QAudioSink::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#state

    Returns
    -------

    QAudio.State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAudio.State(number)'
      gives.
    """
    #  QtAudio::State QAudioSink::state() const
    return QAudio.State(self.uglySide.call('ritual_ZNK10QAudioSink5stateEv'))

  def volume(self) -> float:
    """
    Calls Qt's 'qreal QAudioSink::volume() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#volume
    """
    #  qreal QAudioSink::volume() const
    return self.uglySide.call('ritual_ZNK10QAudioSink6volumeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QPlatformAudioSink) -> None:
    """
    Writes Qt's data member 'QPlatformAudioSink * QAudioSink::d'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPlatformAudioSink
    if not isinstance(value, (QPlatformAudioSink, NoneType)):
      raise TypeException('d', value, QPlatformAudioSink, NoneType)
    #  writes the data member QPlatformAudioSink * QAudioSink::d
    self.uglySide.call('ritual_set_10QAudioSink1d', self._addressOf(value))

  @overload(int)
  def setBufferSize(self, bytes: int) -> None:
    """
    Calls Qt's 'void QAudioSink::setBufferSize(qsizetype bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#setBufferSize

    Parameters
    ----------

    bytes : int
      Passed on as it is.
    """
    #  void QAudioSink::setBufferSize(qsizetype bytes)
    self.uglySide.call('ritual_ZN10QAudioSink13setBufferSizeEx', bytes)

  @overload(int)
  def setBufferFrameCount(self, framesCount: int) -> None:
    """
    Calls Qt's 'void QAudioSink::setBufferFrameCount(qsizetype framesCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiosink.html#setBufferFrameCount

    Parameters
    ----------

    framesCount : int
      Passed on as it is.
    """
    #  void QAudioSink::setBufferFrameCount(qsizetype framesCount)
    self.uglySide.call(
        'ritual_ZN10QAudioSink19setBufferFrameCountEx', framesCount,
    )

  @overload(int)
  def setNativePeriodFrameCount(self, frameCount: int) -> None:
    """
    Calls Qt's 'void QAudioSink::setNativePeriodFrameCount(qsizetype
    frameCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiosink.html#setNativePeriodFrameCount

    Parameters
    ----------

    frameCount : int
      Passed on as it is.
    """
    #  void QAudioSink::setNativePeriodFrameCount(qsizetype frameCount)
    self.uglySide.call(
        'ritual_ZN10QAudioSink25setNativePeriodFrameCountEx', frameCount,
    )

  @overload(float)
  def setVolume(self, volume: float) -> None:
    """
    Calls Qt's 'void QAudioSink::setVolume(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QAudioSink::setVolume(qreal a0)
    self.uglySide.call('ritual_ZN10QAudioSink9setVolumeEd', volume)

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
    Notes what was given, for Qt's 'QAudioSink::QAudioSink(const QAudioFormat
    &format, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#QAudioSink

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
    #  QAudioSink::QAudioSink(const QAudioFormat &format, QObject *parent)
    if format is None:
      from . import QAudioFormat
      format = QAudioFormat()
    self._noteCreation(QAudioSink, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN10QAudioSinkC1ERK12QAudioFormatP7QObject',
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
    Notes what was given, for Qt's 'QAudioSink::QAudioSink(const QAudioDevice
    &audioDeviceInfo, const QAudioFormat &format, QObject *parent)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#QAudioSink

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
    #  QAudioSink::QAudioSink(const QAudioDevice &audioDeviceInfo, const
    #      QAudioFormat &format, QObject *parent)
    if format is None:
      from . import QAudioFormat
      format = QAudioFormat()
    self._noteCreation(QAudioSink, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN10QAudioSinkC1ERK12QAudioDeviceRK12QAudioFormatP7QObject',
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
    Calls Qt's 'void QAudioSink::start(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#start

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAudioSink::start(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN10QAudioSink5startEP9QIODevice', self._addressOf(device),
    )

  @overload()
  def start(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QAudioSink::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#start

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QAudioSink::start()
    address = self.uglySide.call('ritual_ZN10QAudioSink5startEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def stop(self) -> None:
    """
    Calls Qt's 'void QAudioSink::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#stop
    """
    #  void QAudioSink::stop()
    self.uglySide.call('ritual_ZN10QAudioSink4stopEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QAudioSink::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#reset
    """
    #  void QAudioSink::reset()
    self.uglySide.call('ritual_ZN10QAudioSink5resetEv')

  def suspend(self) -> None:
    """
    Calls Qt's 'void QAudioSink::suspend()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#suspend
    """
    #  void QAudioSink::suspend()
    self.uglySide.call('ritual_ZN10QAudioSink7suspendEv')

  def resume(self) -> None:
    """
    Calls Qt's 'void QAudioSink::resume()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#resume
    """
    #  void QAudioSink::resume()
    self.uglySide.call('ritual_ZN10QAudioSink6resumeEv')

  @overload(QAudio.State)
  def stateChanged(self, state: QAudio.State) -> None:
    """
    Calls Qt's 'void QAudioSink::stateChanged(QAudio::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#stateChanged

    Parameters
    ----------

    state : QAudio.State
      Passed on as its number.
    """
    #  void QAudioSink::stateChanged(QAudio::State state)
    self.uglySide.call(
        'ritual_ZN10QAudioSink12stateChangedEN6QAudio5StateE', state.value,
    )

  def startABIImpl(self, a0: Callable[[memoryview], Any]) -> None:
    """
    Starts the sink with a function that writes the sound, as Qt's 'void
    QAudioSink::startABIImpl(QtAudioPrivate::AudioSinkCallback &&a0)'
    does with a function of C++, the step between Qt's 'start(Callback
    &&cb)' and 'startImpl': 'sink.startABIImpl(fill)'. Written by hand,
    on a ritual written by hand, which calls Qt's 'startABIImpl' itself.

    C++'s 'AudioSinkCallback' is a std::variant of four functors, one
    for each type of sample, and Qt starts only with the one of the
    'sampleFormat' of the 'format' of the sink. A function of Python
    takes samples of any type, so the variant made of it holds the
    functor of that format, as 'startImpl' says. C++ moves the variant
    in; Python keeps its function, which Qt calls through the functor.

    Qt calls the function as it calls that of 'startImpl', on its audio
    thread, with a 'memoryview' of the samples to write, good for the
    call alone. What it raises is kept by 'Rituals.keepException' and
    raised where Python next comes back from Qt, and Python holds it as
    long as Qt holds its functor: see 'startImpl'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#start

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
        infoSpec = """Qt's 'QAudioSink::startABIImpl' calls the function
        with the samples to write and nothing more, which %r does not
        take: %s."""
        info = infoSpec % (a0, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    #  The letter of the samples as 'struct' and 'memoryview' write it,
    #  and the byte that is silence, as 'startImpl' has them.
    sampleFormat = self.format().sampleFormat()
    letter, silence = {
        QAudioFormat.SampleFormat.UInt8: ('B', 0x80),
        QAudioFormat.SampleFormat.Int16: ('h', 0),
        QAudioFormat.SampleFormat.Int32: ('i', 0),
    }.get(sampleFormat, ('f', 0))
    hold = QAudioSink._getStartHold()
    key = next(hold[3])
    hold[2][key] = (a0, letter, silence)
    try:
      self.uglySide.call(
          'ritual_cute_audio_sink_start_abi',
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
    Starts the sink with a function that writes the sound, as Qt's
    template 'void QAudioSink::startImpl<T>(T &&callback)', the inner
    step of Qt's 'start(Callback &&cb)': 'sink.startImpl(fill)'. Written
    by hand, on a ritual written by hand.

    C++'s 'T' is one of four functors, by the type of the samples it
    takes, and Qt starts only with the one of the 'sampleFormat' of the
    'format' of the sink. A function of Python takes samples of any
    type, so it is handed over as the functor of that format: of
    'float' for Float, 'quint8' for UInt8, 'qint16' for Int16 and
    'qint32' for Int32. For a format that names no type of sample
    (Unknown) it is handed over as that of 'float', which Qt refuses as
    it refuses every other ('error' then gives OpenError).

    Qt's library offers the template under no name of its own on every
    system, so the ritual calls 'start(Callback &&cb)' with a functor of
    C++ around the function, which hands it to 'startABIImpl' and that
    to this template.

    Qt calls the function on its audio thread, each time it wants
    sound, with a 'memoryview' of the samples to write, one after the
    other for each channel of a frame, of the format 'f', 'B', 'h' or
    'i': 'samples[:] = ...' writes them. The view stands on Qt's own
    memory for the call alone: it is released when the function gives,
    and what the function builds on it must go with the call.

    What the function raises is kept by 'Rituals.keepException' and
    raised where Python next comes back from Qt; the samples it was to
    write are silence then, and while it is still to be raised the
    function is not called and silence is written. Python holds the
    function as long as Qt holds its functor: until 'stop', 'reset', the
    next start, or the end of the sink; and no longer than this call
    where Qt does not start.

    Qt's own words: https://doc.qt.io/qt-6/qaudiosink.html#start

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
        infoSpec = """Qt's 'QAudioSink::startImpl' calls the function
        with the samples to write and nothing more, which %r does not
        take: %s."""
        info = infoSpec % (callback, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    #  The letter of the samples as 'struct' and 'memoryview' write it,
    #  and the byte that is silence.
    sampleFormat = self.format().sampleFormat()
    letter, silence = {
        QAudioFormat.SampleFormat.UInt8: ('B', 0x80),
        QAudioFormat.SampleFormat.Int16: ('h', 0),
        QAudioFormat.SampleFormat.Int32: ('i', 0),
    }.get(sampleFormat, ('f', 0))
    hold = QAudioSink._getStartHold()
    key = next(hold[3])
    hold[2][key] = (callback, letter, silence)
    try:
      self.uglySide.call(
          'ritual_cute_audio_sink_start',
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
    first two: the function of C Qt calls for sound, the one it calls
    when it lets go of a function, the functions of Python Qt may still
    call, by key, and the counter the keys come from. Written by
    hand."""
    import ctypes
    import itertools
    kept = QAudioSink._getStartHold.__dict__
    found = kept.get('hold', None)
    if found is None:
      callType = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ssize_t)
      dropType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      made = [
          callType(QAudioSink._fillSamples),
          dropType(QAudioSink._dropStart), dict(), itertools.count(1)]
      #  This function's own dictionary holds it. 'setdefault' keeps the
      #  first one made and gives that one to everyone, also where two
      #  threads come here at once: no function of C goes while Qt may
      #  hold its address.
      found = kept.setdefault('hold', made)
    return found

  @staticmethod
  def _fillSamples(key: int, data: int, count: int) -> None:
    """Calls for Qt, on its audio thread, the function 'startImpl' holds
    under a key, with a view of the 'count' samples Qt wants written at
    'data'. The view is released after the call, also where the
    function raises. Where the function raises, or is not called as an
    exception is still to be raised, silence is written. Whatever is
    raised is kept by 'Rituals.keepException'. Written by hand."""
    import ctypes
    import struct
    link = QAudioSink._getStartHold()[2].get(key, None)
    if link is None or not data or count <= 0:
      return
    function, letter, silence = link
    size = count * struct.calcsize(letter)
    samples = None  # type: Optional[memoryview]
    try:
      if Rituals.hasKeptException():
        ctypes.memset(data, silence, size)
        return
      memory = (ctypes.c_ubyte * size).from_address(data)
      samples = memoryview(memory).cast('B').cast(letter)
      function(samples)
    except BaseException as exception:
      ctypes.memset(data, silence, size)
      Rituals.keepException(exception)
    if samples is None:
      return
    try:
      samples.release()
    except BufferError as bufferError:
      infoSpec = """The function of 'QAudioSink.startImpl' kept something
      built on the samples it was handed (%s). They stand on Qt's memory
      for the call alone."""
      error = RuntimeError(' '.join((infoSpec % bufferError).split()))
      error.__cause__ = bufferError
      Rituals.keepException(error)

  @staticmethod
  def _dropStart(key: int) -> None:
    """Lets go of the function 'startImpl' holds under a key, when Qt
    lets go of its functor. Written by hand."""
    QAudioSink._getStartHold()[2].pop(key, None)
