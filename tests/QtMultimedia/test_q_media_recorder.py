"""
TestQMediaRecorder asks each function of QMediaRecorder what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QObject, QSize, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QMediaFormat, QMediaMetaData
from cutienator.QtMultimedia import QMediaRecorder

from tests.charon_test import CharonTest


class TestQMediaRecorder(CharonTest):
  """The functions of QMediaRecorder."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaRecorder()
    self.other = QMediaRecorder()

  def test_output_location(self) -> None:
    """What 'outputLocation' answers."""
    one, other = self.one, self.other
    #  QUrl QMediaRecorder::outputLocation() const
    self.assertAnswer(one.outputLocation(), QUrl())
    self.assertAnswer(other.outputLocation(), QUrl())

  def test_output_device(self) -> None:
    """What 'outputDevice' answers."""
    one, other = self.one, self.other
    #  QIODevice *QMediaRecorder::outputDevice() const
    self.assertIsNone(one.outputDevice())
    self.assertIsNone(other.outputDevice())

  def test_media_format(self) -> None:
    """What 'mediaFormat' answers."""
    one, other = self.one, self.other
    #  QMediaFormat QMediaRecorder::mediaFormat() const
    given = one.mediaFormat()
    self.assertIs(type(given), QMediaFormat)
    given = other.mediaFormat()
    self.assertIs(type(given), QMediaFormat)

  def test_encoding_mode(self) -> None:
    """What 'encodingMode' answers."""
    one, other = self.one, self.other
    #  EncodingMode QMediaRecorder::encodingMode() const
    self.assertAnswer(
        one.encodingMode(),
        QMediaRecorder.EncodingMode.ConstantQualityEncoding)
    self.assertAnswer(
        other.encodingMode(),
        QMediaRecorder.EncodingMode.ConstantQualityEncoding)

  def test_quality(self) -> None:
    """What 'quality' answers."""
    one, other = self.one, self.other
    #  Quality QMediaRecorder::quality() const
    self.assertAnswer(one.quality(), QMediaRecorder.Quality.NormalQuality)
    self.assertAnswer(other.quality(), QMediaRecorder.Quality.NormalQuality)

  def test_video_resolution(self) -> None:
    """What 'videoResolution' answers."""
    one, other = self.one, self.other
    #  QSize QMediaRecorder::videoResolution() const
    self.assertAnswer(one.videoResolution(), QSize(-1, -1))
    self.assertAnswer(other.videoResolution(), QSize(-1, -1))

  def test_video_frame_rate(self) -> None:
    """What 'videoFrameRate' answers."""
    one, other = self.one, self.other
    #  qreal QMediaRecorder::videoFrameRate() const
    self.assertAnswer(one.videoFrameRate(), -1.0)
    self.assertAnswer(other.videoFrameRate(), -1.0)

  def test_video_bit_rate(self) -> None:
    """What 'videoBitRate' answers."""
    one, other = self.one, self.other
    #  int QMediaRecorder::videoBitRate() const
    self.assertAnswer(one.videoBitRate(), -1)
    self.assertAnswer(other.videoBitRate(), -1)

  def test_audio_bit_rate(self) -> None:
    """What 'audioBitRate' answers."""
    one, other = self.one, self.other
    #  int QMediaRecorder::audioBitRate() const
    self.assertAnswer(one.audioBitRate(), -1)
    self.assertAnswer(other.audioBitRate(), -1)

  def test_audio_channel_count(self) -> None:
    """What 'audioChannelCount' answers."""
    one, other = self.one, self.other
    #  int QMediaRecorder::audioChannelCount() const
    self.assertAnswer(one.audioChannelCount(), -1)
    self.assertAnswer(other.audioChannelCount(), -1)

  def test_audio_sample_rate(self) -> None:
    """What 'audioSampleRate' answers."""
    one, other = self.one, self.other
    #  int QMediaRecorder::audioSampleRate() const
    self.assertAnswer(one.audioSampleRate(), -1)
    self.assertAnswer(other.audioSampleRate(), -1)

  def test_meta_data(self) -> None:
    """What 'metaData' answers."""
    one, other = self.one, self.other
    #  QMediaMetaData QMediaRecorder::metaData() const
    given = one.metaData()
    self.assertIs(type(given), QMediaMetaData)
    given = other.metaData()
    self.assertIs(type(given), QMediaMetaData)

  def test_auto_stop(self) -> None:
    """What 'autoStop' answers."""
    one, other = self.one, self.other
    #  bool QMediaRecorder::autoStop() const
    self.assertAnswer(one.autoStop(), False)
    self.assertAnswer(other.autoStop(), False)

  def test_set_output_location(self) -> None:
    """What 'setOutputLocation' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setOutputLocation(const QUrl &location)
    one.setOutputLocation(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.outputLocation(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setOutputLocation(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.outputLocation(), QUrl('file:///home/me/notes.txt'))

  def test_set_output_device(self) -> None:
    """What 'setOutputDevice' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setOutputDevice(QIODevice *device)
    device = QBuffer()
    one.setOutputDevice(device)
    device2 = QBuffer()
    other.setOutputDevice(device2)

  def test_set_media_format(self) -> None:
    """What 'setMediaFormat' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setMediaFormat(const QMediaFormat &format)
    one.setMediaFormat(
        QMediaFormat(QMediaFormat.FileFormat.UnspecifiedFormat))
    other.setMediaFormat(QMediaFormat())

  def test_set_encoding_mode(self) -> None:
    """What 'setEncodingMode' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setEncodingMode(EncodingMode a0)
    one.setEncodingMode(QMediaRecorder.EncodingMode.ConstantBitRateEncoding)
    self.assertAnswer(
        one.encodingMode(),
        QMediaRecorder.EncodingMode.ConstantBitRateEncoding)
    other.setEncodingMode(QMediaRecorder.EncodingMode.TwoPassEncoding)
    self.assertAnswer(
        other.encodingMode(), QMediaRecorder.EncodingMode.TwoPassEncoding)

  def test_set_quality(self) -> None:
    """What 'setQuality' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setQuality(Quality quality)
    one.setQuality(QMediaRecorder.Quality.LowQuality)
    self.assertAnswer(one.quality(), QMediaRecorder.Quality.LowQuality)
    other.setQuality(QMediaRecorder.Quality.VeryHighQuality)
    self.assertAnswer(
        other.quality(), QMediaRecorder.Quality.VeryHighQuality)

  def test_set_video_resolution(self) -> None:
    """What 'setVideoResolution' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setVideoResolution(const QSize &a0)
    one.setVideoResolution(QSize(30, 20))
    self.assertAnswer(one.videoResolution(), QSize(30, 20))
    other.setVideoResolution(QSize(7, 45))
    self.assertAnswer(other.videoResolution(), QSize(7, 45))
    #  void QMediaRecorder::setVideoResolution(int width, int height)
    one.setVideoResolution(2, 3)
    self.assertAnswer(one.videoResolution(), QSize(2, 3))
    other.setVideoResolution(3, 5)
    self.assertAnswer(other.videoResolution(), QSize(3, 5))

  def test_set_video_frame_rate(self) -> None:
    """What 'setVideoFrameRate' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setVideoFrameRate(qreal frameRate)
    one.setVideoFrameRate(1.5)
    self.assertAnswer(one.videoFrameRate(), 1.0)
    other.setVideoFrameRate(0.25)
    self.assertAnswer(other.videoFrameRate(), 0.0)

  def test_set_video_bit_rate(self) -> None:
    """What 'setVideoBitRate' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setVideoBitRate(int bitRate)
    one.setVideoBitRate(2)
    self.assertAnswer(one.videoBitRate(), 2)
    other.setVideoBitRate(3)
    self.assertAnswer(other.videoBitRate(), 3)

  def test_set_audio_bit_rate(self) -> None:
    """What 'setAudioBitRate' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setAudioBitRate(int bitRate)
    one.setAudioBitRate(2)
    self.assertAnswer(one.audioBitRate(), 2)
    other.setAudioBitRate(3)
    self.assertAnswer(other.audioBitRate(), 3)

  def test_set_audio_channel_count(self) -> None:
    """What 'setAudioChannelCount' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setAudioChannelCount(int channels)
    one.setAudioChannelCount(2)
    self.assertAnswer(one.audioChannelCount(), 2)
    other.setAudioChannelCount(3)
    self.assertAnswer(other.audioChannelCount(), 3)

  def test_set_audio_sample_rate(self) -> None:
    """What 'setAudioSampleRate' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setAudioSampleRate(int sampleRate)
    one.setAudioSampleRate(2)
    self.assertAnswer(one.audioSampleRate(), 2)
    other.setAudioSampleRate(3)
    self.assertAnswer(other.audioSampleRate(), 3)

  def test_set_meta_data(self) -> None:
    """What 'setMetaData' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setMetaData(const QMediaMetaData &metaData)
    one.setMetaData(QMediaMetaData())
    other.setMetaData(QMediaMetaData())

  def test_set_auto_stop(self) -> None:
    """What 'setAutoStop' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::setAutoStop(bool autoStop)
    one.setAutoStop(True)
    self.assertAnswer(one.autoStop(), True)
    other.setAutoStop(False)

  def test_made(self) -> None:
    """What a new QMediaRecorder answers."""
    #  QMediaRecorder::QMediaRecorder(QObject *parent)
    parent = QObject()
    made = QMediaRecorder(parent)
    parent2 = QObject()
    made = QMediaRecorder(parent2)
    made = QMediaRecorder()

  def test_recorder_state_changed(self) -> None:
    """What 'recorderStateChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QMediaRecorder::recorderStateChanged(QMediaRecorder::RecorderState
    #      state)
    self.assertEmits(
        one.recorderStateChanged,
        (QMediaRecorder.RecorderState.RecordingState,),
        (QMediaRecorder.RecorderState.RecordingState,))
    self.assertEmits(
        other.recorderStateChanged,
        (QMediaRecorder.RecorderState.PausedState,),
        (QMediaRecorder.RecorderState.PausedState,))

  def test_duration_changed(self) -> None:
    """What 'durationChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::durationChanged(qint64 duration)
    self.assertEmits(one.durationChanged, (2,), (2,))
    self.assertEmits(other.durationChanged, (3,), (3,))

  def test_actual_location_changed(self) -> None:
    """What 'actualLocationChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::actualLocationChanged(const QUrl &location)
    self.assertEmits(
        one.actualLocationChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.actualLocationChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_encoder_settings_changed(self) -> None:
    """What 'encoderSettingsChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::encoderSettingsChanged()
    self.assertEmits(one.encoderSettingsChanged, (), ())
    self.assertEmits(other.encoderSettingsChanged, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::errorOccurred(QMediaRecorder::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QMediaRecorder.Error.ResourceError, 'Hello World'),
        (QMediaRecorder.Error.ResourceError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QMediaRecorder.Error.LocationNotWritable, 'abcdefgh'),
        (QMediaRecorder.Error.LocationNotWritable, 'abcdefgh'))

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::errorChanged()
    self.assertEmits(one.errorChanged, (), ())
    self.assertEmits(other.errorChanged, (), ())

  def test_meta_data_changed(self) -> None:
    """What 'metaDataChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::metaDataChanged()
    self.assertEmits(one.metaDataChanged, (), ())
    self.assertEmits(other.metaDataChanged, (), ())

  def test_media_format_changed(self) -> None:
    """What 'mediaFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::mediaFormatChanged()
    self.assertEmits(one.mediaFormatChanged, (), ())
    self.assertEmits(other.mediaFormatChanged, (), ())

  def test_encoding_mode_changed(self) -> None:
    """What 'encodingModeChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::encodingModeChanged()
    self.assertEmits(one.encodingModeChanged, (), ())
    self.assertEmits(other.encodingModeChanged, (), ())

  def test_quality_changed(self) -> None:
    """What 'qualityChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::qualityChanged()
    self.assertEmits(one.qualityChanged, (), ())
    self.assertEmits(other.qualityChanged, (), ())

  def test_video_resolution_changed(self) -> None:
    """What 'videoResolutionChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::videoResolutionChanged()
    self.assertEmits(one.videoResolutionChanged, (), ())
    self.assertEmits(other.videoResolutionChanged, (), ())

  def test_video_frame_rate_changed(self) -> None:
    """What 'videoFrameRateChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::videoFrameRateChanged()
    self.assertEmits(one.videoFrameRateChanged, (), ())
    self.assertEmits(other.videoFrameRateChanged, (), ())

  def test_video_bit_rate_changed(self) -> None:
    """What 'videoBitRateChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::videoBitRateChanged()
    self.assertEmits(one.videoBitRateChanged, (), ())
    self.assertEmits(other.videoBitRateChanged, (), ())

  def test_audio_bit_rate_changed(self) -> None:
    """What 'audioBitRateChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::audioBitRateChanged()
    self.assertEmits(one.audioBitRateChanged, (), ())
    self.assertEmits(other.audioBitRateChanged, (), ())

  def test_audio_channel_count_changed(self) -> None:
    """What 'audioChannelCountChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::audioChannelCountChanged()
    self.assertEmits(one.audioChannelCountChanged, (), ())
    self.assertEmits(other.audioChannelCountChanged, (), ())

  def test_audio_sample_rate_changed(self) -> None:
    """What 'audioSampleRateChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::audioSampleRateChanged()
    self.assertEmits(one.audioSampleRateChanged, (), ())
    self.assertEmits(other.audioSampleRateChanged, (), ())

  def test_auto_stop_changed(self) -> None:
    """What 'autoStopChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaRecorder::autoStopChanged()
    self.assertEmits(one.autoStopChanged, (), ())
    self.assertEmits(other.autoStopChanged, (), ())
