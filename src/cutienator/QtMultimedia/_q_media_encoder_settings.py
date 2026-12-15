"""
QMediaEncoderSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QMediaEncoderSettings in
#  'QtMultimedia/private/qplatformmediarecorder_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QMediaFormat, QMediaRecorder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QMimeType, QSize
else:
  #  The cute class the signatures below name, brought in by the program that
  #  uses it; see 'WAIT'.
  QSize = WAIT['QSize']


class QMediaEncoderSettings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMediaEncoderSettings: how a recording is to be
  written, the file format, the codecs, the quality and the numbers of the
  picture and the sound in one object. 'QPlatformMediaRecorder.record' takes
  one:

    settings = QMediaEncoderSettings()
    settings.setQuality(QMediaRecorder.Quality.HighQuality)
    settings.resolveFormat(QMediaFormat.ResolveFlags.RequiresVideo)
    recorder.platformRecoder().record(settings)

  C++ hands one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function Qt's QMediaEncoderSettings offers a program, 26 in all:
  'mediaFormat', 'setMediaFormat', 'resolveFormat', 'fileFormat',
  'videoCodec', 'audioCodec', 'mimeType', 'preferredSuffix', 'encodingMode',
  'setEncodingMode', 'quality', 'setQuality', 'videoResolution',
  'setVideoResolution', 'videoFrameRate', 'setVideoFrameRate',
  'videoBitRate', 'setVideoBitRate', 'audioBitRate', 'setAudioBitRate',
  'audioChannelCount', 'setAudioChannelCount', 'audioSampleRate',
  'setAudioSampleRate', '__eq__' and '__ne__'. It can be made from Python, in
  2 ways; see '__init__'.

  What to expect
  --------------

  - QMediaRecorder has a function of each name for its own settings, which a
    program uses in the first place. Qt hands those settings out in no
    function, so a change made here is none of a QMediaRecorder's.
  - A number never set is -1, and so are both sides of a resolution never
    set: the plugin of Qt that records picks one.
  - A new one names no file format and no codec. 'resolveFormat' picks them,
    and 'QPlatformMediaRecorder.record' refuses settings with no file format.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMediaEncoderSettings'

  #  The destructor the compiler writes for the class. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_media_encoder_settings_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def mediaFormat(self) -> QMediaFormat:
    """
    Calls Qt's 'QMediaFormat QMediaEncoderSettings::mediaFormat() const': the
    file format and the codecs.

    Returns
    -------

    QMediaFormat
      A new cute QMediaFormat around the copy Qt gave back. Python owns it,
      and a change of it is no change of these settings before
      'setMediaFormat'.
    """
    #  QMediaFormat QMediaEncoderSettings::mediaFormat() const
    return QMediaFormat._cuteOwning(self.uglySide.call(
        'ritual_cute_media_encoder_settings_media_format'))

  def fileFormat(self) -> QMediaFormat.FileFormat:
    """
    Calls Qt's 'QMediaFormat::FileFormat QMediaEncoderSettings::fileFormat()
    const'.

    Returns
    -------

    QMediaFormat.FileFormat
      The member standing for the number Qt gave back,
      'FileFormat.UnspecifiedFormat' at first.
    """
    #  QMediaFormat::FileFormat QMediaEncoderSettings::fileFormat() const
    return QMediaFormat.FileFormat(self.uglySide.call(
        'ritual_cute_media_encoder_settings_file_format'))

  def videoCodec(self) -> QMediaFormat.VideoCodec:
    """
    Calls Qt's 'QMediaFormat::VideoCodec QMediaEncoderSettings::videoCodec()
    const'.

    Returns
    -------

    QMediaFormat.VideoCodec
      The member standing for the number Qt gave back,
      'VideoCodec.Unspecified' at first and for sound alone.
    """
    #  QMediaFormat::VideoCodec QMediaEncoderSettings::videoCodec() const
    return QMediaFormat.VideoCodec(self.uglySide.call(
        'ritual_cute_media_encoder_settings_video_codec'))

  def audioCodec(self) -> QMediaFormat.AudioCodec:
    """
    Calls Qt's 'QMediaFormat::AudioCodec QMediaEncoderSettings::audioCodec()
    const'.

    Returns
    -------

    QMediaFormat.AudioCodec
      The member standing for the number Qt gave back,
      'AudioCodec.Unspecified' at first.
    """
    #  QMediaFormat::AudioCodec QMediaEncoderSettings::audioCodec() const
    return QMediaFormat.AudioCodec(self.uglySide.call(
        'ritual_cute_media_encoder_settings_audio_codec'))

  def mimeType(self) -> QMimeType:
    """
    Calls Qt's 'QMimeType QMediaEncoderSettings::mimeType() const': the MIME
    type of the file format, as 'video/mp4'. One that is not valid where no
    file format is named.

    Returns
    -------

    QMimeType
      A new cute QMimeType around the copy Qt gave back. Python owns it.
    """
    #  QMimeType QMediaEncoderSettings::mimeType() const
    address = self.uglySide.call(
        'ritual_cute_media_encoder_settings_mime_type')
    from ..QtCore import QMimeType
    return QMimeType._cuteOwning(address)

  def preferredSuffix(self) -> str:
    """
    Calls Qt's 'QString QMediaEncoderSettings::preferredSuffix() const': how
    the name of such a file ends, without the dot, as 'mp4'. An empty text
    where no file format is named.
    """
    #  QString QMediaEncoderSettings::preferredSuffix() const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_preferred_suffix')

  def encodingMode(self) -> QMediaRecorder.EncodingMode:
    """
    Calls Qt's 'QMediaRecorder::EncodingMode
    QMediaEncoderSettings::encodingMode() const'.

    Returns
    -------

    QMediaRecorder.EncodingMode
      The member standing for the number Qt gave back,
      'EncodingMode.ConstantQualityEncoding' at first.
    """
    #  QMediaRecorder::EncodingMode QMediaEncoderSettings::encodingMode()
    #      const
    return QMediaRecorder.EncodingMode(self.uglySide.call(
        'ritual_cute_media_encoder_settings_encoding_mode'))

  def quality(self) -> QMediaRecorder.Quality:
    """
    Calls Qt's 'QMediaRecorder::Quality QMediaEncoderSettings::quality()
    const'.

    Returns
    -------

    QMediaRecorder.Quality
      The member standing for the number Qt gave back,
      'Quality.NormalQuality' at first.
    """
    #  QMediaRecorder::Quality QMediaEncoderSettings::quality() const
    return QMediaRecorder.Quality(self.uglySide.call(
        'ritual_cute_media_encoder_settings_quality'))

  def videoResolution(self) -> QSize:
    """
    Calls Qt's 'QSize QMediaEncoderSettings::videoResolution() const'.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it. Both
      sides are -1 at first.
    """
    #  QSize QMediaEncoderSettings::videoResolution() const
    address = self.uglySide.call(
        'ritual_cute_media_encoder_settings_video_resolution')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def videoFrameRate(self) -> float:
    """
    Calls Qt's 'qreal QMediaEncoderSettings::videoFrameRate() const': the
    frames in a second, -1.0 at first. Always a whole number, as Qt keeps it
    so; see 'setVideoFrameRate'.
    """
    #  qreal QMediaEncoderSettings::videoFrameRate() const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_video_frame_rate')

  def videoBitRate(self) -> int:
    """
    Calls Qt's 'int QMediaEncoderSettings::videoBitRate() const': the bits
    the picture takes in a second, -1 at first.
    """
    #  int QMediaEncoderSettings::videoBitRate() const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_video_bit_rate')

  def audioBitRate(self) -> int:
    """
    Calls Qt's 'int QMediaEncoderSettings::audioBitRate() const': the bits
    the sound takes in a second, -1 at first.
    """
    #  int QMediaEncoderSettings::audioBitRate() const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_audio_bit_rate')

  def audioChannelCount(self) -> int:
    """
    Calls Qt's 'int QMediaEncoderSettings::audioChannelCount() const': 1 for
    mono, 2 for stereo, -1 at first.
    """
    #  int QMediaEncoderSettings::audioChannelCount() const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_audio_channel_count')

  def audioSampleRate(self) -> int:
    """
    Calls Qt's 'int QMediaEncoderSettings::audioSampleRate() const': the
    samples of the sound in a second, as 48000, -1 at first.
    """
    #  int QMediaEncoderSettings::audioSampleRate() const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_audio_sample_rate')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMediaFormat)
  def setMediaFormat(self, format: QMediaFormat) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setMediaFormat(const QMediaFormat
    &format)'.

    Parameters
    ----------

    format : QMediaFormat
      Passed on as a value: Qt reads the C++ QMediaFormat, which stays
      Python's own.
    """
    #  void QMediaEncoderSettings::setMediaFormat(const QMediaFormat &format)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_media_format',
        self._valueOf(format))

  @overload(QMediaRecorder.EncodingMode)
  def setEncodingMode(self, mode: QMediaRecorder.EncodingMode) -> None:
    """
    Calls Qt's 'void
    QMediaEncoderSettings::setEncodingMode(QMediaRecorder::EncodingMode
    mode)': whether the quality is to be held, or a bit rate.

    Parameters
    ----------

    mode : QMediaRecorder.EncodingMode
      Passed on as its number.
    """
    #  void QMediaEncoderSettings::setEncodingMode(
    #      QMediaRecorder::EncodingMode mode)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_encoding_mode', mode.value)

  @overload(QMediaRecorder.Quality)
  def setQuality(self, quality: QMediaRecorder.Quality) -> None:
    """
    Calls Qt's 'void
    QMediaEncoderSettings::setQuality(QMediaRecorder::Quality quality)'.

    Parameters
    ----------

    quality : QMediaRecorder.Quality
      Passed on as its number.
    """
    #  void QMediaEncoderSettings::setQuality(QMediaRecorder::Quality
    #      quality)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_quality', quality.value)

  @overload(QSize)
  def setVideoResolution(self, size: QSize) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setVideoResolution(const QSize
    &size)'.

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QMediaEncoderSettings::setVideoResolution(const QSize &size)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_video_resolution',
        self._valueOf(size))

  @overload(float)
  def setVideoFrameRate(self, rate: float) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setVideoFrameRate(qreal rate)'.

    Parameters
    ----------

    rate : float
      Passed on as it is. Qt keeps it as a whole number and cuts off the
      rest: 29.97 is 29 after.
    """
    #  void QMediaEncoderSettings::setVideoFrameRate(qreal rate)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_video_frame_rate', rate)

  @overload(int)
  def setVideoBitRate(self, bitrate: int) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setVideoBitRate(int bitrate)'.
    With Qt's plugin for FFmpeg it counts where 'encodingMode' is
    'ConstantBitRateEncoding' or 'AverageBitRateEncoding'.

    Parameters
    ----------

    bitrate : int
      Passed on as it is.
    """
    #  void QMediaEncoderSettings::setVideoBitRate(int bitrate)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_video_bit_rate', bitrate)

  @overload(int)
  def setAudioBitRate(self, bitrate: int) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setAudioBitRate(int bitrate)'.
    With Qt's plugin for FFmpeg it counts where 'encodingMode' is
    'ConstantBitRateEncoding' or 'AverageBitRateEncoding'.

    Parameters
    ----------

    bitrate : int
      Passed on as it is.
    """
    #  void QMediaEncoderSettings::setAudioBitRate(int bitrate)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_audio_bit_rate', bitrate)

  @overload(int)
  def setAudioChannelCount(self, channels: int) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setAudioChannelCount(int
    channels)'.

    Parameters
    ----------

    channels : int
      Passed on as it is.
    """
    #  void QMediaEncoderSettings::setAudioChannelCount(int channels)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_audio_channel_count',
        channels)

  @overload(int)
  def setAudioSampleRate(self, rate: int) -> None:
    """
    Calls Qt's 'void QMediaEncoderSettings::setAudioSampleRate(int rate)'.

    Parameters
    ----------

    rate : int
      Passed on as it is.
    """
    #  void QMediaEncoderSettings::setAudioSampleRate(int rate)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_set_audio_sample_rate', rate)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMediaEncoderSettings:
    """
    Gives a new QMediaEncoderSettings made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QMediaEncoderSettings(self)

  def __deepcopy__(self, memo: dict) -> QMediaEncoderSettings:
    """As '__copy__': C++ copies a QMediaEncoderSettings whole."""
    return QMediaEncoderSettings(self)

  @overload(THIS)
  def __eq__(self, other: QMediaEncoderSettings) -> bool:
    """
    Calls Qt's 'bool QMediaEncoderSettings::operator==(const
    QMediaEncoderSettings &other) const': whether the two name the same
    format and codecs, the same mode and quality and the same numbers.

    Parameters
    ----------

    other : QMediaEncoderSettings
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  bool QMediaEncoderSettings::operator==(const QMediaEncoderSettings
    #      &other) const
    return self.uglySide.call(
        'ritual_cute_media_encoder_settings_equal', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QMediaEncoderSettings) -> bool:
    """
    Calls Qt's 'bool QMediaEncoderSettings::operator!=(const
    QMediaEncoderSettings &other) const', which is Qt's '==' turned round.

    Parameters
    ----------

    other : QMediaEncoderSettings
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  bool QMediaEncoderSettings::operator!=(const QMediaEncoderSettings
    #      &other) const
    return not self.uglySide.call(
        'ritual_cute_media_encoder_settings_equal', self._valueOf(other))

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes that one is wanted, for the default constructor C++ writes, which
    is called at the first use: no file format, no codec, normal quality, and
    every number -1.
    """
    #  QMediaEncoderSettings::QMediaEncoderSettings()
    self._noteCreation(QMediaEncoderSettings, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_media_encoder_settings_make',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaEncoderSettings) -> None:
    """
    Calls the copy constructor C++ writes at once, as C++ does: Qt reads what
    it is handed as it is now.

    Parameters
    ----------

    other : QMediaEncoderSettings
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  QMediaEncoderSettings::QMediaEncoderSettings(const
    #      QMediaEncoderSettings &other)
    self._noteCreation(QMediaEncoderSettings, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_media_encoder_settings_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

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
  @overload(QMediaFormat.ResolveFlags)
  def resolveFormat(
      self,
      flags: QMediaFormat.ResolveFlags = QMediaFormat.ResolveFlags.NoFlags,
  ) -> None:
    """
    Calls Qt's 'void
    QMediaEncoderSettings::resolveFormat(QMediaFormat::ResolveFlags flags)':
    picks a file format and codecs this machine can write in the place of
    those not named, and of those it cannot write.

    Parameters
    ----------

    flags : QMediaFormat.ResolveFlags
      'RequiresVideo' where a picture is to be recorded; else there is no
      codec for one after. Passed on as its number. May be left out, as in
      Qt: it is then ResolveFlags.NoFlags.
    """
    #  void QMediaEncoderSettings::resolveFormat(QMediaFormat::ResolveFlags
    #      flags)
    self.uglySide.call(
        'ritual_cute_media_encoder_settings_resolve_format', flags.value)
