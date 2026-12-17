"""
QPlatformVideoFrameInput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVideoFrameInput in
#  'QtMultimedia/private/qplatformvideoframeinput_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from . import QPlatformVideoSource


class QPlatformVideoFrameInput(QPlatformVideoSource):
  """
  The cute side of Qt's QPlatformVideoFrameInput: what Qt has behind a
  QVideoFrameInput, by which a program records frames of its own.
  'QPlatformMediaCaptureSession.videoFrameInput()' gives it. Its
  'newVideoFrame' tells of each frame 'QVideoFrameInput.sendVideoFrame' was
  given and took:

    session.setVideoFrameInput(frames)
    source = session.platformSession().videoFrameInput()
    source.newVideoFrame.connect(self.look)
    frames.sendVideoFrame(frame)

  It is built on the cute 'QPlatformVideoSource', as Qt's
  QPlatformVideoFrameInput is built on Qt's QPlatformVideoSource, and has
  everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QPlatformMediaCaptureSession.videoFrameInput()'.

  What exists
  -----------

  What QPlatformVideoSource has, and the signal 'encoderUpdated'.

  What is left out, and why
  -------------------------

  - 'encoderInterface' and 'setEncoderInterface': Qt's own wiring between the
    frames and the part of the plugin that writes the file. Its class,
    QMediaInputEncoderInterface, has nothing for a program.

  What to expect
  --------------

  - It is always active: 'setActive' does nothing, 'isActive' is True, and
    there is never an error.
  - A frame is taken once something is to have it, a QVideoSink of the
    session or a recording. 'sendVideoFrame' gives False before that, and
    'newVideoFrame' is not sent.
  - Qt removes it together with its QVideoFrameInput. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. A program does not remove it: 'deleteLater'
    raises 'RuntimeError'.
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
  __qt_class__ = 'QPlatformVideoFrameInput'
  #  The signals Qt declares in QPlatformVideoFrameInput, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('encoderUpdated',)

  #  A program may use a QPlatformVideoFrameInput and may not make one: a
  #  QVideoFrameInput alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QVideoFrameInput'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def encoderUpdated(self) -> None:
    """
    Calls Qt's 'void QPlatformVideoFrameInput::encoderUpdated()': the signal
    sent as a recording begins to take the frames, or ends to, and as it is
    ready for the next one. 'QVideoFrameInput.readyToSendVideoFrame' is what
    a program listens to.
    """
    #  void QPlatformVideoFrameInput::encoderUpdated()
    self.uglySide.call(
        'ritual_cute_platform_video_frame_input_encoder_updated')
