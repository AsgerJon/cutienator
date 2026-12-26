"""
TestQMediaFormat asks each function of QMediaFormat what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMimeDatabase, QMimeType
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QMediaFormat

from tests.charon_test import CharonTest


class TestQMediaFormat(CharonTest):
  """The functions of QMediaFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaFormat(QMediaFormat.FileFormat.UnspecifiedFormat)
    self.other = QMediaFormat()

  def test_file_format_name(self) -> None:
    """What 'fileFormatName' answers."""
    #  QString QMediaFormat::fileFormatName(FileFormat fileFormat)
    self.assertAnswer(
        QMediaFormat.fileFormatName(
            QMediaFormat.FileFormat.UnspecifiedFormat),
        'Unspecified')
    self.assertAnswer(
        QMediaFormat.fileFormatName(QMediaFormat.FileFormat.Wave), 'Wave')

  def test_audio_codec_name(self) -> None:
    """What 'audioCodecName' answers."""
    #  QString QMediaFormat::audioCodecName(AudioCodec codec)
    self.assertAnswer(
        QMediaFormat.audioCodecName(QMediaFormat.AudioCodec.Unspecified),
        'Unspecified')
    self.assertAnswer(
        QMediaFormat.audioCodecName(QMediaFormat.AudioCodec.ALAC), 'ALAC')

  def test_video_codec_name(self) -> None:
    """What 'videoCodecName' answers."""
    #  QString QMediaFormat::videoCodecName(VideoCodec codec)
    self.assertAnswer(
        QMediaFormat.videoCodecName(QMediaFormat.VideoCodec.Unspecified),
        'Unspecified')
    self.assertAnswer(
        QMediaFormat.videoCodecName(QMediaFormat.VideoCodec.MotionJPEG),
        'MotionJPEG')

  def test_file_format_description(self) -> None:
    """What 'fileFormatDescription' answers."""
    #  QString QMediaFormat::fileFormatDescription(QMediaFormat::FileFormat
    #      fileFormat)
    self.assertAnswer(
        QMediaFormat.fileFormatDescription(
            QMediaFormat.FileFormat.UnspecifiedFormat),
        'Unspecified File Format')
    self.assertAnswer(
        QMediaFormat.fileFormatDescription(QMediaFormat.FileFormat.Wave),
        'Wave Audio File Format (WAVE)')

  def test_audio_codec_description(self) -> None:
    """What 'audioCodecDescription' answers."""
    #  QString QMediaFormat::audioCodecDescription(QMediaFormat::AudioCodec
    #      codec)
    self.assertAnswer(
        QMediaFormat.audioCodecDescription(
            QMediaFormat.AudioCodec.Unspecified),
        'Unspecified Audio Codec')
    self.assertAnswer(
        QMediaFormat.audioCodecDescription(QMediaFormat.AudioCodec.ALAC),
        'Apple Lossless Audio Codec (ALAC)')

  def test_video_codec_description(self) -> None:
    """What 'videoCodecDescription' answers."""
    #  QString QMediaFormat::videoCodecDescription(QMediaFormat::VideoCodec
    #      codec)
    self.assertAnswer(
        QMediaFormat.videoCodecDescription(
            QMediaFormat.VideoCodec.Unspecified),
        'Unspecified Video Codec')
    self.assertAnswer(
        QMediaFormat.videoCodecDescription(
            QMediaFormat.VideoCodec.MotionJPEG),
        'MotionJPEG')

  def test_file_format(self) -> None:
    """What 'fileFormat' answers."""
    one, other = self.one, self.other
    #  FileFormat QMediaFormat::fileFormat() const
    self.assertAnswer(
        one.fileFormat(), QMediaFormat.FileFormat.UnspecifiedFormat)
    self.assertAnswer(
        other.fileFormat(), QMediaFormat.FileFormat.UnspecifiedFormat)

  def test_video_codec(self) -> None:
    """What 'videoCodec' answers."""
    one, other = self.one, self.other
    #  VideoCodec QMediaFormat::videoCodec() const
    self.assertAnswer(one.videoCodec(), QMediaFormat.VideoCodec.Unspecified)
    self.assertAnswer(
        other.videoCodec(), QMediaFormat.VideoCodec.Unspecified)

  def test_audio_codec(self) -> None:
    """What 'audioCodec' answers."""
    one, other = self.one, self.other
    #  AudioCodec QMediaFormat::audioCodec() const
    self.assertAnswer(one.audioCodec(), QMediaFormat.AudioCodec.Unspecified)
    self.assertAnswer(
        other.audioCodec(), QMediaFormat.AudioCodec.Unspecified)

  def test_is_supported(self) -> None:
    """What 'isSupported' answers."""
    one, other = self.one, self.other
    #  bool QMediaFormat::isSupported(ConversionMode mode) const
    self.assertAnswer(
        one.isSupported(QMediaFormat.ConversionMode.Decode), False)
    self.assertAnswer(
        other.isSupported(QMediaFormat.ConversionMode.Decode), False)
    self.assertAnswer(
        one.isSupported(QMediaFormat.ConversionMode.Decode), False)
    self.assertAnswer(
        other.isSupported(QMediaFormat.ConversionMode.Decode), False)

  def test_mime_type(self) -> None:
    """What 'mimeType' answers."""
    one, other = self.one, self.other
    #  QMimeType QMediaFormat::mimeType() const
    self.assertAnswer(one.mimeType(), QMimeType())
    self.assertAnswer(other.mimeType(), QMimeType())

  def test_set_file_format(self) -> None:
    """What 'setFileFormat' answers."""
    one, other = self.one, self.other
    #  void QMediaFormat::setFileFormat(FileFormat f)
    one.setFileFormat(QMediaFormat.FileFormat.UnspecifiedFormat)
    other.setFileFormat(QMediaFormat.FileFormat.Wave)
    self.assertAnswer(other.fileFormat(), QMediaFormat.FileFormat.Wave)
    self.assertAnswer(
        other.mimeType(), QMimeDatabase().mimeTypeForName('audio/vnd.wave'))

  def test_set_video_codec(self) -> None:
    """What 'setVideoCodec' answers."""
    one, other = self.one, self.other
    #  void QMediaFormat::setVideoCodec(VideoCodec codec)
    one.setVideoCodec(QMediaFormat.VideoCodec.Unspecified)
    other.setVideoCodec(QMediaFormat.VideoCodec.MotionJPEG)
    self.assertAnswer(other.videoCodec(), QMediaFormat.VideoCodec.MotionJPEG)

  def test_set_audio_codec(self) -> None:
    """What 'setAudioCodec' answers."""
    one, other = self.one, self.other
    #  void QMediaFormat::setAudioCodec(AudioCodec codec)
    one.setAudioCodec(QMediaFormat.AudioCodec.Unspecified)
    other.setAudioCodec(QMediaFormat.AudioCodec.ALAC)
    self.assertAnswer(other.audioCodec(), QMediaFormat.AudioCodec.ALAC)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QMediaFormat::operator==(const QMediaFormat &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QMediaFormat(QMediaFormat.FileFormat.UnspecifiedFormat),
        True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QMediaFormat::operator!=(const QMediaFormat &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QMediaFormat(QMediaFormat.FileFormat.UnspecifiedFormat),
        False)

  def test_made(self) -> None:
    """What a new QMediaFormat answers."""
    one, other = self.one, self.other
    #  QMediaFormat::QMediaFormat(FileFormat format)
    made = QMediaFormat(QMediaFormat.FileFormat.UnspecifiedFormat)
    made = QMediaFormat(QMediaFormat.FileFormat.Wave)
    self.assertAnswer(made.fileFormat(), QMediaFormat.FileFormat.Wave)
    self.assertAnswer(
        made.mimeType(), QMimeDatabase().mimeTypeForName('audio/vnd.wave'))
    made = QMediaFormat()
    #  QMediaFormat::QMediaFormat(const QMediaFormat &other)
    made = QMediaFormat(other)
    made = QMediaFormat(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMediaFormat::swap(QMediaFormat &other)
    one.swap(other)
    other.swap(one)

  def test_supported_file_formats(self) -> None:
    """What 'supportedFileFormats' answers."""
    one, other = self.one, self.other
    #  QList<FileFormat> QMediaFormat::supportedFileFormats(ConversionMode m)
    one.supportedFileFormats(QMediaFormat.ConversionMode.Decode)
    other.supportedFileFormats(QMediaFormat.ConversionMode.Decode)

  def test_supported_video_codecs(self) -> None:
    """What 'supportedVideoCodecs' answers."""
    one, other = self.one, self.other
    #  QList<VideoCodec> QMediaFormat::supportedVideoCodecs(ConversionMode m)
    one.supportedVideoCodecs(QMediaFormat.ConversionMode.Decode)
    other.supportedVideoCodecs(QMediaFormat.ConversionMode.Decode)

  def test_supported_audio_codecs(self) -> None:
    """What 'supportedAudioCodecs' answers."""
    one, other = self.one, self.other
    #  QList<AudioCodec> QMediaFormat::supportedAudioCodecs(ConversionMode m)
    one.supportedAudioCodecs(QMediaFormat.ConversionMode.Decode)
    other.supportedAudioCodecs(QMediaFormat.ConversionMode.Decode)

  def test_resolve_for_encoding(self) -> None:
    """What 'resolveForEncoding' answers."""
    one, other = self.one, self.other
    #  void QMediaFormat::resolveForEncoding(ResolveFlags flags)
    one.resolveForEncoding(QMediaFormat.ResolveFlags.RequiresVideo)
    self.assertAnswer(one.fileFormat(), QMediaFormat.FileFormat.MPEG4)
    self.assertAnswer(one.videoCodec(), QMediaFormat.VideoCodec.MPEG4)
    self.assertAnswer(one.audioCodec(), QMediaFormat.AudioCodec.AAC)
    self.assertAnswer(
        one.mimeType(), QMimeDatabase().mimeTypeForName('video/mp4'))
    other.resolveForEncoding(QMediaFormat.ResolveFlags.RequiresVideo)
    self.assertAnswer(other.fileFormat(), QMediaFormat.FileFormat.MPEG4)
    self.assertAnswer(other.videoCodec(), QMediaFormat.VideoCodec.MPEG4)
    self.assertAnswer(other.audioCodec(), QMediaFormat.AudioCodec.AAC)
    self.assertAnswer(
        other.mimeType(), QMimeDatabase().mimeTypeForName('video/mp4'))
