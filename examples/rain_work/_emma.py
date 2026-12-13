"""Emma compiles the animation of a sheet of RainWork: every frame drawn
fine beforehand, kept, played at its exact rate, and exported as a GIF
or an MP4 video."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from cutienator.QtCore import QByteArray, QSize
from cutienator.QtCore import Qt, QTimer, QUrl
from cutienator.QtGui import QImage
from cutienator.QtWidgets import QApplication

from ._parameter import Parameter
from ._png_packer import PngPacker
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional, Tuple

  from cutienator.QtCore import QObject

  from ._plot_canvas import PlotCanvas

  #  Told how many steps are done of how many; gives False to cancel.
  Progress = Callable[[int, int], bool]
  FrameAction = Callable[[Optional[QImage]], None]


class Emma:
  """
  The compiled animation of a sheet. Where playing live computes each
  frame as it is shown, and so plays as fast as the frames compute,
  Emma computes them all first, fine, and then shows them at exactly
  the rate chosen, however long each took. A frame shows what the
  canvas shows, at the size of the canvas or at a size of its own of
  the same shape: more pixels, or fewer, of the same plane.

  Compiling
  ---------

  'compile' steps the chosen parameters as playing would, by '1 / rate'
  seconds a frame, each as its range, sweep and bounce tell, starting
  from the values they have; see 'planValues'. Each frame is drawn by
  the canvas with those values, without touching the sheet, and kept as
  a PNG in memory: lossless, a tenth or less of its pixels, and quick
  to unpack. Frames are packed by 'PngPacker' on 'PACKERS' threads while
  the next frame is drawn, the card computing it; at most
  'MOST_WAITING' frames wait to be packed, so memory stays small. The
  length that loops without a seam is a whole sweep of each parameter,
  twice where it bounces; 'findLoopSeconds' gives it.

  Playing
  -------

  'play' shows the frames in a loop through a function, as the canvas
  showing a frame instead of the plane, see 'PlotCanvas.setShownFrame'.
  A timer of Qt ticks, and each tick shows the frame of the time passed,
  so a late tick never slows the animation, it only skips a frame.

  A compilation belongs to the sheet as it was: 'isStale' tells whether
  the sheet, or the size of the canvas, changed since.

  Exporting
  ---------

  - 'exportMp4': through Qt's 'QMediaRecorder', each frame handed to it
    as a 'QVideoFrame' through a 'QVideoFrameInput', as Cute Video
    exports; H.264 where the Qt here can write it.
  - 'exportGif': through Pillow, which is optional, as torch is; a GIF
    has 256 colors a frame, chosen for each frame, and times frames in
    hundredths of a second, so 30 frames a second plays as about 33.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _waitFor(test: Callable[[], bool], seconds: float) -> bool:
    """Runs Qt's events until a test holds, at most for a number of
    seconds, and gives whether it held: for the recorder, which takes a
    frame when it is ready for it."""
    ends = time.perf_counter() + seconds
    while True:
      QApplication.processEvents()
      if test():
        return True
      if time.perf_counter() > ends:
        return False
      time.sleep(0.001)

  @staticmethod
  def findSignature(sheet: Sheet, width: int, height: int) -> str:
    """Gives what tells whether a compilation still belongs to a sheet:
    the sheet as its file keeps it, and the size of the canvas."""
    data = sheet.toData()
    return json.dumps([data, width, height], sort_keys=True)

  @staticmethod
  def findLoopSeconds(sheet: Sheet, names: List[str]) -> float:
    """Gives the seconds after which the chosen parameters are back
    where they began: the longest of their sweeps, twice for one that
    bounces; 5 seconds where none is chosen."""
    seconds = [parameter.getPeriod() * (
        2.0 if parameter.isBouncing() else 1.0)
               for parameter in sheet.getParameters()
               if parameter.getName() in names]
    return max(seconds) if seconds else 5.0

  @staticmethod
  def planValues(sheet: Sheet, names: List[str], seconds: float,
                 rate: int) -> List[Dict[str, float]]:
    """Gives the values of the parameters at each frame: those chosen
    stepped by '1 / rate' seconds a frame, from where they are now, on
    copies, so the sheet is not touched; the rest as they are."""
    copies = []
    for parameter in sheet.getParameters():
      copy = Parameter.fromData(parameter.toData())
      copies.append((copy, parameter.getName() in names))
    plan = []
    for _ in range(max(1, int(round(seconds * rate)))):
      plan.append({copy.getName(): copy.getValue()
                   for copy, _chosen in copies})
      for copy, chosen in copies:
        if chosen:
          copy.step(1.0 / rate)
    return plan

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FORMAT = 'PNG'
  #  The frame rates offered.
  RATES = (15, 24, 30, 60)
  #  The threads packing frames, and the most frames waiting for them.
  PACKERS = max(1, min(4, (os.cpu_count() or 2) - 2))
  MOST_WAITING = 8
  #  The longest the recorder may take to take a frame, in seconds.
  WAIT_SECONDS = 30
  #  The sizes of a GIF offered, as shares of the frames.
  GIF_SCALES = (('Full size', 1.0), ('Three quarters', 0.75),
                ('Half size', 0.5), ('A third', 1.0 / 3.0))

  #  Fallback Variables

  #  Private Variables
  __emma_frames__ = None
  __emma_rate__ = 30
  __emma_size__ = (0, 0)
  __emma_signature__ = None
  #  The timer of playing, when it began, and what shows a frame.
  __emma_timer__ = None
  __play_began__ = None
  #  The index of the frame shown, so a frame is shown once.
  __shown_index__ = None
  __frame_action__ = None
  #  The last frame unpacked, by index, so a frame shown twice is
  #  unpacked once.
  __kept_index__ = None
  __kept_image__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFrameCount(self) -> int:
    """Gives how many frames are compiled."""
    return len(self.__emma_frames__ or ())

  def isEmpty(self) -> bool:
    """Tells whether no frames are compiled."""
    return not self.getFrameCount()

  def getRate(self) -> int:
    """Gives the frames a second."""
    return self.__emma_rate__

  def getSize(self) -> Tuple[int, int]:
    """Gives the width and the height of the frames."""
    return self.__emma_size__

  def getSeconds(self) -> float:
    """Gives how long the animation runs."""
    return self.getFrameCount() / float(self.getRate())

  def getBytes(self) -> int:
    """Gives the bytes the packed frames take."""
    return sum(frame.size() for frame in self.__emma_frames__ or ())

  def isPlaying(self) -> bool:
    """Tells whether the frames are being played."""
    return self.__play_began__ is not None

  def isStale(self, sheet: Sheet, width: int, height: int) -> bool:
    """Tells whether the sheet, or the size of the canvas, changed since
    the frames were compiled."""
    return self.__emma_signature__ != self.findSignature(sheet, width,
                                                         height)

  def getFrame(self, index: int) -> QImage:
    """
    Gives a frame, unpacked.

    Raises
    ------

    IndexError
      There is no frame of that index.
    """
    if not 0 <= index < self.getFrameCount():
      infoSpec = """Emma has %d frames, no frame %d."""
      raise IndexError(infoSpec % (self.getFrameCount(), index))
    if index != self.__kept_index__:
      self.__kept_image__ = QImage.fromData(self.__emma_frames__[index],
                                            self.FORMAT)
      self.__kept_index__ = index
    return self.__kept_image__

  def describe(self) -> str:
    """Says what is compiled, for the status bar."""
    if self.isEmpty():
      return 'Emma: nothing compiled'
    width, height = self.getSize()
    return 'Emma: %d frames, %d x %d, %d fps, %.1f s, %.0f MB' % (
        self.getFrameCount(), width, height, self.getRate(),
        self.getSeconds(), self.getBytes() / 1.0e6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFrameAction(self, action: FrameAction) -> None:
    """Has a function show each frame played, and None when playing
    stops."""
    self.__frame_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: QObject) -> None:
    """Nothing compiled yet; the timer of playing a child of a Qt
    object."""
    timer = QTimer(parent)
    timer.setTimerType(Qt.TimerType.PreciseTimer)
    timer.timeout.connect(self._tick)
    self.__emma_timer__ = timer
    self.__emma_frames__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compile(self, canvas: PlotCanvas, sheet: Sheet, names: List[str],
              seconds: float, rate: int, progress: Progress,
              size: Optional[Tuple[int, int]] = None) -> bool:
    """
    Compiles the animation of the chosen parameters of a sheet, as the
    class tells, the frames of a size given, else of the size of the
    canvas, telling 'progress' after each frame. Gives True when whole;
    where 'progress' cancels, the frames compiled so far are dropped,
    and it gives False.

    Raises
    ------

    TypeException
      The sheet is not a 'Sheet'.
    ValueError
      The seconds or the rate are not positive, or the size is not.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    if not (seconds > 0.0 and rate > 0):
      infoSpec = """An animation runs a positive time at a positive rate,
      not %r seconds at %r frames a second."""
      raise ValueError(' '.join((infoSpec % (seconds, rate)).split()))
    self.stop()
    shown = (canvas.width(), canvas.height())
    width, height = shown if size is None else size
    plan = self.planValues(sheet, names, seconds, rate)
    pool = ThreadPoolExecutor(self.PACKERS,
                              thread_name_prefix='EmmaPacking')
    jobs = []
    try:
      for index, values in enumerate(plan):
        image = canvas.renderFrame(shown[0], shown[1], values,
                                   (width, height))
        jobs.append(pool.submit(PngPacker.pack,
                                PngPacker.takePixels(image)))
        waiting = [job for job in jobs if not job.done()]
        if len(waiting) > self.MOST_WAITING:
          waiting[0].result()
        if not progress(index + 1, len(plan)):
          for job in jobs:
            job.cancel()
          return False
      frames = [QByteArray(job.result()) for job in jobs]
    finally:
      pool.shutdown(wait=True)
    self.__emma_frames__ = frames
    self.__emma_rate__ = int(rate)
    self.__emma_size__ = (width, height)
    self.__emma_signature__ = self.findSignature(sheet, width, height)
    self.__kept_index__ = self.__kept_image__ = None
    return True

  def clear(self) -> None:
    """Drops the frames."""
    self.stop()
    self.__emma_frames__ = []
    self.__emma_signature__ = None
    self.__kept_index__ = self.__kept_image__ = None

  def play(self) -> None:
    """
    Plays the frames in a loop, from the first.

    Raises
    ------

    ValueError
      Nothing is compiled.
    """
    if self.isEmpty():
      raise ValueError('Emma has no frames to play: compile first.')
    self.__play_began__ = time.perf_counter()
    self.__shown_index__ = None
    self.__emma_timer__.setInterval(max(1, int(500 / self.getRate())))
    self.__emma_timer__.start()
    self._tick()

  def stop(self) -> None:
    """Stops playing, and tells the function of frames None."""
    if self.__play_began__ is None:
      return
    self.__play_began__ = None
    self.__emma_timer__.stop()
    if self.__frame_action__ is not None:
      self.__frame_action__(None)

  def _tick(self) -> None:
    """Shows the frame of the time passed since playing began, where it
    is another than the one shown; the timer ticks twice a frame, so no
    frame is shown late by more than half."""
    if self.__play_began__ is None or self.isEmpty():
      return
    passed = time.perf_counter() - self.__play_began__
    index = int(passed * self.getRate()) % self.getFrameCount()
    if index == self.__shown_index__:
      return
    self.__shown_index__ = index
    if self.__frame_action__ is not None:
      self.__frame_action__(self.getFrame(index))

  def _evenFrame(self, index: int) -> QImage:
    """Gives a frame cut to an even width and height, as H.264 wants,
    in the format the recorder takes."""
    image = self.getFrame(index)
    width, height = image.width() // 2 * 2, image.height() // 2 * 2
    if (width, height) != (image.width(), image.height()):
      image = image.copy(0, 0, width, height)
    return image.convertToFormat(QImage.Format.Format_RGB32)

  def exportMp4(self, path: str, progress: Progress) -> bool:
    """
    Writes the frames to an MP4 file, telling 'progress' after each,
    and gives True when it is whole; False when 'progress' cancelled
    it, and the part written is removed.

    Raises
    ------

    ValueError
      Nothing is compiled.
    OSError
      The recorder refused the file, or failed while writing it.
    """
    from cutienator.QtMultimedia import QMediaCaptureSession
    from cutienator.QtMultimedia import QMediaFormat, QMediaRecorder
    from cutienator.QtMultimedia import QVideoFrame, QVideoFrameInput
    if self.isEmpty():
      raise ValueError('Emma has no frames to export: compile first.')
    first = self._evenFrame(0)
    session, frames = QMediaCaptureSession(), QVideoFrameInput()
    session.setVideoFrameInput(frames)
    recorder = QMediaRecorder()
    session.setRecorder(recorder)
    chosen = QMediaFormat(QMediaFormat.FileFormat.MPEG4)
    chosen.setVideoCodec(QMediaFormat.VideoCodec.H264)
    if not chosen.isSupported(QMediaFormat.ConversionMode.Encode):
      chosen.setVideoCodec(QMediaFormat.VideoCodec.Unspecified)
    recorder.setMediaFormat(chosen)
    recorder.setOutputLocation(QUrl.fromLocalFile(os.path.abspath(path)))
    recorder.setVideoResolution(QSize(first.width(), first.height()))
    recorder.setVideoFrameRate(float(self.getRate()))
    recorder.setQuality(QMediaRecorder.Quality.VeryHighQuality)
    recorder.record()
    if recorder.error() != QMediaRecorder.Error.NoError:
      raise OSError(recorder.errorString())
    rate, count, done = self.getRate(), self.getFrameCount(), True
    try:
      for index in range(count):
        frame = QVideoFrame(self._evenFrame(index))
        frame.setStartTime(int(index * 1.0e6 / rate))
        frame.setEndTime(int((index + 1) * 1.0e6 / rate))
        if not self._waitFor(lambda: frames.sendVideoFrame(frame),
                             self.WAIT_SECONDS):
          infoSpec = """The recorder took no frame in %d seconds."""
          raise OSError(infoSpec % self.WAIT_SECONDS)
        if not progress(index + 1, count):
          done = False
          break
    finally:
      recorder.stop()
      self._waitFor(lambda: recorder.recorderState()
                    == QMediaRecorder.RecorderState.StoppedState,
                    self.WAIT_SECONDS)
    if recorder.error() != QMediaRecorder.Error.NoError:
      raise OSError(recorder.errorString())
    if not done and os.path.exists(path):
      os.remove(path)
    return done

  def exportGif(self, path: str, scale: float,
                progress: Progress) -> bool:
    """
    Writes the frames to a GIF file that loops, scaled by a share,
    telling 'progress' after each frame, and gives True when it is
    whole; False when 'progress' cancelled it, and nothing is written.

    Raises
    ------

    ValueError
      Nothing is compiled.
    ImportError
      Pillow is not installed.
    OSError
      The file cannot be written.
    """
    if self.isEmpty():
      raise ValueError('Emma has no frames to export: compile first.')
    try:
      from PIL import Image
    except ImportError:
      raise ImportError('A GIF is written with Pillow, which is not '
                        'installed: pip install pillow') from None
    pictures, count = [], self.getFrameCount()
    for index in range(count):
      image = self.getFrame(index).convertToFormat(
          QImage.Format.Format_RGB32)
      width, height = image.width(), image.height()
      raw = bytes(image.bits())[:image.bytesPerLine() * height]
      picture = Image.frombuffer('RGBA', (width, height), raw, 'raw',
                                 'BGRA', image.bytesPerLine(), 1)
      picture = picture.convert('RGB')
      if scale != 1.0:
        picture = picture.resize((max(1, round(width * scale)),
                                  max(1, round(height * scale))),
                                 Image.Resampling.LANCZOS)
      pictures.append(picture.quantize(
          256, method=Image.Quantize.MEDIANCUT,
          dither=Image.Dither.FLOYDSTEINBERG))
      if not progress(index + 1, count):
        return False
    pictures[0].save(path, save_all=True, append_images=pictures[1:],
                     duration=round(1000.0 / self.getRate()), loop=0,
                     optimize=False, disposal=1)
    return True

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
