"""
The 'cutienator.QtMultimedia' package provides the cute classes of the
part of Qt named QtMultimedia, under the name PySide6 has for it.

  from cutienator.QtMultimedia import QAudioFormat, QMediaTimeRange

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QAudioFormat',
    'QMediaTimeRange',
    'QAudioBuffer',
    'QAudioBufferOutput',
    'QAudioDecoder',
    'QAudioDevice',
    'QCameraDevice',
    'QCameraFormat',
    'QMediaDevices',
    'QMediaFormat',
    'QMediaMetaData',
    'QPlaybackOptions',
    'QWaveDecoder',
    'QAudioInput',
    'QAudioOutput',
    'QAudioSink',
    'QAudioSource',
    'QSoundEffect',
    'QAbstractVideoBuffer',
    'QVideoFrame',
    'QVideoFrameFormat',
    'QCapturableWindow',
    'QVideoSink',
    'QPlatformVideoSink',
    'QAudioBufferInput',
    'QCamera',
    'QImageCapture',
    'QMediaCaptureSession',
    'QMediaRecorder',
    'QMediaEncoderSettings',
    'QPlatformMediaRecorder',
    'QPlatformVideoSource',
    'QPlatformCamera',
    'QPlatformSurfaceCapture',
    'QPlatformVideoFrameInput',
    'QImageEncoderSettings',
    'QPlatformImageCapture',
    'QPlatformMediaCaptureSession',
    'QScreenCapture',
    'QVideoFrameInput',
    'QWindowCapture',
    'QMediaPlayer',
    'QAudio',
    'QtAudio',
    'QtVideo',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_audio_format import QAudioFormat
  from ._q_media_time_range import QMediaTimeRange
  from ._q_audio_buffer import QAudioBuffer
  from ._q_audio_buffer_output import QAudioBufferOutput
  from ._q_audio_decoder import QAudioDecoder
  from ._q_audio_device import QAudioDevice
  from ._q_camera_device import QCameraDevice
  from ._q_camera_format import QCameraFormat
  from ._q_media_devices import QMediaDevices
  from ._q_media_format import QMediaFormat
  from ._q_media_meta_data import QMediaMetaData
  from ._q_playback_options import QPlaybackOptions
  from ._q_wave_decoder import QWaveDecoder
  from ._q_audio_input import QAudioInput
  from ._q_audio_output import QAudioOutput
  from ._q_audio_sink import QAudioSink
  from ._q_audio_source import QAudioSource
  from ._q_sound_effect import QSoundEffect
  from ._q_abstract_video_buffer import QAbstractVideoBuffer
  from ._q_video_frame import QVideoFrame
  from ._q_video_frame_format import QVideoFrameFormat
  from ._q_capturable_window import QCapturableWindow
  from ._q_video_sink import QVideoSink
  from ._q_platform_video_sink import QPlatformVideoSink
  from ._q_audio_buffer_input import QAudioBufferInput
  from ._q_camera import QCamera
  from ._q_image_capture import QImageCapture
  from ._q_media_capture_session import QMediaCaptureSession
  from ._q_media_recorder import QMediaRecorder
  from ._q_media_encoder_settings import QMediaEncoderSettings
  from ._q_platform_media_recorder import QPlatformMediaRecorder
  from ._q_platform_video_source import QPlatformVideoSource
  from ._q_platform_camera import QPlatformCamera
  from ._q_platform_surface_capture import QPlatformSurfaceCapture
  from ._q_platform_video_frame_input import QPlatformVideoFrameInput
  from ._q_image_encoder_settings import QImageEncoderSettings
  from ._q_platform_image_capture import QPlatformImageCapture
  from ._q_platform_media_capture_session import QPlatformMediaCaptureSession
  from ._q_screen_capture import QScreenCapture
  from ._q_video_frame_input import QVideoFrameInput
  from ._q_window_capture import QWindowCapture
  from ._q_media_player import QMediaPlayer
  from . import QAudio
  from . import QtAudio
  from . import QtVideo
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QAudioFormat': '_q_audio_format',
      'QMediaTimeRange': '_q_media_time_range',
      'QAudioBuffer': '_q_audio_buffer',
      'QAudioBufferOutput': '_q_audio_buffer_output',
      'QAudioDecoder': '_q_audio_decoder',
      'QAudioDevice': '_q_audio_device',
      'QCameraDevice': '_q_camera_device',
      'QCameraFormat': '_q_camera_format',
      'QMediaDevices': '_q_media_devices',
      'QMediaFormat': '_q_media_format',
      'QMediaMetaData': '_q_media_meta_data',
      'QPlaybackOptions': '_q_playback_options',
      'QWaveDecoder': '_q_wave_decoder',
      'QAudioInput': '_q_audio_input',
      'QAudioOutput': '_q_audio_output',
      'QAudioSink': '_q_audio_sink',
      'QAudioSource': '_q_audio_source',
      'QSoundEffect': '_q_sound_effect',
      'QAbstractVideoBuffer': '_q_abstract_video_buffer',
      'QVideoFrame': '_q_video_frame',
      'QVideoFrameFormat': '_q_video_frame_format',
      'QCapturableWindow': '_q_capturable_window',
      'QVideoSink': '_q_video_sink',
      'QPlatformVideoSink': '_q_platform_video_sink',
      'QAudioBufferInput': '_q_audio_buffer_input',
      'QCamera': '_q_camera',
      'QImageCapture': '_q_image_capture',
      'QMediaCaptureSession': '_q_media_capture_session',
      'QMediaRecorder': '_q_media_recorder',
      'QMediaEncoderSettings': '_q_media_encoder_settings',
      'QPlatformMediaRecorder': '_q_platform_media_recorder',
      'QPlatformVideoSource': '_q_platform_video_source',
      'QPlatformCamera': '_q_platform_camera',
      'QPlatformSurfaceCapture': '_q_platform_surface_capture',
      'QPlatformVideoFrameInput': '_q_platform_video_frame_input',
      'QImageEncoderSettings': '_q_image_encoder_settings',
      'QPlatformImageCapture': '_q_platform_image_capture',
      'QPlatformMediaCaptureSession': '_q_platform_media_capture_session',
      'QScreenCapture': '_q_screen_capture',
      'QVideoFrameInput': '_q_video_frame_input',
      'QWindowCapture': '_q_window_capture',
      'QMediaPlayer': '_q_media_player',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QAudio',
      'QtAudio',
      'QtVideo',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_abstract_video_buffer',
       'QAbstractVideoBuffer.MapData'):
          'QAbstractVideoBuffer.MapData',
      ('_q_media_time_range',
       'QMediaTimeRange.Interval'):
          'QMediaTimeRange.Interval',
      ('_q_video_frame',
       'QVideoFrame.PaintOptions'):
          'QVideoFrame.PaintOptions',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtMultimedia import QAudioFormat'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
