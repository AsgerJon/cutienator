"""
QSoundEffectPrivateSynchronous binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qsoundeffectsynchronous_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSoundEffectPrivateSynchronous to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QIODevice
from . import QAudio, QSoundEffect, QSoundEffectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl
  from . import QAudioDevice, QAudioSink, QSample, QSampleCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QSample = WAIT['QSample']
  QSampleCache = WAIT['QSampleCache']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSoundEffectPrivateSynchronous(QIODevice, QSoundEffectPrivate):
  """
  The cute side of Qt's QSoundEffectPrivateSynchronous: a plain Python object
  standing in front of one C++ QSoundEffectPrivateSynchronous.

  It is built on the cute 'QIODevice', as Qt's QSoundEffectPrivateSynchronous
  is built on Qt's QIODevice, and has everything that class has. It is built
  on the cute 'QSoundEffectPrivate' as well, as Qt's
  QSoundEffectPrivateSynchronous is built on Qt's QSoundEffectPrivate too,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSoundEffectPrivateSynchronous that has a ritual and
  that Python can call so far, 27 names in all: 'readData', 'writeData',
  'size', 'bytesAvailable', 'isSequential', 'atEnd', 'setLoopsRemaining',
  'setStatus', 'setPlaying', 'updateAudioOutput', 'decoderError',
  'sampleReady', 'loopCount', 'setLoopCount', 'loopsRemaining', 'volume',
  'setVolume', 'muted', 'setMuted', 'play', 'stop', 'playing',
  'setAudioDevice', 'setSource', 'status', 'audioDevice', 'stateChanged'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSoundEffectPrivateSynchronous that Python can read are attributes, 13 in
  all: 'q_ptr', 'm_audioDevice', 'm_loopCount', 'm_runningCount',
  'm_playing', 'm_sample', 'm_audioBuffer', 'm_muted', 'm_volume',
  'm_offset', 'm_url', 'm_status', 'm_sampleReady'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSoundEffectPrivateSynchronous::~QSoundEffectPrivateSynchronous()':
    the destructor: Python never removes a C++
    QSoundEffectPrivateSynchronous.
  - Qt's 'writes the data member SharedSamplePtr
    QSoundEffectPrivateSynchronous::m_sample': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSoundEffectPrivateSynchronous is created at the first use, not
    by 'QSoundEffectPrivateSynchronous(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSoundEffectPrivateSynchronous.
  - Qt tells when it has removed the C++ QSoundEffectPrivateSynchronous.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QSoundEffectPrivateSynchronous, each a
  #  class in here as in C++.

  class AudioSinkDeleter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSoundEffectPrivateSynchronous::AudioSinkDeleter: a
    plain Python object standing in front of one C++
    QSoundEffectPrivateSynchronous::AudioSinkDeleter.

    C++ hands a QSoundEffectPrivateSynchronous::AudioSinkDeleter around as a
    copy, so every C++ QSoundEffectPrivateSynchronous::AudioSinkDeleter
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSoundEffectPrivateSynchronous::AudioSinkDeleter
    that has a ritual and that Python can call so far, 1 name in all:
    '__call__'. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSoundEffectPrivateSynchronous::AudioSinkDeleter::~AudioSinkDeleter(
      )': the destructor: Python removes its C++
      QSoundEffectPrivateSynchronous::AudioSinkDeleter by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSoundEffectPrivateSynchronous::AudioSinkDeleter is created at
      the first use, not by
      'QSoundEffectPrivateSynchronous::AudioSinkDeleter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSoundEffectPrivateSynchronous::AudioSinkDeleter
      back gives a copy the ritual made for Python, in a new cute
      QSoundEffectPrivateSynchronous::AudioSinkDeleter.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QAudioSink = WAIT['QAudioSink']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSoundEffectPrivateSynchronous::AudioSinkDeleter'

    #  Qt's '~QSoundEffectPrivateSynchronous::AudioSinkDeleter()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSoundEffectPrivateSynchronous::AudioSinkDeleter behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN30QSoundEffectPrivateSynchronous16AudioSinkDeleterD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AudioSinkDeleter:
      """
      Gives a new QSoundEffectPrivateSynchronous::AudioSinkDeleter made by
      Qt's copy constructor: a C++
      QSoundEffectPrivateSynchronous::AudioSinkDeleter of its own, which
      Python owns, holding what this one holds.
      """
      return QSoundEffectPrivateSynchronous.AudioSinkDeleter(self)

    def __deepcopy__(self, memo: dict) -> AudioSinkDeleter:
      """As '__copy__': C++ copies a QSoundEffectPrivateSynchronous::AudioSinkDeleter whole."""
      return QSoundEffectPrivateSynchronous.AudioSinkDeleter(self)

    @overload(QAudioSink)
    @overload(NoneType)
    def __call__(self, sink: Optional[QAudioSink]) -> None:
      """
      Calls Qt's 'void
      QSoundEffectPrivateSynchronous::AudioSinkDeleter::operator()(QAudioSink
      *sink) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous-audiosinkdeleter.html

      Parameters
      ----------

      sink : Optional[QAudioSink]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSoundEffectPrivateSynchronous::AudioSinkDeleter::operator()(
      #      QAudioSink *sink) const
      self.uglySide.call(
          'ritual_ZNK30QSoundEffectPrivateSynchronous16AudioSinkDeleterclEP'
          '10QAudioSink',
          self._addressOf(sink),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSoundEffectPrivateSynchronous::AudioSinkDeleter::AudioSinkDeleter()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous-audiosinkdeleter.html
      """
      #  QSoundEffectPrivateSynchronous::AudioSinkDeleter::AudioSinkDeleter()
      self._noteCreation(
          QSoundEffectPrivateSynchronous.AudioSinkDeleter,
          lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN30QSoundEffectPrivateSynchronous16AudioSinkDeleterC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSoundEffectPrivateSynchronous.AudioSinkDeleter,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSoundEffectPrivateSynchronous::AudioSinkDeleter::AudioSinkDeleter(
      const QSoundEffectPrivateSynchronous::AudioSinkDeleter &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous-audiosinkdeleter.html

      Parameters
      ----------

      other : QSoundEffectPrivateSynchronous.AudioSinkDeleter
        Passed on as a value: Qt reads the C++
        QSoundEffectPrivateSynchronous::AudioSinkDeleter, which stays
        Python's own.
      """
      #  QSoundEffectPrivateSynchronous::AudioSinkDeleter::
      #      AudioSinkDeleter(const
      #      QSoundEffectPrivateSynchronous::AudioSinkDeleter &other)
      self._noteCreation(
          QSoundEffectPrivateSynchronous.AudioSinkDeleter,
          lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN30QSoundEffectPrivateSynchronous16AudioSinkDeleterC'
              '1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSoundEffectPrivateSynchronous'

  #  Qt's QSoundEffectPrivateSynchronous is built on more than one class. The
  #  part of a C++ QSoundEffectPrivateSynchronous that belongs to a class
  #  after the first begins somewhere inside the object, and the ritual named
  #  for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSoundEffectPrivate':
          'ritual_cast_QSoundEffectPrivateSynchronous_QSoundEffectPrivate',
  }

  #  A C++ QSoundEffectPrivateSynchronous Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSoundEffectPrivateSynchronous'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSoundEffectPrivateSynchronous, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_audioDevice = Field()
  m_loopCount = Field()
  m_runningCount = Field()
  m_playing = Field()
  m_sample = Field()
  m_audioBuffer = Field()
  m_muted = Field()
  m_volume = Field()
  m_offset = Field()
  m_url = Field()
  m_status = Field()
  m_sampleReady = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QSoundEffect]:
    """
    Reads Qt's data member 'QSoundEffect *
    QSoundEffectPrivateSynchronous::q_ptr'.
    """
    #  reads the data member QSoundEffect *
    #      QSoundEffectPrivateSynchronous::q_ptr
    address = self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous5q_ptr',
    )
    return QSoundEffect._cuteAt(address)

  @m_audioDevice.GET
  def _getM_audioDevice(self) -> QAudioDevice:
    """
    Reads Qt's data member 'QAudioDevice
    QSoundEffectPrivateSynchronous::m_audioDevice' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSoundEffectPrivateSynchronous. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAudioDevice
    #      QSoundEffectPrivateSynchronous::m_audioDevice
    address = self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous13m_audioDevice',
    )
    from . import QAudioDevice
    return QAudioDevice._cuteInside(address, self)

  @m_loopCount.GET
  def _getM_loopCount(self) -> int:
    """
    Reads Qt's data member 'int QSoundEffectPrivateSynchronous::m_loopCount'.
    """
    #  reads the data member int QSoundEffectPrivateSynchronous::m_loopCount
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous11m_loopCount',
    )

  @m_runningCount.GET
  def _getM_runningCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSoundEffectPrivateSynchronous::m_runningCount'.
    """
    #  reads the data member int
    #      QSoundEffectPrivateSynchronous::m_runningCount
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous14m_runningCount',
    )

  @m_playing.GET
  def _getM_playing(self) -> bool:
    """
    Reads Qt's data member 'bool QSoundEffectPrivateSynchronous::m_playing'.
    """
    #  reads the data member bool QSoundEffectPrivateSynchronous::m_playing
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous9m_playing',
    )

  @m_sample.GET
  def _getM_sample(self) -> Optional[QSample]:
    """
    Reads Qt's data member 'SharedSamplePtr
    QSoundEffectPrivateSynchronous::m_sample'.
    """
    #  reads the data member SharedSamplePtr
    #      QSoundEffectPrivateSynchronous::m_sample
    address = self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous8m_sample',
    )
    from . import QSample
    return QSample._cuteShared(
        address,
        'QtMultimedia',
        'QSoundEffectPrivateSynchronous__ssp_QSample')

  @m_audioBuffer.GET
  def _getM_audioBuffer(self) -> QAudioBuffer:
    """
    Reads Qt's data member 'QAudioBuffer
    QSoundEffectPrivateSynchronous::m_audioBuffer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSoundEffectPrivateSynchronous. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAudioBuffer
    #      QSoundEffectPrivateSynchronous::m_audioBuffer
    address = self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous13m_audioBuffer',
    )
    from . import QAudioBuffer
    return QAudioBuffer._cuteInside(address, self)

  @m_muted.GET
  def _getM_muted(self) -> bool:
    """
    Reads Qt's data member 'bool QSoundEffectPrivateSynchronous::m_muted'.
    """
    #  reads the data member bool QSoundEffectPrivateSynchronous::m_muted
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous7m_muted',
    )

  @m_volume.GET
  def _getM_volume(self) -> float:
    """
    Reads Qt's data member 'float QSoundEffectPrivateSynchronous::m_volume'.
    """
    #  reads the data member float QSoundEffectPrivateSynchronous::m_volume
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous8m_volume',
    )

  @m_offset.GET
  def _getM_offset(self) -> int:
    """
    Reads Qt's data member 'qint64 QSoundEffectPrivateSynchronous::m_offset'.
    """
    #  reads the data member qint64 QSoundEffectPrivateSynchronous::m_offset
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous8m_offset',
    )

  @m_url.GET
  def _getM_url(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QSoundEffectPrivateSynchronous::m_url' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSoundEffectPrivateSynchronous. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl QSoundEffectPrivateSynchronous::m_url
    address = self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous5m_url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> QSoundEffect.Status:
    """
    Reads Qt's data member 'QSoundEffect::Status
    QSoundEffectPrivateSynchronous::m_status'.
    """
    #  reads the data member QSoundEffect::Status
    #      QSoundEffectPrivateSynchronous::m_status
    return QSoundEffect.Status(self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous8m_status',
    ))

  @m_sampleReady.GET
  def _getM_sampleReady(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSoundEffectPrivateSynchronous::m_sampleReady'.
    """
    #  reads the data member bool
    #      QSoundEffectPrivateSynchronous::m_sampleReady
    return self.uglySide.call(
        'ritual_get_30QSoundEffectPrivateSynchronous13m_sampleReady',
    )

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QSoundEffectPrivateSynchronous::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#size
    """
    #  qint64 QSoundEffectPrivateSynchronous::size() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous4sizeEv'
    return self.uglySide.call(ritual)

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QSoundEffectPrivateSynchronous::bytesAvailable()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#bytesAvailable
    """
    #  qint64 QSoundEffectPrivateSynchronous::bytesAvailable() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous14bytesAvailableEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QSoundEffectPrivateSynchronous14bytesAvailableEv')
    return self.uglySide.call(ritual)

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::isSequential() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#isSequential
    """
    #  bool QSoundEffectPrivateSynchronous::isSequential() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous12isSequentialEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QSoundEffectPrivateSynchronous12isSequentialEv')
    return self.uglySide.call(ritual)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::atEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#atEnd
    """
    #  bool QSoundEffectPrivateSynchronous::atEnd() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous5atEndEv'
    return self.uglySide.call(ritual)

  def loopCount(self) -> int:
    """
    Calls Qt's 'int QSoundEffectPrivateSynchronous::loopCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#loopCount
    """
    #  int QSoundEffectPrivateSynchronous::loopCount() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous9loopCountEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous9loopCountEv'
    return self.uglySide.call(ritual)

  def loopsRemaining(self) -> int:
    """
    Calls Qt's 'int QSoundEffectPrivateSynchronous::loopsRemaining() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#loopsRemaining
    """
    #  int QSoundEffectPrivateSynchronous::loopsRemaining() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous14loopsRemainingEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QSoundEffectPrivateSynchronous14loopsRemainingEv')
    return self.uglySide.call(ritual)

  def volume(self) -> float:
    """
    Calls Qt's 'float QSoundEffectPrivateSynchronous::volume() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#volume
    """
    #  float QSoundEffectPrivateSynchronous::volume() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous6volumeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous6volumeEv'
    return self.uglySide.call(ritual)

  def muted(self) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::muted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#muted
    """
    #  bool QSoundEffectPrivateSynchronous::muted() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous5mutedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous5mutedEv'
    return self.uglySide.call(ritual)

  def playing(self) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::playing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#playing
    """
    #  bool QSoundEffectPrivateSynchronous::playing() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous7playingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous7playingEv'
    return self.uglySide.call(ritual)

  def status(self) -> QSoundEffect.Status:
    """
    Calls Qt's 'QSoundEffect::Status QSoundEffectPrivateSynchronous::status()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#status

    Returns
    -------

    QSoundEffect.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSoundEffect.Status(number)' gives.
    """
    #  QSoundEffect::Status QSoundEffectPrivateSynchronous::status() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous6statusEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK30QSoundEffectPrivateSynchronous6statusEv'
    return QSoundEffect.Status(self.uglySide.call(ritual))

  def audioDevice(self) -> QAudioDevice:
    """
    Calls Qt's 'QAudioDevice QSoundEffectPrivateSynchronous::audioDevice()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#audioDevice

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """
    #  QAudioDevice QSoundEffectPrivateSynchronous::audioDevice() const
    ritual = 'ritual_ZNK30QSoundEffectPrivateSynchronous11audioDeviceEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QSoundEffectPrivateSynchronous11audioDeviceEv')
    address = self.uglySide.call(ritual)
    from . import QAudioDevice
    return QAudioDevice._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QSoundEffect) -> None:
    """
    Writes Qt's data member 'QSoundEffect *
    QSoundEffectPrivateSynchronous::q_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSoundEffect, NoneType)):
      raise TypeException('q_ptr', value, QSoundEffect, NoneType)
    #  writes the data member QSoundEffect *
    #      QSoundEffectPrivateSynchronous::q_ptr
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous5q_ptr',
        self._addressOf(value),
    )

  @m_audioDevice.SET
  def _setM_audioDevice(self, value: QAudioDevice) -> None:
    """
    Writes Qt's data member 'QAudioDevice
    QSoundEffectPrivateSynchronous::m_audioDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if not isinstance(value, QAudioDevice):
      raise TypeException('m_audioDevice', value, QAudioDevice)
    #  writes the data member QAudioDevice
    #      QSoundEffectPrivateSynchronous::m_audioDevice
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous13m_audioDevice',
        self._valueOf(value),
    )

  @m_loopCount.SET
  def _setM_loopCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSoundEffectPrivateSynchronous::m_loopCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loopCount', value, int)
    #  writes the data member int QSoundEffectPrivateSynchronous::m_loopCount
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous11m_loopCount', value,
    )

  @m_runningCount.SET
  def _setM_runningCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSoundEffectPrivateSynchronous::m_runningCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_runningCount', value, int)
    #  writes the data member int
    #      QSoundEffectPrivateSynchronous::m_runningCount
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous14m_runningCount', value,
    )

  @m_playing.SET
  def _setM_playing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSoundEffectPrivateSynchronous::m_playing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_playing', value, bool)
    #  writes the data member bool QSoundEffectPrivateSynchronous::m_playing
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous9m_playing', value,
    )

  @m_audioBuffer.SET
  def _setM_audioBuffer(self, value: QAudioBuffer) -> None:
    """
    Writes Qt's data member 'QAudioBuffer
    QSoundEffectPrivateSynchronous::m_audioBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QAudioBuffer
    if not isinstance(value, QAudioBuffer):
      raise TypeException('m_audioBuffer', value, QAudioBuffer)
    #  writes the data member QAudioBuffer
    #      QSoundEffectPrivateSynchronous::m_audioBuffer
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous13m_audioBuffer',
        self._valueOf(value),
    )

  @m_muted.SET
  def _setM_muted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSoundEffectPrivateSynchronous::m_muted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_muted', value, bool)
    #  writes the data member bool QSoundEffectPrivateSynchronous::m_muted
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous7m_muted', value,
    )

  @m_volume.SET
  def _setM_volume(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSoundEffectPrivateSynchronous::m_volume'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_volume', value, int, float)
    #  writes the data member float QSoundEffectPrivateSynchronous::m_volume
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous8m_volume', value,
    )

  @m_offset.SET
  def _setM_offset(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QSoundEffectPrivateSynchronous::m_offset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_offset', value, int)
    #  writes the data member qint64 QSoundEffectPrivateSynchronous::m_offset
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous8m_offset', value,
    )

  @m_url.SET
  def _setM_url(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QSoundEffectPrivateSynchronous::m_url'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_url', value, QUrl)
    #  writes the data member QUrl QSoundEffectPrivateSynchronous::m_url
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous5m_url',
        self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: QSoundEffect.Status) -> None:
    """
    Writes Qt's data member 'QSoundEffect::Status
    QSoundEffectPrivateSynchronous::m_status'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSoundEffect.Status):
      raise TypeException('m_status', value, QSoundEffect.Status)
    #  writes the data member QSoundEffect::Status
    #      QSoundEffectPrivateSynchronous::m_status
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous8m_status', value.value,
    )

  @m_sampleReady.SET
  def _setM_sampleReady(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSoundEffectPrivateSynchronous::m_sampleReady'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sampleReady', value, bool)
    #  writes the data member bool
    #      QSoundEffectPrivateSynchronous::m_sampleReady
    self.uglySide.call(
        'ritual_set_30QSoundEffectPrivateSynchronous13m_sampleReady', value,
    )

  @overload(int)
  def setLoopsRemaining(self, loopsRemaining: int) -> None:
    """
    Calls Qt's 'void QSoundEffectPrivateSynchronous::setLoopsRemaining(int
    loopsRemaining)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html

    Parameters
    ----------

    loopsRemaining : int
      Passed on as it is.
    """
    #  void QSoundEffectPrivateSynchronous::setLoopsRemaining(int
    #      loopsRemaining)
    self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous17setLoopsRemainingEi',
        loopsRemaining,
    )

  @overload(QSoundEffect.Status)
  def setStatus(self, status: QSoundEffect.Status) -> None:
    """
    Calls Qt's 'void
    QSoundEffectPrivateSynchronous::setStatus(QSoundEffect::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setStatus

    Parameters
    ----------

    status : QSoundEffect.Status
      Passed on as its number.
    """
    #  void QSoundEffectPrivateSynchronous::setStatus(QSoundEffect::Status
    #      status)
    self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous9setStatusEN12QSoundEffec'
        't6StatusE',
        status.value,
    )

  @overload(bool)
  def setPlaying(self, playing: bool) -> None:
    """
    Calls Qt's 'void QSoundEffectPrivateSynchronous::setPlaying(bool
    playing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setPlaying

    Parameters
    ----------

    playing : bool
      Passed on as it is.
    """
    #  void QSoundEffectPrivateSynchronous::setPlaying(bool playing)
    self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous10setPlayingEb', playing,
    )

  @overload(int)
  def setLoopCount(self, loopCount: int) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::setLoopCount(int
    loopCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setLoopCount

    Parameters
    ----------

    loopCount : int
      Passed on as it is.
    """
    #  bool QSoundEffectPrivateSynchronous::setLoopCount(int loopCount)
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous12setLoopCountEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QSoundEffectPrivateSynchronous12setLoopCountEi')
    return self.uglySide.call(ritual, loopCount)

  @overload(float)
  def setVolume(self, volume: float) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::setVolume(float
    volume)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  bool QSoundEffectPrivateSynchronous::setVolume(float volume)
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous9setVolumeEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QSoundEffectPrivateSynchronous9setVolumeEf'
    return self.uglySide.call(ritual, volume)

  @overload(bool)
  def setMuted(self, muted: bool) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::setMuted(bool muted)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setMuted

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  bool QSoundEffectPrivateSynchronous::setMuted(bool muted)
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous8setMutedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QSoundEffectPrivateSynchronous8setMutedEb'
    return self.uglySide.call(ritual, muted)

  @overload(QAudioDevice)
  def setAudioDevice(self, device: QAudioDevice) -> bool:
    """
    Calls Qt's 'bool
    QSoundEffectPrivateSynchronous::setAudioDevice(QAudioDevice device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setAudioDevice

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  bool QSoundEffectPrivateSynchronous::setAudioDevice(QAudioDevice
    #      device)
    ritual = (
        'ritual_ZN30QSoundEffectPrivateSynchronous14setAudioDeviceE12QAudio'
        'Device')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QSoundEffectPrivateSynchronous14setAudioDeviceE12'
          'QAudioDevice')
    return self.uglySide.call(ritual, self._valueOf(device))

  @overload(QUrl, QSampleCache)
  def setSource(self, url: QUrl, sampleCache: QSampleCache) -> None:
    """
    Calls Qt's 'void QSoundEffectPrivateSynchronous::setSource(QUrl a0,
    QSampleCache &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#setSource

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    sampleCache : QSampleCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSoundEffectPrivateSynchronous::setSource(QUrl a0, QSampleCache
    #      &a1)
    ritual = (
        'ritual_ZN30QSoundEffectPrivateSynchronous9setSourceE4QUrlR12QSampl'
        'eCache')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QSoundEffectPrivateSynchronous9setSourceE4QUrlR12'
          'QSampleCache')
    self.uglySide.call(
        ritual, self._valueOf(url), self._addressOf(sampleCache),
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

  @overload(QSoundEffect, QAudioDevice)
  @overload(NoneType, QAudioDevice)
  def __init__(
      self,
      q: Optional[QSoundEffect],
      audioDevice: QAudioDevice,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSoundEffectPrivateSynchronous::QSoundEffectPrivateSynchronous(
    QSoundEffect *q, const QAudioDevice &audioDevice)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html

    Parameters
    ----------

    q : Optional[QSoundEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    audioDevice : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  QSoundEffectPrivateSynchronous::QSoundEffectPrivateSynchronous(
    #      QSoundEffect *q, const QAudioDevice &audioDevice)
    self._noteCreation(
        QSoundEffectPrivateSynchronous, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN30QSoundEffectPrivateSynchronousC1EP12QSoundEffectRK1'
            '2QAudioDevice',
            self._addressOf(q), self._valueOf(audioDevice),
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

  @overload(object, int)
  def readData(self, data: object, len: int) -> int:
    """
    Calls Qt's 'qint64 QSoundEffectPrivateSynchronous::readData(char *data,
    qint64 len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    len : int
      Passed on as it is.
    """
    #  qint64 QSoundEffectPrivateSynchronous::readData(char *data, qint64
    #      len)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous8readDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QSoundEffectPrivateSynchronous8readDataEPcx'
    return self.uglySide.call(ritual, data[0], len)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QSoundEffectPrivateSynchronous::writeData(const char
    *data, qint64 len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QSoundEffectPrivateSynchronous::writeData(const char *data,
    #      qint64 len)
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QSoundEffectPrivateSynchronous9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))

  def updateAudioOutput(self) -> bool:
    """
    Calls Qt's 'bool QSoundEffectPrivateSynchronous::updateAudioOutput()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html
    """
    #  bool QSoundEffectPrivateSynchronous::updateAudioOutput()
    return self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous17updateAudioOutputEv',
    )

  def decoderError(self) -> None:
    """
    Calls Qt's 'void QSoundEffectPrivateSynchronous::decoderError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#decoderError
    """
    #  void QSoundEffectPrivateSynchronous::decoderError()
    self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous12decoderErrorEv',
    )

  @overload(QSample)
  @overload(NoneType)
  def sampleReady(self, sample: Optional[QSample]) -> None:
    """
    Calls Qt's 'void
    QSoundEffectPrivateSynchronous::sampleReady(SharedSamplePtr a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#sampleReady

    Parameters
    ----------

    sample : Optional[QSample]
      Passed on as a std::shared_ptr<QSample> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.
    """
    #  void QSoundEffectPrivateSynchronous::sampleReady(SharedSamplePtr a0)
    self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous11sampleReadyESt10shared_'
        'ptrI7QSampleE',
        self._sharedOf(sample, 'QtMultimedia',
        'QSoundEffectPrivateSynchronous__ssp_QSample'),
    )

  def play(self) -> None:
    """
    Calls Qt's 'void QSoundEffectPrivateSynchronous::play()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#play
    """
    #  void QSoundEffectPrivateSynchronous::play()
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous4playEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QSoundEffectPrivateSynchronous4playEv'
    self.uglySide.call(ritual)

  def stop(self) -> None:
    """
    Calls Qt's 'void QSoundEffectPrivateSynchronous::stop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#stop
    """
    #  void QSoundEffectPrivateSynchronous::stop()
    ritual = 'ritual_ZN30QSoundEffectPrivateSynchronous4stopEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30QSoundEffectPrivateSynchronous4stopEv'
    self.uglySide.call(ritual)

  @overload(QAudio.State)
  def stateChanged(self, state: QAudio.State) -> None:
    """
    Calls Qt's 'void
    QSoundEffectPrivateSynchronous::stateChanged(QAudio::State a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsoundeffectprivatesynchronous.html#stateChanged

    Parameters
    ----------

    state : QAudio.State
      Passed on as its number.
    """
    #  void QSoundEffectPrivateSynchronous::stateChanged(QAudio::State a0)
    self.uglySide.call(
        'ritual_ZN30QSoundEffectPrivateSynchronous12stateChangedEN6QAudio5S'
        'tateE',
        state.value,
    )
