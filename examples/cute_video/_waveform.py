"""Waveform is the outline of the sound of one file of Cute Video, as the
audio track of the timeline draws it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from array import array
from typing import TYPE_CHECKING

from cutienator.QtCore import QUrl
from cutienator.QtMultimedia import QAudioDecoder, QAudioFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Tuple

  from ._media_item import MediaItem


class Waveform:
  """
  The outline of the sound of one file: for every stretch of 'BUCKET'
  milliseconds, the loudest sample in it, from 0.0 to 1.0.

  A 'QAudioDecoder' decodes the file in a thread of Qt's own; 'poll'
  takes what it has decoded so far, through 'QAudioBuffer.data', so the
  outline grows while the program goes on. With no signal to tell when a
  buffer is ready, the 'WaveformBank' polls each outline at the ticks of
  its timer. The sound is read in whatever format the decoder gives it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The milliseconds each peak stands for.
  BUCKET = 20

  #  Fallback Variables

  #  Private Variables
  __wave_peaks__ = None
  __wave_decoder__ = None
  __is_done__ = False
  #  For each format of samples: the code of 'array', the value of
  #  silence, and the value of the loudest sample.
  __sample_kinds__ = {
      QAudioFormat.SampleFormat.UInt8: ('B', 128, 128.0),
      QAudioFormat.SampleFormat.Int16: ('h', 0, 32768.0),
      QAudioFormat.SampleFormat.Int32: ('i', 0, 2147483648.0),
      QAudioFormat.SampleFormat.Float: ('f', 0, 1.0),
  }  # type: Dict[object, Tuple[str, int, float]]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isDone(self) -> bool:
    """Says whether the whole file is decoded."""
    return self.__is_done__

  def getPeaks(self) -> List[float]:
    """Gives the loudest sample of each stretch, so far."""
    return self.__wave_peaks__

  def getPeak(self, start: float, end: float) -> float:
    """Gives the loudest sample between two times of the file, in
    milliseconds, as far as it is decoded."""
    peaks = self.__wave_peaks__
    first = max(0, int(start // self.BUCKET))
    last = min(len(peaks), max(first + 1, int(end // self.BUCKET) + 1))
    return max(peaks[first:last], default=0.0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setItem(self, item: MediaItem) -> None:
    """Begins to decode the sound of a file."""
    self.__wave_peaks__ = []
    self.__wave_decoder__ = QAudioDecoder()
    self.__wave_decoder__.setSource(QUrl.fromLocalFile(item.getPath()))
    self.__wave_decoder__.start()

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

  def _readBuffer(self, buffer: object) -> None:
    """Takes the loudest sample of each stretch of one buffer."""
    given = buffer.format()
    kind = self.__sample_kinds__.get(given.sampleFormat())
    if kind is None:
      return
    code, middle, scale = kind
    samples = array(code)
    samples.frombytes(bytes(buffer.data()))
    channels = max(1, given.channelCount())
    step = max(1, int(given.sampleRate() * self.BUCKET / 1000)) * channels
    first = int(buffer.startTime() / 1000.0 // self.BUCKET)
    peaks = self.__wave_peaks__
    for index, begin in enumerate(range(0, len(samples), step)):
      chunk = samples[begin:begin + step]
      peak = max(max(chunk) - middle, middle - min(chunk)) / scale
      place = first + index
      if place >= len(peaks):
        peaks.extend([0.0] * (place + 1 - len(peaks)))
      peaks[place] = max(peaks[place], min(1.0, peak))

  def poll(self) -> bool:
    """Takes what the decoder has decoded so far, and gives whether the
    outline grew."""
    if self.__is_done__:
      return False
    decoder, grew = self.__wave_decoder__, False
    while decoder.bufferAvailable():
      self._readBuffer(decoder.read())
      grew = True
    if not decoder.isDecoding() and not decoder.bufferAvailable():
      self.__is_done__ = True
      decoder.deleteLater()
      grew = True
    return grew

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
