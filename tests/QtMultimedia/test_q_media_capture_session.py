"""
TestQMediaCaptureSession asks each function of QMediaCaptureSession what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioBufferInput, QMediaCaptureSession
from cutienator.QtMultimedia import QVideoFrameInput, QVideoSink

from tests.charon_test import CharonTest


class TestQMediaCaptureSession(CharonTest):
  """The functions of QMediaCaptureSession."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaCaptureSession()
    self.other = QMediaCaptureSession()

  def test_audio_input(self) -> None:
    """What 'audioInput' answers."""
    one, other = self.one, self.other
    #  QAudioInput *QMediaCaptureSession::audioInput() const
    self.assertIsNone(one.audioInput())
    self.assertIsNone(other.audioInput())

  def test_audio_buffer_input(self) -> None:
    """What 'audioBufferInput' answers."""
    one, other = self.one, self.other
    #  QAudioBufferInput *QMediaCaptureSession::audioBufferInput() const
    self.assertIsNone(one.audioBufferInput())
    self.assertIsNone(other.audioBufferInput())

  def test_camera(self) -> None:
    """What 'camera' answers."""
    one, other = self.one, self.other
    #  QCamera *QMediaCaptureSession::camera() const
    self.assertIsNone(one.camera())
    self.assertIsNone(other.camera())

  def test_native_video_source(self) -> None:
    """What 'nativeVideoSource' answers."""
    one, other = self.one, self.other
    #  QObject *QMediaCaptureSession::nativeVideoSource() const
    self.assertIsNone(one.nativeVideoSource())
    self.assertIsNone(other.nativeVideoSource())

  def test_video_frame_input(self) -> None:
    """What 'videoFrameInput' answers."""
    one, other = self.one, self.other
    #  QVideoFrameInput *QMediaCaptureSession::videoFrameInput() const
    self.assertIsNone(one.videoFrameInput())
    self.assertIsNone(other.videoFrameInput())

  def test_video_output(self) -> None:
    """What 'videoOutput' answers."""
    one, other = self.one, self.other
    #  QObject *QMediaCaptureSession::videoOutput() const
    self.assertIsNone(one.videoOutput())
    self.assertIsNone(other.videoOutput())

  def test_video_sink(self) -> None:
    """What 'videoSink' answers."""
    one, other = self.one, self.other
    #  QVideoSink *QMediaCaptureSession::videoSink() const
    self.assertIsNone(one.videoSink())
    self.assertIsNone(other.videoSink())

  def test_audio_output(self) -> None:
    """What 'audioOutput' answers."""
    one, other = self.one, self.other
    #  QAudioOutput *QMediaCaptureSession::audioOutput() const
    self.assertIsNone(one.audioOutput())
    self.assertIsNone(other.audioOutput())

  def test_set_audio_buffer_input(self) -> None:
    """What 'setAudioBufferInput' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::setAudioBufferInput(QAudioBufferInput
    #      *input)
    input = QAudioBufferInput()
    one.setAudioBufferInput(input)
    input2 = QAudioBufferInput()
    other.setAudioBufferInput(input2)

  def test_set_native_video_source(self) -> None:
    """What 'setNativeVideoSource' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::setNativeVideoSource(QObject *videoSource)
    videoSource = QObject()
    one.setNativeVideoSource(videoSource)
    videoSource2 = QObject()
    other.setNativeVideoSource(videoSource2)

  def test_set_video_frame_input(self) -> None:
    """What 'setVideoFrameInput' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::setVideoFrameInput(QVideoFrameInput *input)
    input = QVideoFrameInput()
    one.setVideoFrameInput(input)
    input2 = QVideoFrameInput()
    other.setVideoFrameInput(input2)

  def test_set_video_output(self) -> None:
    """What 'setVideoOutput' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::setVideoOutput(QObject *output)
    output = QObject()
    one.setVideoOutput(output)
    output2 = QObject()
    other.setVideoOutput(output2)

  def test_set_video_sink(self) -> None:
    """What 'setVideoSink' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::setVideoSink(QVideoSink *sink)
    sink = QVideoSink()
    one.setVideoSink(sink)
    sink2 = QVideoSink()
    other.setVideoSink(sink2)

  def test_made(self) -> None:
    """What a new QMediaCaptureSession answers."""
    #  QMediaCaptureSession::QMediaCaptureSession(QObject *parent)
    parent = QObject()
    made = QMediaCaptureSession(parent)
    parent2 = QObject()
    made = QMediaCaptureSession(parent2)
    made = QMediaCaptureSession()

  def test_audio_input_changed(self) -> None:
    """What 'audioInputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::audioInputChanged()
    self.assertEmits(one.audioInputChanged, (), ())
    self.assertEmits(other.audioInputChanged, (), ())

  def test_audio_buffer_input_changed(self) -> None:
    """What 'audioBufferInputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::audioBufferInputChanged()
    self.assertEmits(one.audioBufferInputChanged, (), ())
    self.assertEmits(other.audioBufferInputChanged, (), ())

  def test_camera_changed(self) -> None:
    """What 'cameraChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::cameraChanged()
    self.assertEmits(one.cameraChanged, (), ())
    self.assertEmits(other.cameraChanged, (), ())

  def test_native_video_source_changed(self) -> None:
    """What 'nativeVideoSourceChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::nativeVideoSourceChanged()
    self.assertEmits(one.nativeVideoSourceChanged, (), ())
    self.assertEmits(other.nativeVideoSourceChanged, (), ())

  def test_screen_capture_changed(self) -> None:
    """What 'screenCaptureChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::screenCaptureChanged()
    self.assertEmits(one.screenCaptureChanged, (), ())
    self.assertEmits(other.screenCaptureChanged, (), ())

  def test_window_capture_changed(self) -> None:
    """What 'windowCaptureChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::windowCaptureChanged()
    self.assertEmits(one.windowCaptureChanged, (), ())
    self.assertEmits(other.windowCaptureChanged, (), ())

  def test_video_frame_input_changed(self) -> None:
    """What 'videoFrameInputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::videoFrameInputChanged()
    self.assertEmits(one.videoFrameInputChanged, (), ())
    self.assertEmits(other.videoFrameInputChanged, (), ())

  def test_image_capture_changed(self) -> None:
    """What 'imageCaptureChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::imageCaptureChanged()
    self.assertEmits(one.imageCaptureChanged, (), ())
    self.assertEmits(other.imageCaptureChanged, (), ())

  def test_recorder_changed(self) -> None:
    """What 'recorderChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::recorderChanged()
    self.assertEmits(one.recorderChanged, (), ())
    self.assertEmits(other.recorderChanged, (), ())

  def test_video_output_changed(self) -> None:
    """What 'videoOutputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::videoOutputChanged()
    self.assertEmits(one.videoOutputChanged, (), ())
    self.assertEmits(other.videoOutputChanged, (), ())

  def test_audio_output_changed(self) -> None:
    """What 'audioOutputChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaCaptureSession::audioOutputChanged()
    self.assertEmits(one.audioOutputChanged, (), ())
    self.assertEmits(other.audioOutputChanged, (), ())
