"""
QMediaPlayerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmediaplayer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMediaPlayerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QMediaPlayer, QPlatformMediaPlayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice, QUrl
  from . import QMediaMetaData, QVideoSink
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QUrl = WAIT['QUrl']
  QVideoSink = WAIT['QVideoSink']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMediaPlayerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QMediaPlayerPrivate: a plain Python object standing
  in front of one C++ QMediaPlayerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QMediaPlayerPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMediaPlayerPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'get', 'setMedia',
  'trackMetaData', 'setState', 'setStatus', 'setError', 'setVideoSink'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QMediaPlayerPrivate that Python can read are attributes, 10 in all:
  'control', 'audioBufferOutput', 'audioOutput', 'videoSink', 'videoOutput',
  'qrcMedia', 'source', 'stream', 'playbackOptions', 'state'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMediaPlayer *QMediaPlayerPrivate::q_func() const': takes in
    Python what 'QMediaPlayer *QMediaPlayerPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QAudioBufferOutput>
    QMediaPlayerPrivate::audioBufferOutput': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QAudioOutput>
    QMediaPlayerPrivate::audioOutput': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QVideoSink>
    QMediaPlayerPrivate::videoSink': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QObject>
    QMediaPlayerPrivate::videoOutput': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QMediaPlayerPrivate is created at the first use, not by
    'QMediaPlayerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMediaPlayerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMediaPlayer)
  @overload(NoneType)
  def get(session: Optional[QMediaPlayer]) -> Optional[QMediaPlayerPrivate]:
    """
    Calls Qt's 'QMediaPlayerPrivate *QMediaPlayerPrivate::get(QMediaPlayer
    *session)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediaplayerprivate.html#get

    Parameters
    ----------

    session : Optional[QMediaPlayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMediaPlayerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMediaPlayerPrivate *QMediaPlayerPrivate::get(QMediaPlayer *session)
    address = Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QMediaPlayerPrivate3getEP12QMediaPlayer',
        CuteMixin._addressOf(session),
    )
    return QMediaPlayerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMediaPlayerPrivate'

  #  A C++ QMediaPlayerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMediaPlayerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMediaPlayerPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  control = Field()
  audioBufferOutput = Field()
  audioOutput = Field()
  videoSink = Field()
  videoOutput = Field()
  qrcMedia = Field()
  source = Field()
  stream = Field()
  playbackOptions = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.GET
  def _getControl(self) -> Optional[QPlatformMediaPlayer]:
    """
    Reads Qt's data member 'QPlatformMediaPlayer *
    QMediaPlayerPrivate::control'.
    """
    #  reads the data member QPlatformMediaPlayer *
    #      QMediaPlayerPrivate::control
    address = self.uglySide.call('ritual_get_19QMediaPlayerPrivate7control')
    return QPlatformMediaPlayer._cuteAt(address)

  @audioBufferOutput.GET
  def _getAudioBufferOutput(self) -> Optional[QAudioBufferOutput]:
    """
    Reads Qt's data member 'QPointer<QAudioBufferOutput>
    QMediaPlayerPrivate::audioBufferOutput'.
    """
    #  reads the data member QPointer<QAudioBufferOutput>
    #      QMediaPlayerPrivate::audioBufferOutput
    address = self.uglySide.call(
        'ritual_get_19QMediaPlayerPrivate17audioBufferOutput',
    )
    from . import QAudioBufferOutput
    return QAudioBufferOutput._cuteAt(address)

  @audioOutput.GET
  def _getAudioOutput(self) -> Optional[QAudioOutput]:
    """
    Reads Qt's data member 'QPointer<QAudioOutput>
    QMediaPlayerPrivate::audioOutput'.
    """
    #  reads the data member QPointer<QAudioOutput>
    #      QMediaPlayerPrivate::audioOutput
    address = self.uglySide.call(
        'ritual_get_19QMediaPlayerPrivate11audioOutput',
    )
    from . import QAudioOutput
    return QAudioOutput._cuteAt(address)

  @videoSink.GET
  def _getVideoSink(self) -> Optional[QVideoSink]:
    """
    Reads Qt's data member 'QPointer<QVideoSink>
    QMediaPlayerPrivate::videoSink'.
    """
    #  reads the data member QPointer<QVideoSink>
    #      QMediaPlayerPrivate::videoSink
    address = self.uglySide.call(
        'ritual_get_19QMediaPlayerPrivate9videoSink',
    )
    from . import QVideoSink
    return QVideoSink._cuteAt(address)

  @videoOutput.GET
  def _getVideoOutput(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QMediaPlayerPrivate::videoOutput'.
    """
    #  reads the data member QPointer<QObject>
    #      QMediaPlayerPrivate::videoOutput
    address = self.uglySide.call(
        'ritual_get_19QMediaPlayerPrivate11videoOutput',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @qrcMedia.GET
  def _getQrcMedia(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QMediaPlayerPrivate::qrcMedia' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMediaPlayerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QMediaPlayerPrivate::qrcMedia
    address = self.uglySide.call('ritual_get_19QMediaPlayerPrivate8qrcMedia')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QMediaPlayerPrivate::source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMediaPlayerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QMediaPlayerPrivate::source
    address = self.uglySide.call('ritual_get_19QMediaPlayerPrivate6source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @stream.GET
  def _getStream(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QMediaPlayerPrivate::stream'.
    """
    #  reads the data member QIODevice * QMediaPlayerPrivate::stream
    address = self.uglySide.call('ritual_get_19QMediaPlayerPrivate6stream')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @playbackOptions.GET
  def _getPlaybackOptions(self) -> QPlaybackOptions:
    """
    Reads Qt's data member 'QPlaybackOptions
    QMediaPlayerPrivate::playbackOptions' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QMediaPlayerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPlaybackOptions
    #      QMediaPlayerPrivate::playbackOptions
    address = self.uglySide.call(
        'ritual_get_19QMediaPlayerPrivate15playbackOptions',
    )
    from . import QPlaybackOptions
    return QPlaybackOptions._cuteInside(address, self)

  @state.GET
  def _getState(self) -> QMediaPlayer.PlaybackState:
    """
    Reads Qt's data member 'QMediaPlayer::PlaybackState
    QMediaPlayerPrivate::state'.
    """
    #  reads the data member QMediaPlayer::PlaybackState
    #      QMediaPlayerPrivate::state
    return QMediaPlayer.PlaybackState(self.uglySide.call(
        'ritual_get_19QMediaPlayerPrivate5state',
    ))

  @overload(QPlatformMediaPlayer.TrackType)
  def trackMetaData(
      self,
      s: QPlatformMediaPlayer.TrackType,
  ) -> QList[QMediaMetaData]:
    """
    Calls Qt's 'QList<QMediaMetaData>
    QMediaPlayerPrivate::trackMetaData(QPlatformMediaPlayer::TrackType s)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediaplayerprivate.html#trackMetaData

    Parameters
    ----------

    s : QPlatformMediaPlayer.TrackType
      Passed on as its number.

    Returns
    -------

    QList[QMediaMetaData]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMediaMetaData>
    #      QMediaPlayerPrivate::trackMetaData(QPlatformMediaPlayer::TrackType
    #      s) const
    address = self.uglySide.call(
        'ritual_ZNK19QMediaPlayerPrivate13trackMetaDataEN20QPlatformMediaPl'
        'ayer9TrackTypeE',
        s.value,
    )
    from . import QMediaMetaData
    return QList[QMediaMetaData]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.SET
  def _setControl(self, value: QPlatformMediaPlayer) -> None:
    """
    Writes Qt's data member 'QPlatformMediaPlayer *
    QMediaPlayerPrivate::control'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QPlatformMediaPlayer, NoneType)):
      raise TypeException('control', value, QPlatformMediaPlayer, NoneType)
    #  writes the data member QPlatformMediaPlayer *
    #      QMediaPlayerPrivate::control
    self.uglySide.call(
        'ritual_set_19QMediaPlayerPrivate7control', self._addressOf(value),
    )

  @qrcMedia.SET
  def _setQrcMedia(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QMediaPlayerPrivate::qrcMedia'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('qrcMedia', value, QUrl)
    #  writes the data member QUrl QMediaPlayerPrivate::qrcMedia
    self.uglySide.call(
        'ritual_set_19QMediaPlayerPrivate8qrcMedia', self._valueOf(value),
    )

  @source.SET
  def _setSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QMediaPlayerPrivate::source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('source', value, QUrl)
    #  writes the data member QUrl QMediaPlayerPrivate::source
    self.uglySide.call(
        'ritual_set_19QMediaPlayerPrivate6source', self._valueOf(value),
    )

  @stream.SET
  def _setStream(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QMediaPlayerPrivate::stream'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('stream', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QMediaPlayerPrivate::stream
    self.uglySide.call(
        'ritual_set_19QMediaPlayerPrivate6stream', self._addressOf(value),
    )

  @playbackOptions.SET
  def _setPlaybackOptions(self, value: QPlaybackOptions) -> None:
    """
    Writes Qt's data member 'QPlaybackOptions
    QMediaPlayerPrivate::playbackOptions'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPlaybackOptions
    if not isinstance(value, QPlaybackOptions):
      raise TypeException('playbackOptions', value, QPlaybackOptions)
    #  writes the data member QPlaybackOptions
    #      QMediaPlayerPrivate::playbackOptions
    self.uglySide.call(
        'ritual_set_19QMediaPlayerPrivate15playbackOptions',
        self._valueOf(value),
    )

  @state.SET
  def _setState(self, value: QMediaPlayer.PlaybackState) -> None:
    """
    Writes Qt's data member 'QMediaPlayer::PlaybackState
    QMediaPlayerPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMediaPlayer.PlaybackState):
      raise TypeException('state', value, QMediaPlayer.PlaybackState)
    #  writes the data member QMediaPlayer::PlaybackState
    #      QMediaPlayerPrivate::state
    self.uglySide.call('ritual_set_19QMediaPlayerPrivate5state', value.value)

  @overload(QUrl)
  @overload(QUrl, QIODevice)
  @overload(QUrl, NoneType)
  def setMedia(
      self,
      media: QUrl,
      stream: Optional[QIODevice] = None,
  ) -> None:
    """
    Calls Qt's 'void QMediaPlayerPrivate::setMedia(QUrl media, QIODevice
    *stream)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediaplayerprivate.html#setMedia

    Parameters
    ----------

    media : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    stream : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QMediaPlayerPrivate::setMedia(QUrl media, QIODevice *stream)
    self.uglySide.call(
        'ritual_ZN19QMediaPlayerPrivate8setMediaE4QUrlP9QIODevice',
        self._valueOf(media), self._addressOf(stream),
    )

  @overload(QMediaPlayer.PlaybackState)
  def setState(self, state: QMediaPlayer.PlaybackState) -> None:
    """
    Calls Qt's 'void
    QMediaPlayerPrivate::setState(QMediaPlayer::PlaybackState state)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediaplayerprivate.html#setState

    Parameters
    ----------

    state : QMediaPlayer.PlaybackState
      Passed on as its number.
    """
    #  void QMediaPlayerPrivate::setState(QMediaPlayer::PlaybackState state)
    self.uglySide.call(
        'ritual_ZN19QMediaPlayerPrivate8setStateEN12QMediaPlayer13PlaybackS'
        'tateE',
        state.value,
    )

  @overload(QMediaPlayer.MediaStatus)
  def setStatus(self, status: QMediaPlayer.MediaStatus) -> None:
    """
    Calls Qt's 'void QMediaPlayerPrivate::setStatus(QMediaPlayer::MediaStatus
    status)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediaplayerprivate.html#setStatus

    Parameters
    ----------

    status : QMediaPlayer.MediaStatus
      Passed on as its number.
    """
    #  void QMediaPlayerPrivate::setStatus(QMediaPlayer::MediaStatus status)
    self.uglySide.call(
        'ritual_ZN19QMediaPlayerPrivate9setStatusEN12QMediaPlayer11MediaSta'
        'tusE',
        status.value,
    )

  @overload(QMediaPlayer.Error, str)
  def setError(self, error: QMediaPlayer.Error, errorString: str) -> None:
    """
    Calls Qt's 'void QMediaPlayerPrivate::setError(QMediaPlayer::Error error,
    const QString &errorString)'.

    Qt's own words: https://doc.qt.io/qt-6/qmediaplayerprivate.html#setError

    Parameters
    ----------

    error : QMediaPlayer.Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMediaPlayerPrivate::setError(QMediaPlayer::Error error, const
    #      QString &errorString)
    self.uglySide.call(
        'ritual_ZN19QMediaPlayerPrivate8setErrorEN12QMediaPlayer5ErrorERK7Q'
        'String',
        error.value, errorString,
    )

  @overload(QVideoSink)
  @overload(NoneType)
  def setVideoSink(self, sink: Optional[QVideoSink]) -> None:
    """
    Calls Qt's 'void QMediaPlayerPrivate::setVideoSink(QVideoSink *sink)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediaplayerprivate.html#setVideoSink

    Parameters
    ----------

    sink : Optional[QVideoSink]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMediaPlayerPrivate::setVideoSink(QVideoSink *sink)
    self.uglySide.call(
        'ritual_ZN19QMediaPlayerPrivate12setVideoSinkEP10QVideoSink',
        self._addressOf(sink),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMediaPlayerPrivate::QMediaPlayerPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmediaplayerprivate.html#QMediaPlayerPrivate
    """
    #  QMediaPlayerPrivate::QMediaPlayerPrivate()
    self._noteCreation(QMediaPlayerPrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QMediaPlayerPrivateC1Ev',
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

  def q_func(self) -> Optional[QMediaPlayer]:
    """
    Calls Qt's 'QMediaPlayer *QMediaPlayerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmediaplayerprivate.html#q_func

    Returns
    -------

    Optional[QMediaPlayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMediaPlayer *QMediaPlayerPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QMediaPlayerPrivate6q_funcEv')
    return QMediaPlayer._cuteAt(address)
