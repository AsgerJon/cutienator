"""
TestQMediaPlayer asks each function of QMediaPlayer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioBufferOutput, QMediaPlayer
from cutienator.QtMultimedia import QPlaybackOptions, QVideoSink

from tests.charon_test import CharonTest


class TestQMediaPlayer(CharonTest):
  """The functions of QMediaPlayer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaPlayer()
    self.other = QMediaPlayer()

  def test_active_audio_track(self) -> None:
    """What 'activeAudioTrack' answers."""
    one, other = self.one, self.other
    #  int QMediaPlayer::activeAudioTrack() const
    self.assertAnswer(one.activeAudioTrack(), -1)
    self.assertAnswer(other.activeAudioTrack(), -1)

  def test_active_video_track(self) -> None:
    """What 'activeVideoTrack' answers."""
    one, other = self.one, self.other
    #  int QMediaPlayer::activeVideoTrack() const
    self.assertAnswer(one.activeVideoTrack(), -1)
    self.assertAnswer(other.activeVideoTrack(), -1)

  def test_active_subtitle_track(self) -> None:
    """What 'activeSubtitleTrack' answers."""
    one, other = self.one, self.other
    #  int QMediaPlayer::activeSubtitleTrack() const
    self.assertAnswer(one.activeSubtitleTrack(), -1)
    self.assertAnswer(other.activeSubtitleTrack(), -1)

  def test_audio_buffer_output(self) -> None:
    """What 'audioBufferOutput' answers."""
    one, other = self.one, self.other
    #  QAudioBufferOutput *QMediaPlayer::audioBufferOutput() const
    self.assertIsNone(one.audioBufferOutput())
    self.assertIsNone(other.audioBufferOutput())

  def test_audio_output(self) -> None:
    """What 'audioOutput' answers."""
    one, other = self.one, self.other
    #  QAudioOutput *QMediaPlayer::audioOutput() const
    self.assertIsNone(one.audioOutput())
    self.assertIsNone(other.audioOutput())

  def test_video_output(self) -> None:
    """What 'videoOutput' answers."""
    one, other = self.one, self.other
    #  QObject *QMediaPlayer::videoOutput() const
    self.assertIsNone(one.videoOutput())
    self.assertIsNone(other.videoOutput())

  def test_video_sink(self) -> None:
    """What 'videoSink' answers."""
    one, other = self.one, self.other
    #  QVideoSink *QMediaPlayer::videoSink() const
    self.assertIsNone(one.videoSink())
    self.assertIsNone(other.videoSink())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QMediaPlayer::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  const QIODevice *QMediaPlayer::sourceDevice() const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  qint64 QMediaPlayer::position() const
    self.assertAnswer(one.position(), 0)
    self.assertAnswer(other.position(), 0)

  def test_playback_rate(self) -> None:
    """What 'playbackRate' answers."""
    one, other = self.one, self.other
    #  qreal QMediaPlayer::playbackRate() const
    self.assertAnswer(one.playbackRate(), 1.0)
    self.assertAnswer(other.playbackRate(), 1.0)

  def test_loops(self) -> None:
    """What 'loops' answers."""
    one, other = self.one, self.other
    #  int QMediaPlayer::loops() const
    self.assertAnswer(one.loops(), 1)
    self.assertAnswer(other.loops(), 1)

  def test_pitch_compensation(self) -> None:
    """What 'pitchCompensation' answers."""
    one, other = self.one, self.other
    #  bool QMediaPlayer::pitchCompensation() const
    self.assertAnswer(one.pitchCompensation(), True)
    self.assertAnswer(other.pitchCompensation(), True)

  def test_playback_options(self) -> None:
    """What 'playbackOptions' answers."""
    one, other = self.one, self.other
    #  QPlaybackOptions QMediaPlayer::playbackOptions() const
    given = one.playbackOptions()
    self.assertIs(type(given), QPlaybackOptions)
    given = other.playbackOptions()
    self.assertIs(type(given), QPlaybackOptions)

  def test_set_active_audio_track(self) -> None:
    """What 'setActiveAudioTrack' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setActiveAudioTrack(int index)
    one.setActiveAudioTrack(2)
    other.setActiveAudioTrack(3)

  def test_set_active_video_track(self) -> None:
    """What 'setActiveVideoTrack' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setActiveVideoTrack(int index)
    one.setActiveVideoTrack(2)
    other.setActiveVideoTrack(3)

  def test_set_active_subtitle_track(self) -> None:
    """What 'setActiveSubtitleTrack' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setActiveSubtitleTrack(int index)
    one.setActiveSubtitleTrack(2)
    other.setActiveSubtitleTrack(3)

  def test_set_audio_buffer_output(self) -> None:
    """What 'setAudioBufferOutput' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setAudioBufferOutput(QAudioBufferOutput *output)
    output = QAudioBufferOutput()
    one.setAudioBufferOutput(output)
    output2 = QAudioBufferOutput()
    other.setAudioBufferOutput(output2)

  def test_set_video_output(self) -> None:
    """What 'setVideoOutput' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setVideoOutput(QObject *a0)
    a0 = QObject()
    one.setVideoOutput(a0)
    a02 = QObject()
    other.setVideoOutput(a02)

  def test_set_video_sink(self) -> None:
    """What 'setVideoSink' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setVideoSink(QVideoSink *sink)
    sink = QVideoSink()
    one.setVideoSink(sink)
    sink2 = QVideoSink()
    other.setVideoSink(sink2)

  def test_set_loops(self) -> None:
    """What 'setLoops' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setLoops(int loops)
    one.setLoops(2)
    self.assertAnswer(one.loops(), 2)
    other.setLoops(3)
    self.assertAnswer(other.loops(), 3)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setPosition(qint64 position)
    one.setPosition(2)
    other.setPosition(3)

  def test_set_playback_rate(self) -> None:
    """What 'setPlaybackRate' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setPlaybackRate(qreal rate)
    one.setPlaybackRate(1.5)
    self.assertAnswer(one.playbackRate(), 1.5)
    other.setPlaybackRate(0.25)
    self.assertAnswer(other.playbackRate(), 0.25)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_set_source_device(self) -> None:
    """What 'setSourceDevice' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setSourceDevice(QIODevice *device, const QUrl
    #      &sourceUrl)
    device = QBuffer()
    one.setSourceDevice(
        device, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    device2 = QBuffer()
    other.setSourceDevice(device2, QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))
    device3 = QBuffer()
    one.setSourceDevice(device3)
    self.assertAnswer(one.source(), QUrl())

  def test_set_pitch_compensation(self) -> None:
    """What 'setPitchCompensation' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setPitchCompensation(bool a0) const
    one.setPitchCompensation(True)
    other.setPitchCompensation(False)

  def test_set_playback_options(self) -> None:
    """What 'setPlaybackOptions' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::setPlaybackOptions(const QPlaybackOptions &options)
    one.setPlaybackOptions(QPlaybackOptions())
    other.setPlaybackOptions(QPlaybackOptions())

  def test_made(self) -> None:
    """What a new QMediaPlayer answers."""
    #  QMediaPlayer::QMediaPlayer(QObject *parent)
    parent = QObject()
    made = QMediaPlayer(parent)
    parent2 = QObject()
    made = QMediaPlayer(parent2)
    made = QMediaPlayer()

  def test_reset_playback_options(self) -> None:
    """What 'resetPlaybackOptions' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::resetPlaybackOptions()
    one.resetPlaybackOptions()
    other.resetPlaybackOptions()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::sourceChanged(const QUrl &media)
    self.assertEmits(
        one.sourceChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.sourceChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_playback_state_changed(self) -> None:
    """What 'playbackStateChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::playbackStateChanged(QMediaPlayer::PlaybackState
    #      newState)
    self.assertEmits(
        one.playbackStateChanged,
        (QMediaPlayer.PlaybackState.PlayingState,),
        (QMediaPlayer.PlaybackState.PlayingState,))
    self.assertEmits(
        other.playbackStateChanged,
        (QMediaPlayer.PlaybackState.PausedState,),
        (QMediaPlayer.PlaybackState.PausedState,))

  def test_media_status_changed(self) -> None:
    """What 'mediaStatusChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::mediaStatusChanged(QMediaPlayer::MediaStatus
    #      status)
    self.assertEmits(
        one.mediaStatusChanged,
        (QMediaPlayer.MediaStatus.LoadingMedia,),
        (QMediaPlayer.MediaStatus.LoadingMedia,))
    self.assertEmits(
        other.mediaStatusChanged,
        (QMediaPlayer.MediaStatus.InvalidMedia,),
        (QMediaPlayer.MediaStatus.InvalidMedia,))

  def test_duration_changed(self) -> None:
    """What 'durationChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::durationChanged(qint64 duration)
    self.assertEmits(one.durationChanged, (2,), (2,))
    self.assertEmits(other.durationChanged, (3,), (3,))

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::positionChanged(qint64 position)
    self.assertEmits(one.positionChanged, (2,), (2,))
    self.assertEmits(other.positionChanged, (3,), (3,))

  def test_has_audio_changed(self) -> None:
    """What 'hasAudioChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::hasAudioChanged(bool available)
    self.assertEmits(one.hasAudioChanged, (True,), (True,))
    self.assertEmits(other.hasAudioChanged, (False,), (False,))

  def test_has_video_changed(self) -> None:
    """What 'hasVideoChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::hasVideoChanged(bool videoAvailable)
    self.assertEmits(one.hasVideoChanged, (True,), (True,))
    self.assertEmits(other.hasVideoChanged, (False,), (False,))

  def test_buffer_progress_changed(self) -> None:
    """What 'bufferProgressChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::bufferProgressChanged(float progress)
    self.assertEmits(one.bufferProgressChanged, (1.5,), (1.5,))
    self.assertEmits(other.bufferProgressChanged, (0.25,), (0.25,))

  def test_seekable_changed(self) -> None:
    """What 'seekableChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::seekableChanged(bool seekable)
    self.assertEmits(one.seekableChanged, (True,), (True,))
    self.assertEmits(other.seekableChanged, (False,), (False,))

  def test_playing_changed(self) -> None:
    """What 'playingChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::playingChanged(bool playing)
    self.assertEmits(one.playingChanged, (True,), (True,))
    self.assertEmits(other.playingChanged, (False,), (False,))

  def test_playback_rate_changed(self) -> None:
    """What 'playbackRateChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::playbackRateChanged(qreal rate)
    self.assertEmits(one.playbackRateChanged, (1.5,), (1.5,))
    self.assertEmits(other.playbackRateChanged, (0.25,), (0.25,))

  def test_loops_changed(self) -> None:
    """What 'loopsChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::loopsChanged()
    self.assertEmits(one.loopsChanged, (), ())
    self.assertEmits(other.loopsChanged, (), ())

  def test_meta_data_changed(self) -> None:
    """What 'metaDataChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::metaDataChanged()
    self.assertEmits(one.metaDataChanged, (), ())
    self.assertEmits(other.metaDataChanged, (), ())

  def test_video_output_changed(self) -> None:
    """What 'videoOutputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::videoOutputChanged()
    self.assertEmits(one.videoOutputChanged, (), ())
    self.assertEmits(other.videoOutputChanged, (), ())

  def test_audio_output_changed(self) -> None:
    """What 'audioOutputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::audioOutputChanged()
    self.assertEmits(one.audioOutputChanged, (), ())
    self.assertEmits(other.audioOutputChanged, (), ())

  def test_audio_buffer_output_changed(self) -> None:
    """What 'audioBufferOutputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::audioBufferOutputChanged()
    self.assertEmits(one.audioBufferOutputChanged, (), ())
    self.assertEmits(other.audioBufferOutputChanged, (), ())

  def test_tracks_changed(self) -> None:
    """What 'tracksChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::tracksChanged()
    self.assertEmits(one.tracksChanged, (), ())
    self.assertEmits(other.tracksChanged, (), ())

  def test_active_tracks_changed(self) -> None:
    """What 'activeTracksChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::activeTracksChanged()
    self.assertEmits(one.activeTracksChanged, (), ())
    self.assertEmits(other.activeTracksChanged, (), ())

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::errorChanged()
    self.assertEmits(one.errorChanged, (), ())
    self.assertEmits(other.errorChanged, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::errorOccurred(QMediaPlayer::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QMediaPlayer.Error.ResourceError, 'Hello World'),
        (QMediaPlayer.Error.ResourceError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QMediaPlayer.Error.AccessDeniedError, 'abcdefgh'),
        (QMediaPlayer.Error.AccessDeniedError, 'abcdefgh'))

  def test_pitch_compensation_changed(self) -> None:
    """What 'pitchCompensationChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::pitchCompensationChanged(bool a0)
    self.assertEmits(one.pitchCompensationChanged, (True,), (True,))
    self.assertEmits(other.pitchCompensationChanged, (False,), (False,))

  def test_playback_options_changed(self) -> None:
    """What 'playbackOptionsChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaPlayer::playbackOptionsChanged()
    self.assertEmits(one.playbackOptionsChanged, (), ())
    self.assertEmits(other.playbackOptionsChanged, (), ())
