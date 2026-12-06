"""
QAudioEngineWithPlayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSpatialAudio/6.12.0/QtSpatialAudio/private/qaudioengine_withplayer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAudioEngineWithPlayer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QAudioEnginePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtMultimedia import QAudioFormat


class QAudioEngineWithPlayer(QAudioEnginePrivate):
  """
  The cute side of Qt's QAudioEngineWithPlayer: a plain Python object
  standing in front of one C++ QAudioEngineWithPlayer.

  It is built on the cute 'QAudioEnginePrivate', as Qt's
  QAudioEngineWithPlayer is built on Qt's QAudioEnginePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioEngineWithPlayer that has a ritual and that
  Python can call so far, 1 name in all: 'audioFormat'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QAudioEngineWithPlayer that Python can read are
  attributes, 5 in all: 'm_device', 'm_format', 'm_playbackEngine',
  'm_engineVoice', 'm_paused'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member std::shared_ptr<QRtAudioEngine>
    QAudioEngineWithPlayer::m_playbackEngine': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member std::shared_ptr<QRtAudioEngineVoice>
    QAudioEngineWithPlayer::m_engineVoice': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  17 of the 18 functions Qt declares: 13 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 4 forbidden.

  What to expect
  --------------

  - The C++ QAudioEngineWithPlayer is created at the first use, not by
    'QAudioEngineWithPlayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioEngineWithPlayer.
  - Each name of Qt's QAudioEngineWithPlayer that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioEngineWithPlayer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioEngineWithPlayer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_device = Field()
  m_format = Field()
  m_playbackEngine = Field()
  m_engineVoice = Field()
  m_paused = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.GET
  def _getM_device(self) -> QAudioDevice:
    """
    Reads Qt's data member 'QAudioDevice QAudioEngineWithPlayer::m_device' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAudioEngineWithPlayer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAudioDevice QAudioEngineWithPlayer::m_device
    address = self.uglySide.call(
        'ritual_get_22QAudioEngineWithPlayer8m_device',
    )
    from ..QtMultimedia import QAudioDevice
    return QAudioDevice._cuteInside(address, self)

  @m_format.GET
  def _getM_format(self) -> QAudioFormat:
    """
    Reads Qt's data member 'QAudioFormat QAudioEngineWithPlayer::m_format' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAudioEngineWithPlayer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAudioFormat QAudioEngineWithPlayer::m_format
    address = self.uglySide.call(
        'ritual_get_22QAudioEngineWithPlayer8m_format',
    )
    from ..QtMultimedia import QAudioFormat
    return QAudioFormat._cuteInside(address, self)

  @m_playbackEngine.GET
  def _getM_playbackEngine(
      self,
  ) -> Optional[QtMultimediaPrivate.QRtAudioEngine]:
    """
    Reads Qt's data member
    'std::shared_ptr<QAudioEngineWithPlayer::QRtAudioEngine>
    QAudioEngineWithPlayer::m_playbackEngine'.
    """
    #  reads the data member std::shared_ptr<QRtAudioEngine>
    #      QAudioEngineWithPlayer::m_playbackEngine
    address = self.uglySide.call(
        'ritual_get_22QAudioEngineWithPlayer16m_playbackEngine',
    )
    return QtMultimediaPrivate.QRtAudioEngine._cuteShared(
        address,
        'QtSpatialAudio',
        'QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngine')

  @m_engineVoice.GET
  def _getM_engineVoice(
      self,
  ) -> Optional[QtMultimediaPrivate.QRtAudioEngineVoice]:
    """
    Reads Qt's data member
    'std::shared_ptr<QAudioEngineWithPlayer::QRtAudioEngineVoice>
    QAudioEngineWithPlayer::m_engineVoice'.
    """
    #  reads the data member std::shared_ptr<QRtAudioEngineVoice>
    #      QAudioEngineWithPlayer::m_engineVoice
    address = self.uglySide.call(
        'ritual_get_22QAudioEngineWithPlayer13m_engineVoice',
    )
    return QtMultimediaPrivate.QRtAudioEngineVoice._cuteShared(
        address,
        'QtSpatialAudio',
        (
            'QAudioEngineWithPlayer__ssp_QtMultimediaPrivate_QRtAudioEngin'
            'eVoice'))

  @m_paused.GET
  def _getM_paused(self) -> bool:
    """
    Reads Qt's data member 'bool QAudioEngineWithPlayer::m_paused'.
    """
    #  reads the data member bool QAudioEngineWithPlayer::m_paused
    return self.uglySide.call('ritual_get_22QAudioEngineWithPlayer8m_paused')

  def audioFormat(self) -> QAudioFormat:
    """
    Calls Qt's 'QAudioFormat QAudioEngineWithPlayer::audioFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioenginewithplayer.html#audioFormat

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  QAudioFormat QAudioEngineWithPlayer::audioFormat() const
    address = self.uglySide.call(
        'ritual_ZNK22QAudioEngineWithPlayer11audioFormatEv',
    )
    from ..QtMultimedia import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.SET
  def _setM_device(self, value: QAudioDevice) -> None:
    """
    Writes Qt's data member 'QAudioDevice QAudioEngineWithPlayer::m_device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtMultimedia import QAudioDevice
    if not isinstance(value, QAudioDevice):
      raise TypeException('m_device', value, QAudioDevice)
    #  writes the data member QAudioDevice QAudioEngineWithPlayer::m_device
    self.uglySide.call(
        'ritual_set_22QAudioEngineWithPlayer8m_device', self._valueOf(value),
    )

  @m_format.SET
  def _setM_format(self, value: QAudioFormat) -> None:
    """
    Writes Qt's data member 'QAudioFormat QAudioEngineWithPlayer::m_format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtMultimedia import QAudioFormat
    if not isinstance(value, QAudioFormat):
      raise TypeException('m_format', value, QAudioFormat)
    #  writes the data member QAudioFormat QAudioEngineWithPlayer::m_format
    self.uglySide.call(
        'ritual_set_22QAudioEngineWithPlayer8m_format', self._valueOf(value),
    )

  @m_paused.SET
  def _setM_paused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAudioEngineWithPlayer::m_paused'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_paused', value, bool)
    #  writes the data member bool QAudioEngineWithPlayer::m_paused
    self.uglySide.call('ritual_set_22QAudioEngineWithPlayer8m_paused', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAudioEngineWithPlayer::QAudioEngineWithPlayer(int sampleRate)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: expected '{' or ','.
    """
    raise NotImplementedError(
        "'QAudioEngineWithPlayer.__init__' has no cute function yet. Qt's "
        "'QAudioEngineWithPlayer::QAudioEngineWithPlayer(int sampleRate)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: expected '{' or ','.")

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
