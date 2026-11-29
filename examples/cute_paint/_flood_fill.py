"""FloodFill finds the pixels the bucket fills: those around the pixel
clicked, of a color near enough to its color."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class FloodFill:
  """
  Finds the pixels the bucket fills: the pixel clicked, and every pixel
  reached from it through pixels across or down, never across a corner,
  whose red, green, blue and alpha are each within the threshold of the
  pixel clicked.

  How the pixels reach Python
  ---------------------------

  'QImage.bits' gives the bytes of the pixels as a 'memoryview'. The
  image is first converted to 'Format_RGBA8888', whose bytes are red,
  green, blue and alpha in that order on every machine, four to a pixel
  and nothing between the lines. The pixels found go back the same way,
  into the 'bits' of a mask of 'Format_Grayscale8', line by line, since
  Qt pads each line of it to whole words of four bytes.

  How it is fast
  --------------

  No pixel is looked at one at a time in Python. 'bytes.translate' marks
  the pixels near enough in each channel, and the four marks are joined
  as big numbers; the fill then goes along rows with 'bytearray.find',
  so each run of pixels costs one call of C.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _readPlanes(image: QImage) -> Tuple[bytes, ...]:
    """
    Gives the red, the green, the blue and the alpha of every pixel of
    an image, each as one byte a pixel, line after line.

    Raises
    ------

    ValueError
      Qt put bytes between the lines, which it does not do for four
      bytes a pixel.
    """
    rgba = image.convertToFormat(QImage.Format.Format_RGBA8888)
    if rgba.bytesPerLine() != 4 * rgba.width():
      infoSpec = """Qt put %d bytes in a line of %d pixels of 4 bytes."""
      raise ValueError(infoSpec % (rgba.bytesPerLine(), rgba.width()))
    data = bytes(rgba.bits())
    return data[0::4], data[1::4], data[2::4], data[3::4]

  @staticmethod
  def _findNear(planes: Tuple[bytes, ...], seed: Tuple[int, ...],
                threshold: int) -> bytearray:
    """Gives a byte for each pixel, 1 where every channel is within the
    threshold of the seed and 0 elsewhere."""
    joined = None
    for plane, value in zip(planes, seed):
      table = bytes(int(abs(v - value) <= threshold) for v in range(256))
      marks = int.from_bytes(plane.translate(table), 'little')
      joined = marks if joined is None else joined & marks
    return bytearray(joined.to_bytes(len(planes[0]), 'little'))

  @staticmethod
  def _flood(near: bytearray, width: int, height: int,
             seed: int) -> bytearray:
    """Gives a byte for each pixel, 1 where the fill from the seed
    reaches through pixels marked near, and 0 elsewhere. The marks of
    the pixels reached are taken off 'near' as it goes."""
    filled = bytearray(len(near))
    waiting = [seed]
    while waiting:
      at = waiting.pop()
      if not near[at]:
        continue
      rowStart = at - at % width
      rowEnd = rowStart + width
      left = near.rfind(b'\x00', rowStart, at) + 1 or rowStart
      right = near.find(b'\x00', at, rowEnd)
      right = rowEnd if right < 0 else right
      near[left:right] = bytes(right - left)
      filled[left:right] = b'\x01' * (right - left)
      for shift in (-width, width):
        if not 0 <= rowStart + shift < width * height:
          continue
        look, stop = left + shift, right + shift
        while look < stop:
          found = near.find(b'\x01', look, stop)
          if found < 0:
            break
          waiting.append(found)
          look = near.find(b'\x00', found, stop)
          if look < 0:
            break
    return filled

  @classmethod
  def findMask(cls, image: QImage, x: int, y: int,
               threshold: int) -> QImage:
    """Gives a mask as large as the image: white where the bucket clicked
    at a pixel fills, with a threshold, and black elsewhere."""
    width, height = image.width(), image.height()
    planes = cls._readPlanes(image)
    seed = y * width + x
    near = cls._findNear(planes, (*(p[seed] for p in planes),), threshold)
    filled = cls._flood(near, width, height, seed)
    white = filled.translate(bytes((0, 255)) + bytes(254))
    mask = QImage(width, height, QImage.Format.Format_Grayscale8)
    view, line = mask.bits(), mask.bytesPerLine()
    for row in range(height):
      view[row * line:row * line + width] = white[
          row * width:(row + 1) * width]
    return mask

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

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
