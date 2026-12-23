"""
QPlatformMediaCaptureSession binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMediaCaptureSession in
#  'QtMultimedia/private/qplatformmediacapture_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional

  from . import (
      QMediaCaptureSession, QPlatformCamera, QPlatformImageCapture,
      QPlatformMediaRecorder, QPlatformSurfaceCapture,
      QPlatformVideoFrameInput, QPlatformVideoSource
  )


class QPlatformMediaCaptureSession(QObject):
  """
  The cute side of Qt's QPlatformMediaCaptureSession: what Qt has behind a
  QMediaCaptureSession, made by the plugin of Qt that records on the system.
  'QMediaCaptureSession.platformSession()' gives it, and it gives what Qt has
  behind each thing the session was given. What a program gains by it is the
  pictures themselves, each as it comes, from a camera, a screen or a window:

    session = QMediaCaptureSession()
    capture = QScreenCapture()
    session.setScreenCapture(capture)
    source = session.platformSession().screenCapture()
    source.newVideoFrame.connect(self.look)
    capture.start()

  It is built on the cute 'QObject', as Qt's QPlatformMediaCaptureSession is
  built on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by its
  public 'QMediaCaptureSession.platformSession()'.

  What exists
  -----------

  14 names: 'captureSession', 'camera', 'screenCapture', 'windowCapture',
  'videoFrameInput', 'imageCapture', 'mediaRecorder', 'activeVideoSources'
  and the signals 'cameraChanged', 'screenCaptureChanged',
  'windowCaptureChanged', 'videoFrameInputChanged', 'imageCaptureChanged' and
  'encoderChanged'.

  What is left out, and why
  -------------------------

  - 'setCamera', 'setScreenCapture', 'setWindowCapture',
    'setVideoFrameInput', 'setImageCapture', 'setMediaRecorder',
    'setVideoPreview' and 'setCaptureSession': Qt's own wiring. The functions
    of QMediaCaptureSession call them, and call them again as the QCamera,
    the QMediaRecorder or the QVideoSink goes. Called by a program, nothing
    does: the plugin goes on reading what is gone, which ended the program. A
    program calls 'QMediaCaptureSession.setCamera' and the others. Pictures
    of one camera go to a second place by connecting its 'newVideoFrame' to
    the 'setVideoFrame' of another QVideoSink.
  - 'setAudioInput', 'setAudioBufferInput' and 'setAudioOutput': they take
    objects Qt hands to no program.

  What to expect
  --------------

  - Which functions give something depends on the plugin. Qt's plugin for
    FFmpeg, the one Qt takes by default, has them all. That for GStreamer has
    no screen, no window and no frames of a program.
  - Qt removes it together with its QMediaCaptureSession. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. A program does not remove it:
    'deleteLater' raises 'RuntimeError'.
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
  __qt_class__ = 'QPlatformMediaCaptureSession'
  #  The signals Qt declares in QPlatformMediaCaptureSession, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'cameraChanged', 'screenCaptureChanged', 'windowCaptureChanged',
      'videoFrameInputChanged', 'imageCaptureChanged', 'encoderChanged',
  )

  #  A program may use a QPlatformMediaCaptureSession and may not make one: a
  #  QMediaCaptureSession alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QMediaCaptureSession'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def captureSession(self) -> Optional[QMediaCaptureSession]:
    """
    Calls Qt's 'QMediaCaptureSession
    *QPlatformMediaCaptureSession::captureSession() const': the
    QMediaCaptureSession this stands behind.

    Returns
    -------

    Optional[QMediaCaptureSession]
      The cute object standing for what Qt gave back. None where Qt gave back
      no object.
    """
    #  QMediaCaptureSession *QPlatformMediaCaptureSession::captureSession()
    #      const
    address = self.uglySide.call(
        'ritual_cute_platform_session_capture_session')
    from . import QMediaCaptureSession
    return QMediaCaptureSession._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def camera(self) -> Optional[QPlatformCamera]:
    """
    Calls Qt's 'QPlatformCamera *QPlatformMediaCaptureSession::camera()':
    what Qt has behind the QCamera of the session.

    Returns
    -------

    Optional[QPlatformCamera]
      The cute object standing for what Qt gave back. None where the session
      has no QCamera.
    """
    #  QPlatformCamera *QPlatformMediaCaptureSession::camera()
    address = self.uglySide.call('ritual_cute_platform_session_camera')
    from . import QPlatformCamera
    return QPlatformCamera._cuteAt(address)

  def screenCapture(self) -> Optional[QPlatformSurfaceCapture]:
    """
    Calls Qt's 'QPlatformSurfaceCapture
    *QPlatformMediaCaptureSession::screenCapture()': what Qt has behind the
    QScreenCapture of the session.

    Returns
    -------

    Optional[QPlatformSurfaceCapture]
      The cute object standing for what Qt gave back. None where the session
      has no QScreenCapture, or the plugin captures no screen.
    """
    #  QPlatformSurfaceCapture *QPlatformMediaCaptureSession::screenCapture()
    address = self.uglySide.call(
        'ritual_cute_platform_session_screen_capture')
    from . import QPlatformSurfaceCapture
    return QPlatformSurfaceCapture._cuteAt(address)

  def windowCapture(self) -> Optional[QPlatformSurfaceCapture]:
    """
    Calls Qt's 'QPlatformSurfaceCapture
    *QPlatformMediaCaptureSession::windowCapture()': what Qt has behind the
    QWindowCapture of the session.

    Returns
    -------

    Optional[QPlatformSurfaceCapture]
      The cute object standing for what Qt gave back. None where the session
      has no QWindowCapture, or the plugin captures no window.
    """
    #  QPlatformSurfaceCapture *QPlatformMediaCaptureSession::windowCapture()
    address = self.uglySide.call(
        'ritual_cute_platform_session_window_capture')
    from . import QPlatformSurfaceCapture
    return QPlatformSurfaceCapture._cuteAt(address)

  def videoFrameInput(self) -> Optional[QPlatformVideoFrameInput]:
    """
    Calls Qt's 'QPlatformVideoFrameInput
    *QPlatformMediaCaptureSession::videoFrameInput()': what Qt has behind the
    QVideoFrameInput of the session.

    Returns
    -------

    Optional[QPlatformVideoFrameInput]
      The cute object standing for what Qt gave back. None where the session
      has no QVideoFrameInput, or the plugin takes no frames of a program.
    """
    #  QPlatformVideoFrameInput
    #      *QPlatformMediaCaptureSession::videoFrameInput()
    address = self.uglySide.call(
        'ritual_cute_platform_session_video_frame_input')
    from . import QPlatformVideoFrameInput
    return QPlatformVideoFrameInput._cuteAt(address)

  def imageCapture(self) -> Optional[QPlatformImageCapture]:
    """
    Calls Qt's 'QPlatformImageCapture
    *QPlatformMediaCaptureSession::imageCapture()': what Qt has behind the
    QImageCapture of the session.

    Returns
    -------

    Optional[QPlatformImageCapture]
      The cute object standing for what Qt gave back. None where the session
      has no QImageCapture.
    """
    #  QPlatformImageCapture *QPlatformMediaCaptureSession::imageCapture()
    address = self.uglySide.call(
        'ritual_cute_platform_session_image_capture')
    from . import QPlatformImageCapture
    return QPlatformImageCapture._cuteAt(address)

  def mediaRecorder(self) -> Optional[QPlatformMediaRecorder]:
    """
    Calls Qt's 'QPlatformMediaRecorder
    *QPlatformMediaCaptureSession::mediaRecorder()': what Qt has behind the
    QMediaRecorder of the session, as 'QMediaRecorder.platformRecoder()'
    gives it.

    Returns
    -------

    Optional[QPlatformMediaRecorder]
      The cute object standing for what Qt gave back. None where the session
      has no QMediaRecorder.
    """
    #  QPlatformMediaRecorder *QPlatformMediaCaptureSession::mediaRecorder()
    from ..QtMultimedia import QMediaCaptureSession
    from ..QtMultimedia import QMediaRecorder
    address = self.uglySide.call(
        'ritual_cute_platform_session_media_recorder')
    if address is None:
      return None
    #  It is no QObject, so the cute QMediaRecorder tells of its end.
    session = QPlatformMediaCaptureSession.captureSession(self)
    return QMediaRecorder.platformRecoder(
        QMediaCaptureSession.recorder(session))

  def cameraChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaCaptureSession::cameraChanged()': the
    signal sent as the session got another QCamera, or none.
    """
    #  void QPlatformMediaCaptureSession::cameraChanged()
    self.uglySide.call('ritual_cute_platform_session_camera_changed')

  def screenCaptureChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaCaptureSession::screenCaptureChanged()':
    the signal sent as the session got another QScreenCapture, or none.
    """
    #  void QPlatformMediaCaptureSession::screenCaptureChanged()
    self.uglySide.call('ritual_cute_platform_session_screen_capture_changed')

  def windowCaptureChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaCaptureSession::windowCaptureChanged()':
    the signal sent as the session got another QWindowCapture, or none.
    """
    #  void QPlatformMediaCaptureSession::windowCaptureChanged()
    self.uglySide.call('ritual_cute_platform_session_window_capture_changed')

  def videoFrameInputChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaCaptureSession::videoFrameInputChanged()':
    the signal sent as the session got another QVideoFrameInput, or none.
    """
    #  void QPlatformMediaCaptureSession::videoFrameInputChanged()
    self.uglySide.call(
        'ritual_cute_platform_session_video_frame_input_changed')

  def imageCaptureChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaCaptureSession::imageCaptureChanged()':
    the signal sent as the session got another QImageCapture, or none.
    """
    #  void QPlatformMediaCaptureSession::imageCaptureChanged()
    self.uglySide.call('ritual_cute_platform_session_image_capture_changed')

  def encoderChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaCaptureSession::encoderChanged()': the
    signal sent as the session got another QMediaRecorder, or none.
    """
    #  void QPlatformMediaCaptureSession::encoderChanged()
    self.uglySide.call('ritual_cute_platform_session_encoder_changed')

  def activeVideoSources(self) -> List[QPlatformVideoSource]:
    """
    Calls Qt's 'std::vector<QPlatformVideoSource *>
    QPlatformMediaCaptureSession::activeVideoSources()': those of the session
    that give pictures now. The first of them is the one that is recorded and
    shown.

    Returns
    -------

    List[QPlatformVideoSource]
      The cute objects standing for what Qt gave back, each of its own class:
      first what is behind the QVideoFrameInput, then behind the QCamera, the
      QScreenCapture and the QWindowCapture.
    """
    #  std::vector<QPlatformVideoSource *>
    #      QPlatformMediaCaptureSession::activeVideoSources()
    #  Qt looks at four, so eight places are enough.
    places = (ctypes.c_void_p * 8)()
    count = self.uglySide.call(
        'ritual_cute_platform_session_active_video_sources',
        ctypes.addressof(places), len(places),
    )
    from . import QPlatformVideoSource
    return [QPlatformVideoSource._cuteAt(places[at]) for at in range(count)]
