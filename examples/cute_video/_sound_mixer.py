"""SoundMixer gives the sound of a project of Cute Video, a stretch at a
time, for the export."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from array import array
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QUrl
from cutienator.QtMultimedia import QAudioBuffer, QAudioDecoder
from cutienator.QtMultimedia import QAudioFormat

from ._pump import Pump

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List

  from ._media_item import MediaItem
  from ._project import Project


class SoundMixer:
  """
  The sound of a project, for the export: what the video clip shown at
  each moment sounds like, unless it is muted, as faded as its fades
  say, and silence where no such clip is.

  How the sound is made
  ---------------------

  'prepare' decodes the sound of each file used, once, with a
  'QAudioDecoder', into 48 kHz stereo of 16 bits a sample, which Qt
  converts any sound to. Each 'QAudioBuffer' the decoder gives is read
  through 'QAudioBuffer.data' into one 'bytearray' a file, at the place
  its start time says. 'createBuffer' then makes a silent 'QAudioBuffer'
  for a stretch of the timeline, stamped with where the stretch begins,
  which is what the recorder places sound by, and writes the samples of
  the clip into it, through 'data' again.

  A 'QAudioFormat' cannot be made from Python yet: Qt declares its
  constructor '= default', and cutienator has no ritual yet for a
  constructor the compiler writes. So the format is taken from the first
  buffer the decoder gives, and set to the format above.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _fade(sound: bytes, gain: float) -> bytes:
    """Gives samples of 16 bits made quieter by a factor."""
    samples = array('h')
    samples.frombytes(sound)
    return array('h', (int(sample * gain) for sample in samples)).tobytes()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  RATE = 48000
  CHANNELS = 2
  #  The bytes of one frame of sound: two samples of 16 bits.
  FRAME_BYTES = 4
  WAIT_SECONDS = 10.0
  DECODE_SECONDS = 600

  #  Fallback Variables

  #  Private Variables
  __sound_format__ = None
  __decoded_sound__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormat(self) -> QAudioFormat:
    """
    Gives the format of the sound made.

    Raises
    ------

    MissingVariable
      'prepare' has not found any sound.
    """
    if self.__sound_format__ is None:
      raise MissingVariable(self, '__sound_format__', QAudioFormat)
    return self.__sound_format__

  def _findSounding(self, project: Project) -> List[MediaItem]:
    """Gives the files of the clips whose sound is heard, each once."""
    found = []  # type: List[MediaItem]
    for clip in project.getClips('video'):
      item = clip.getMedia()
      if clip.getKind() == 'video' and not clip.isMuted() and (
          item.hasSound() and item not in found):
        found.append(item)
    return found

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

  def __init__(self) -> None:
    """A mixer that has decoded nothing yet."""
    self.__decoded_sound__ = {}  # type: Dict[str, bytearray]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _openDecoder(self, item: MediaItem) -> QAudioDecoder:
    """Gives a decoder of the sound of a file, decoding."""
    decoder = QAudioDecoder()
    if self.__sound_format__ is not None:
      decoder.setAudioFormat(self.__sound_format__)
    decoder.setSource(QUrl.fromLocalFile(item.getPath()))
    decoder.start()
    return decoder

  def _findFormat(self, item: MediaItem) -> QAudioFormat:
    """Gives the format of the first buffer the decoder gives of a file,
    set to 48 kHz stereo of 16 bits a sample."""
    decoder = self._openDecoder(item)
    Pump.until(lambda: decoder.bufferAvailable() or not decoder.isDecoding(),
               self.WAIT_SECONDS)
    if not decoder.bufferAvailable():
      infoSpec = """Qt decoded no sound of '%s': %s"""
      error = decoder.errorString() or 'no answer'
      raise OSError(infoSpec % (item.getPath(), error))
    found = decoder.read().format()
    decoder.stop()
    decoder.deleteLater()
    found.setSampleRate(self.RATE)
    found.setChannelCount(self.CHANNELS)
    found.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    return found

  def _decode(self, item: MediaItem) -> bytearray:
    """Gives the whole sound of a file, in the format of 'getFormat',
    each buffer at the place its start time says."""
    decoder, sound = self._openDecoder(item), bytearray()
    wanted = self.getFormat()

    def drain() -> bool:
      while decoder.bufferAvailable():
        buffer = decoder.read()
        given = buffer.format()
        if (given.sampleRate(), given.channelCount()) != (
            wanted.sampleRate(), wanted.channelCount()):
          infoSpec = """Qt decoded the sound of '%s' at %d Hz in %d
          channels, and not as asked."""
          info = infoSpec % (item.getPath(), given.sampleRate(),
                             given.channelCount())
          raise OSError(' '.join(info.split()))
        frame = round(buffer.startTime() * self.RATE / 1e6)
        place = frame * self.FRAME_BYTES
        data = bytes(buffer.data())
        if len(sound) < place:
          sound.extend(bytes(place - len(sound)))
        sound[place:place + len(data)] = data
      return not decoder.isDecoding() and not decoder.bufferAvailable()

    if not Pump.until(drain, self.DECODE_SECONDS):
      infoSpec = """Qt took more than %d seconds to decode '%s'."""
      raise OSError(infoSpec % (self.DECODE_SECONDS, item.getPath()))
    decoder.deleteLater()
    return sound

  def prepare(self, project: Project) -> bool:
    """
    Decodes the sound of every file of a clip heard, and gives whether
    there is any sound to make.

    Raises
    ------

    OSError
      Qt could not decode the sound of a file as asked.
    """
    sounding = self._findSounding(project)
    if not sounding:
      return False
    self.__sound_format__ = self._findFormat(sounding[0])
    for item in sounding:
      self.__decoded_sound__[item.getPath()] = self._decode(item)
    return True

  def createBuffer(self, project: Project, at: float,
                   frames: int) -> QAudioBuffer:
    """Gives the sound of a stretch of the timeline, from a time in
    milliseconds, a number of frames of sound long, stamped with the
    time it begins."""
    buffer = QAudioBuffer(frames, self.getFormat(), int(at * 1000))
    clip = project.getPictureAt(at)
    if clip is None or clip.getKind() != 'video' or clip.isMuted():
      return buffer
    sound = self.__decoded_sound__.get(clip.getMedia().getPath())
    if sound is None:
      return buffer
    begin = round(clip.getSourceTime(at) * self.RATE / 1000.0)
    place = begin * self.FRAME_BYTES
    chunk = bytes(sound[place:place + frames * self.FRAME_BYTES])
    gain = clip.getOpacity(at)
    if gain < 1.0:
      chunk = self._fade(chunk, gain)
    if chunk:
      buffer.data()[:len(chunk)] = chunk
    return buffer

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
