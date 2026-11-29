"""Exporter writes a project of Cute Video to a video file."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QRectF, QSize, QUrl
from cutienator.QtGui import QImage, QPainter
from cutienator.QtMultimedia import QAudioBufferInput, QMediaCaptureSession
from cutienator.QtMultimedia import QMediaFormat, QMediaRecorder
from cutienator.QtMultimedia import QVideoFrame, QVideoFrameInput

from ._compositor import Compositor
from ._frame_bank import FrameBank
from ._pump import Pump
from ._sound_mixer import SoundMixer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Tuple

  from ._project import Project

  #  Told how many frames are done of how many; gives False to cancel.
  Progress = Callable[[int, int], bool]


class Exporter:
  """
  Writes a project to an MP4 file, frame by frame. Each frame is drawn
  by the 'Compositor' from the frames of a silent 'FrameBank' of its
  own, which seeks each file to the time wanted and waits for the frame,
  and is handed to Qt's 'QMediaRecorder' through a 'QVideoFrameInput'.
  The sound of each frame's time comes from a 'SoundMixer', through a
  'QAudioBufferInput', each stamped with its time.

  The video is H.264 where the Qt here can write it, and otherwise what
  Qt picks for MP4; the sound is AAC.

  With no signal to say when Qt takes the next frame, each is offered
  until it is taken, Qt's events running in between.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _send(offer: Callable[[], bool], what: str) -> None:
    """Offers something to the recorder until it is taken."""
    if not Pump.until(offer, Exporter.WAIT_SECONDS):
      infoSpec = """The recorder took no %s in %d seconds."""
      raise OSError(infoSpec % (what, Exporter.WAIT_SECONDS))

  @staticmethod
  def _createFormat() -> QMediaFormat:
    """Gives the format of the file: MP4, H.264 where it can be written,
    AAC."""
    chosen = QMediaFormat(QMediaFormat.FileFormat.MPEG4)
    chosen.setAudioCodec(QMediaFormat.AudioCodec.AAC)
    chosen.setVideoCodec(QMediaFormat.VideoCodec.H264)
    if not chosen.isSupported(QMediaFormat.ConversionMode.Encode):
      chosen.setVideoCodec(QMediaFormat.VideoCodec.Unspecified)
    return chosen

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  WAIT_SECONDS = 30

  #  Fallback Variables

  #  Private Variables
  __export_project__ = None
  __export_path__ = None
  __export_size__ = (1280, 720)
  __export_rate__ = 30

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Project:
    """Gives the project written."""
    if self.__export_project__ is None:
      raise MissingVariable(self, '__export_project__', object)
    return self.__export_project__

  def getFrameCount(self) -> int:
    """Gives how many frames the file has."""
    length = self.getProject().getLength()
    return int(math.ceil(length * self.__export_rate__ / 1000.0))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setProject(self, project: Project) -> None:
    """Sets the project written."""
    self.__export_project__ = project

  def setTarget(self, path: str, size: Tuple[int, int], rate: int) -> None:
    """Sets the file written, its width and height, and its frames a
    second."""
    self.__export_path__ = os.path.abspath(path)
    self.__export_size__ = (int(size[0]), int(size[1]))
    self.__export_rate__ = int(rate)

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

  def _drawFrame(self, bank: FrameBank, at: float) -> QImage:
    """Draws the picture of a time of the timeline."""
    project = self.getProject()
    width, height = self.__export_size__
    frames = {}
    clip = project.getPictureAt(at)
    if clip is not None and clip.getKind() == 'video':
      image = bank.get(clip.getMedia()).frameAt(clip.getSourceTime(at))
      if image is not None:
        frames[clip] = image
    canvas = QImage(width, height, QImage.Format.Format_RGB32)
    painter = QPainter(canvas)
    Compositor.paint(painter, QRectF(0, 0, width, height), project, at,
                     frames)
    painter.end()
    return canvas

  def run(self, progress: Progress) -> bool:
    """
    Writes the file, telling 'progress' after each frame, and gives
    True when it is whole; False when 'progress' cancelled it, and the
    part written is removed.

    Raises
    ------

    OSError
      The recorder refused the file, or failed while writing it.
    """
    project, path = self.getProject(), self.__export_path__
    width, height = self.__export_size__
    rate = self.__export_rate__
    mixer = SoundMixer()
    sounding = mixer.prepare(project)
    session, frames = QMediaCaptureSession(), QVideoFrameInput()
    session.setVideoFrameInput(frames)
    sounds = None
    if sounding:
      sounds = QAudioBufferInput()
      session.setAudioBufferInput(sounds)
    recorder = QMediaRecorder()
    session.setRecorder(recorder)
    recorder.setMediaFormat(self._createFormat())
    recorder.setOutputLocation(QUrl.fromLocalFile(path))
    recorder.setVideoResolution(QSize(width, height))
    recorder.setVideoFrameRate(float(rate))
    recorder.setQuality(QMediaRecorder.Quality.HighQuality)
    recorder.record()
    if recorder.error() != QMediaRecorder.Error.NoError:
      raise OSError(recorder.errorString())
    bank = FrameBank()
    count, done = self.getFrameCount(), True
    perFrame = mixer.RATE // rate
    try:
      for index in range(count):
        at = index * 1000.0 / rate
        frame = QVideoFrame(self._drawFrame(bank, at))
        frame.setStartTime(int(at * 1000))
        frame.setEndTime(int((index + 1) * 1e6 / rate))
        self._send(lambda: frames.sendVideoFrame(frame), 'frame')
        if sounds is not None:
          buffer = mixer.createBuffer(project, at, perFrame)
          self._send(lambda: sounds.sendAudioBuffer(buffer), 'sound')
        if not progress(index + 1, count):
          done = False
          break
    finally:
      bank.close()
      recorder.stop()
      Pump.until(lambda: recorder.recorderState()
                 == QMediaRecorder.RecorderState.StoppedState,
                 self.WAIT_SECONDS)
    if recorder.error() != QMediaRecorder.Error.NoError:
      raise OSError(recorder.errorString())
    if not done and os.path.exists(path):
      os.remove(path)
    return done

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
