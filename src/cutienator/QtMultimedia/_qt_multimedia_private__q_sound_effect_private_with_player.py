"""
QtMultimediaPrivate::QSoundEffectPrivateWithPlayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qsoundeffectwithplayer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QSoundEffectPrivateWithPlayer to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject, QObject
from . import QSoundEffect, QSoundEffectPrivate, QtMultimediaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from . import QAudioDevice, QAudioFormat, QSampleCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioFormat = WAIT['QAudioFormat']
  QSampleCache = WAIT['QSampleCache']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSoundEffectPrivateWithPlayer(QObject, QSoundEffectPrivate):
  """
  The cute side of Qt's QtMultimediaPrivate::QSoundEffectPrivateWithPlayer: a
  plain Python object standing in front of one C++
  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer.

  It is built on the cute 'QObject', as Qt's
  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QSoundEffectPrivate' as well, as Qt's
  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer is built on Qt's
  QSoundEffectPrivate too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QSoundEffectPrivateWithPlayer
  that has a ritual and that Python can call so far, 21 names in all:
  'getEngineFor', 'setAudioDevice', 'audioDevice', 'setSource', 'status',
  'loopCount', 'setLoopCount', 'loopsRemaining', 'volume', 'setVolume',
  'muted', 'setMuted', 'play', 'stop', 'playing', 'player', 'setStatus',
  'formatIsSupported', 'setResolvedAudioDevice', 'resolveAudioDevice',
  'setLoopsRemaining'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QtMultimediaPrivate::QSoundEffectPrivateWithPlayer
  that Python can read are attributes, 13 in all: 'q_ptr', 'm_audioDevice',
  'm_resolvedAudioDevice', 'm_player', 'm_voiceFinishedConnection',
  'm_loopsRemaining', 'm_sample', 'm_volume', 'm_muted', 'm_loopCount',
  'm_playPending', 'm_status', 'm_defaultAudioDevice'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    ~QSoundEffectPrivateWithPlayer()': the destructor: Python never removes a
    C++ QtMultimediaPrivate::QSoundEffectPrivateWithPlayer.
  - Qt's 'const std::set<std::shared_ptr<QSoundEffectVoice>,
    QRtAudioEngineVoiceCompare>
    &QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::voices() const':
    gives 'std::set<std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice>,
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare>', which has no cute
    class yet.
  - Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::updatePlayer(const
    SharedSamplePtr &sample)': names 'SharedSamplePtr', which has no cute
    class yet.
  - Qt's 'std::optional<VoiceId>
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::activeVoice() const':
    gives a type Python has no way to take yet.
  - Qt's 'writes the data member std::shared_ptr<QRtAudioEngine>
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_player': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SharedSamplePtr
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_sample': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 31 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QSoundEffectPrivateWithPlayer is created at
    the first use, not by
    'QtMultimediaPrivate::QSoundEffectPrivateWithPlayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer.
  - Qt tells when it has removed the C++
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtMultimediaPrivate::QSoundEffectPrivateWithPlayer that
    has no cute function yet, 'activeVoice', 'updatePlayer', 'voices', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAudioDevice, QAudioFormat)
  def getEngineFor(
      device: QAudioDevice,
      format: QAudioFormat,
  ) -> Optional[QtMultimediaPrivate.QRtAudioEngine]:
    """
    Calls Qt's 'std::shared_ptr<QRtAudioEngine>
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::getEngineFor(const
    QAudioDevice &a0, const QAudioFormat &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.

    Returns
    -------

    Optional[QtMultimediaPrivate.QRtAudioEngine]
      The cute object the
      std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QRtAudioEngine>
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::getEngineFor(
    #      const QAudioDevice &a0, const QAudioFormat &a1)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer12get'
        'EngineForERK12QAudioDeviceRK12QAudioFormat',
        CuteMixin._valueOf(device), CuteMixin._valueOf(format),
    )
    return QtMultimediaPrivate.QRtAudioEngine._cuteShared(
        address,
        'QtMultimedia',
        (
            'QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMult'
            'imediaPrivate_QRtAudioEngine'))

  @staticmethod
  @overload(QAudioFormat)
  def formatIsSupported(fmt: QAudioFormat) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::formatIsSupported(
    const QAudioFormat &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    fmt : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      formatIsSupported(const QAudioFormat &a0)
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer17for'
        'matIsSupportedERK12QAudioFormat',
        CuteMixin._valueOf(fmt),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QSoundEffectPrivateWithPlayer'

  #  Qt's QtMultimediaPrivate::QSoundEffectPrivateWithPlayer is built on more
  #  than one class. The part of a C++
  #  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer that belongs to a
  #  class after the first begins somewhere inside the object, and the ritual
  #  named for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSoundEffectPrivate':
          'ritual_cast_QtMultimediaPrivate_QSoundEffectPrivateWithPlayer_QSoundEffectPrivate',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_audioDevice = Field()
  m_resolvedAudioDevice = Field()
  m_player = Field()
  m_voiceFinishedConnection = Field()
  m_loopsRemaining = Field()
  m_sample = Field()
  m_volume = Field()
  m_muted = Field()
  m_loopCount = Field()
  m_playPending = Field()
  m_status = Field()
  m_defaultAudioDevice = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QSoundEffect]:
    """
    Reads Qt's data member 'QSoundEffect *
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::q_ptr'.
    """
    #  reads the data member QSoundEffect *
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::q_ptr
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer5q_'
        'ptr',
    )
    return QSoundEffect._cuteAt(address)

  @m_audioDevice.GET
  def _getM_audioDevice(self) -> QAudioDevice:
    """
    Reads Qt's data member 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_audioDevice' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_audioDevice
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m'
        '_audioDevice',
    )
    from . import QAudioDevice
    return QAudioDevice._cuteInside(address, self)

  @m_resolvedAudioDevice.GET
  def _getM_resolvedAudioDevice(self) -> QAudioDevice:
    """
    Reads Qt's data member 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_resolvedAudioDevice'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_resolvedAudioDevice
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer21m'
        '_resolvedAudioDevice',
    )
    from . import QAudioDevice
    return QAudioDevice._cuteInside(address, self)

  @m_player.GET
  def _getM_player(self) -> Optional[QtMultimediaPrivate.QRtAudioEngine]:
    """
    Reads Qt's data member
    'std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine>
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_player'.
    """
    #  reads the data member std::shared_ptr<QRtAudioEngine>
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_player
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_'
        'player',
    )
    return QtMultimediaPrivate.QRtAudioEngine._cuteShared(
        address,
        'QtMultimedia',
        (
            'QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMult'
            'imediaPrivate_QRtAudioEngine'))

  @m_voiceFinishedConnection.GET
  def _getM_voiceFinishedConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_voiceFinishedConnection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_voiceFinishedConnection
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer25m'
        '_voiceFinishedConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_loopsRemaining.GET
  def _getM_loopsRemaining(self) -> int:
    """
    Reads Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopsRemaining'.
    """
    #  reads the data member int
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_loopsRemaining
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer16m'
        '_loopsRemaining',
    )

  @m_sample.GET
  def _getM_sample(self) -> Optional[QSample]:
    """
    Reads Qt's data member 'SharedSamplePtr
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_sample'.
    """
    #  reads the data member SharedSamplePtr
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_sample
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_'
        'sample',
    )
    from . import QSample
    return QSample._cuteShared(
        address,
        'QtMultimedia',
        'QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QSample')

  @m_volume.GET
  def _getM_volume(self) -> float:
    """
    Reads Qt's data member 'float
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_volume'.
    """
    #  reads the data member float
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_volume
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_'
        'volume',
    )

  @m_muted.GET
  def _getM_muted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_muted'.
    """
    #  reads the data member bool
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_muted
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer7m_'
        'muted',
    )

  @m_loopCount.GET
  def _getM_loopCount(self) -> int:
    """
    Reads Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopCount'.
    """
    #  reads the data member int
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopCount
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11m'
        '_loopCount',
    )

  @m_playPending.GET
  def _getM_playPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_playPending'.
    """
    #  reads the data member bool
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_playPending
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m'
        '_playPending',
    )

  @m_status.GET
  def _getM_status(self) -> QSoundEffect.Status:
    """
    Reads Qt's data member 'QSoundEffect::Status
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_status'.
    """
    #  reads the data member QSoundEffect::Status
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_status
    return QSoundEffect.Status(self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_'
        'status',
    ))

  @m_defaultAudioDevice.GET
  def _getM_defaultAudioDevice(self) -> QAudioDevice:
    """
    Reads Qt's data member 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_defaultAudioDevice'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_defaultAudioDevice
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer20m'
        '_defaultAudioDevice',
    )
    from . import QAudioDevice
    return QAudioDevice._cuteInside(address, self)

  def audioDevice(self) -> QAudioDevice:
    """
    Calls Qt's 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::audioDevice() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """
    #  QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::audioDevice()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11au'
        'dioDeviceEv',
    )
    from . import QAudioDevice
    return QAudioDevice._cuteOwning(address)

  def status(self) -> QSoundEffect.Status:
    """
    Calls Qt's 'QSoundEffect::Status
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::status() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Returns
    -------

    QSoundEffect.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSoundEffect.Status(number)' gives.
    """
    #  QSoundEffect::Status
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::status() const
    return QSoundEffect.Status(self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6sta'
        'tusEv',
    ))

  def loopCount(self) -> int:
    """
    Calls Qt's 'int
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::loopCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  int QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::loopCount()
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9loo'
        'pCountEv',
    )

  def loopsRemaining(self) -> int:
    """
    Calls Qt's 'int
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::loopsRemaining()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  int QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      loopsRemaining() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer14lo'
        'opsRemainingEv',
    )

  def volume(self) -> float:
    """
    Calls Qt's 'float
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::volume() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  float QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::volume()
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6vol'
        'umeEv',
    )

  def muted(self) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::muted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::muted() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer5mut'
        'edEv',
    )

  def playing(self) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::playing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::playing()
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer7pla'
        'yingEv',
    )

  def player(self) -> Optional[QtMultimediaPrivate.QRtAudioEngine]:
    """
    Calls Qt's 'const std::shared_ptr<QRtAudioEngine>
    &QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::player() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Returns
    -------

    Optional[QtMultimediaPrivate.QRtAudioEngine]
      The cute object the
      std::shared_ptr<QtMultimediaPrivate::QRtAudioEngine> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  const std::shared_ptr<QRtAudioEngine>
    #      &QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::player()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer6pla'
        'yerEv',
    )
    return QtMultimediaPrivate.QRtAudioEngine._cuteShared(
        address,
        'QtMultimedia',
        (
            'QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMult'
            'imediaPrivate_QRtAudioEngine'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QSoundEffect) -> None:
    """
    Writes Qt's data member 'QSoundEffect *
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSoundEffect, NoneType)):
      raise TypeException('q_ptr', value, QSoundEffect, NoneType)
    #  writes the data member QSoundEffect *
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::q_ptr
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer5q_'
        'ptr',
        self._addressOf(value),
    )

  @m_audioDevice.SET
  def _setM_audioDevice(self, value: QAudioDevice) -> None:
    """
    Writes Qt's data member 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_audioDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if not isinstance(value, QAudioDevice):
      raise TypeException('m_audioDevice', value, QAudioDevice)
    #  writes the data member QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_audioDevice
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m'
        '_audioDevice',
        self._valueOf(value),
    )

  @m_resolvedAudioDevice.SET
  def _setM_resolvedAudioDevice(self, value: QAudioDevice) -> None:
    """
    Writes Qt's data member 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_resolvedAudioDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if not isinstance(value, QAudioDevice):
      raise TypeException('m_resolvedAudioDevice', value, QAudioDevice)
    #  writes the data member QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_resolvedAudioDevice
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer21m'
        '_resolvedAudioDevice',
        self._valueOf(value),
    )

  @m_voiceFinishedConnection.SET
  def _setM_voiceFinishedConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_voiceFinishedConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_voiceFinishedConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_voiceFinishedConnection
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer25m'
        '_voiceFinishedConnection',
        self._valueOf(value),
    )

  @m_loopsRemaining.SET
  def _setM_loopsRemaining(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopsRemaining'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loopsRemaining', value, int)
    #  writes the data member int
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_loopsRemaining
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer16m'
        '_loopsRemaining',
        value,
    )

  @m_volume.SET
  def _setM_volume(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_volume'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_volume', value, int, float)
    #  writes the data member float
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_volume
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_'
        'volume',
        value,
    )

  @m_muted.SET
  def _setM_muted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_muted'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_muted', value, bool)
    #  writes the data member bool
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_muted
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer7m_'
        'muted',
        value,
    )

  @m_loopCount.SET
  def _setM_loopCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loopCount', value, int)
    #  writes the data member int
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_loopCount
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer11m'
        '_loopCount',
        value,
    )

  @m_playPending.SET
  def _setM_playPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_playPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_playPending', value, bool)
    #  writes the data member bool
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_playPending
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer13m'
        '_playPending',
        value,
    )

  @m_status.SET
  def _setM_status(self, value: QSoundEffect.Status) -> None:
    """
    Writes Qt's data member 'QSoundEffect::Status
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_status'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSoundEffect.Status):
      raise TypeException('m_status', value, QSoundEffect.Status)
    #  writes the data member QSoundEffect::Status
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_status
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8m_'
        'status',
        value.value,
    )

  @m_defaultAudioDevice.SET
  def _setM_defaultAudioDevice(self, value: QAudioDevice) -> None:
    """
    Writes Qt's data member 'QAudioDevice
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::m_defaultAudioDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if not isinstance(value, QAudioDevice):
      raise TypeException('m_defaultAudioDevice', value, QAudioDevice)
    #  writes the data member QAudioDevice
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      m_defaultAudioDevice
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer20m'
        '_defaultAudioDevice',
        self._valueOf(value),
    )

  @overload(QAudioDevice)
  def setAudioDevice(self, device: QAudioDevice) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setAudioDevice(
    QAudioDevice device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      setAudioDevice(QAudioDevice device)
    return self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer14set'
        'AudioDeviceE12QAudioDevice',
        self._valueOf(device),
    )

  @overload(QUrl, QSampleCache)
  def setSource(self, url: QUrl, sampleCache: QSampleCache) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setSource(QUrl a0,
    QSampleCache &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    sampleCache : QSampleCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void
    #      QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setSource(QUrl
    #      a0, QSampleCache &a1)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9setS'
        'ourceE4QUrlR12QSampleCache',
        self._valueOf(url), self._addressOf(sampleCache),
    )

  @overload(int)
  def setLoopCount(self, loopCount: int) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setLoopCount(int
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    loopCount : int
      Passed on as it is.
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setLoopCount(
    #      int a0)
    return self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer12set'
        'LoopCountEi',
        loopCount,
    )

  @overload(float)
  def setVolume(self, volume: float) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setVolume(float a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setVolume(
    #      float a0)
    return self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9setV'
        'olumeEf',
        volume,
    )

  @overload(bool)
  def setMuted(self, muted: bool) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setMuted(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  bool QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setMuted(bool
    #      a0)
    return self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer8setM'
        'utedEb',
        muted,
    )

  @overload(QSoundEffect.Status)
  def setStatus(self, status: QSoundEffect.Status) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setStatus(
    QSoundEffect::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    status : QSoundEffect.Status
      Passed on as its number.
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setStatus(
    #      QSoundEffect::Status status)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer9setS'
        'tatusEN12QSoundEffect6StatusE',
        status.value,
    )

  @overload(QAudioDevice)
  def setResolvedAudioDevice(self, device: QAudioDevice) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    setResolvedAudioDevice(QAudioDevice device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      setResolvedAudioDevice(QAudioDevice device)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer22set'
        'ResolvedAudioDeviceE12QAudioDevice',
        self._valueOf(device),
    )

  @overload(int)
  def setLoopsRemaining(self, loopsRemaining: int) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::setLoopsRemaining(int
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    loopsRemaining : int
      Passed on as it is.
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      setLoopsRemaining(int a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer17set'
        'LoopsRemainingEi',
        loopsRemaining,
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
    'QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    QSoundEffectPrivateWithPlayer(QSoundEffect *q, QAudioDevice
    audioDevice)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    q : Optional[QSoundEffect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    audioDevice : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      QSoundEffectPrivateWithPlayer(QSoundEffect *q, QAudioDevice
    #      audioDevice)
    self._noteCreation(
        QSoundEffectPrivateWithPlayer, lambda: Rituals.callFrom(
            'QtMultimedia',
            'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayerC'
            '1EP12QSoundEffect12QAudioDevice',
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

  @overload()
  def play(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::play()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::play()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer4play'
        'Ev',
    )

  @overload(WAIT['QtMultimediaPrivate.QSoundEffectVoice'])
  @overload(NoneType)
  def play(
      self,
      voice: Optional[QtMultimediaPrivate.QSoundEffectVoice],
  ) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::play(std::
    shared_ptr<QSoundEffectVoice> a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html

    Parameters
    ----------

    voice : Optional[QtMultimediaPrivate.QSoundEffectVoice]
      Passed on as a std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice>
      Qt shares the object by: the one the object holds, or, for an object
      Python owned alone, a first one, which takes the object over. None is
      passed on as no object.
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::play(std::
    #      shared_ptr<QSoundEffectVoice> a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer4play'
        'ESt10shared_ptrINS_17QSoundEffectVoiceEE',
        self._sharedOf(voice, 'QtMultimedia',
        'QtMultimediaPrivate_QSoundEffectPrivateWithPlayer__ssp_QtMultimediaPrivate_QSoundEffectVoice'),
    )

  def stop(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::stop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::stop()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer4stop'
        'Ev',
    )

  def resolveAudioDevice(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::resolveAudioDevice(
    )'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectprivatewithplayer.html
    """
    #  void QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::
    #      resolveAudioDevice()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate29QSoundEffectPrivateWithPlayer18res'
        'olveAudioDeviceEv',
    )

  @staticmethod
  def activeVoice(*__, **_) -> Never:
    """
    Qt's 'std::optional<VoiceId>
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::activeVoice() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QSoundEffectPrivateWithPlayer.activeVoice' "
        "has no cute function yet. Qt's 'std::optional<VoiceId> "
        "QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::activeVoice() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def updatePlayer(*__, **_) -> Never:
    """
    Qt's 'bool
    QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::updatePlayer(const
    SharedSamplePtr &sample)': names 'SharedSamplePtr', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QSoundEffectPrivateWithPlayer.updatePlayer' "
        "has no cute function yet. Qt's 'bool "
        "QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::updatePlayer(co"
        "nst SharedSamplePtr &sample)': names 'SharedSamplePtr', which has "
        "no cute class yet.")

  @staticmethod
  def voices(*__, **_) -> Never:
    """
    Qt's 'const std::set<std::shared_ptr<QSoundEffectVoice>,
    QRtAudioEngineVoiceCompare>
    &QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::voices() const':
    gives 'std::set<std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice>,
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QSoundEffectPrivateWithPlayer.voices' has no "
        "cute function yet. Qt's 'const "
        "std::set<std::shared_ptr<QSoundEffectVoice>, "
        "QRtAudioEngineVoiceCompare> "
        "&QtMultimediaPrivate::QSoundEffectPrivateWithPlayer::voices() "
        "const': gives "
        "'std::set<std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice>, "
        "QtMultimediaPrivate::QRtAudioEngineVoiceCompare>', which has no "
        "cute class yet.")
