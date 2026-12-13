"""PngPacker packs the pixels of a frame of Emma as a PNG, with numpy and
zlib only, so frames are packed on threads beside the drawing."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import zlib
from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtGui import QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class PngPacker:
  """
  Packs pixels as a PNG file in memory, which Qt's 'QImage.fromData'
  reads back.

  Why not Qt
  ----------

  Qt packs a PNG well, but a picture of Qt belongs to the thread that
  made it, and Emma draws on the main thread. So 'takePixels' copies
  the pixels of a frame out of its picture there, a plain numpy array,
  and 'pack' turns them into a PNG with numpy and zlib alone, which is
  safe on any thread; zlib lets go of Python's lock while it packs, so
  the threads pack while the next frame is drawn.

  The PNG
  -------

  Eight bits of red, green and blue a pixel, no alpha, as a frame is
  opaque. Each line is stored as its difference from the line above
  (the filter 'Up' of PNG), which turns the smooth gradients of a
  picture of colors into small numbers zlib packs tightly.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def takePixels(image: QImage) -> Any:
    """Gives a copy of the pixels of a picture, a numpy array of a row
    per line, each pixel red, green and blue."""
    image = image.convertToFormat(QImage.Format.Format_RGB32)
    width, height = image.width(), image.height()
    pixels = np.frombuffer(image.bits(), dtype=np.uint8)
    pixels = pixels.reshape(height, image.bytesPerLine() // 4, 4)
    #  Qt's format keeps blue, green, red and a spare byte, on a machine
    #  that stores the low byte first.
    return np.ascontiguousarray(pixels[:, :width, 2::-1])

  @staticmethod
  def _chunk(kind: bytes, data: bytes) -> bytes:
    """Gives a chunk of a PNG: its length, kind, data and checksum."""
    return (struct.pack('>I', len(data)) + kind + data
            + struct.pack('>I', zlib.crc32(kind + data) & 0xFFFFFFFF))

  @staticmethod
  def pack(pixels: Any) -> bytes:
    """Gives pixels as 'takePixels' gives them packed as a PNG."""
    height, width = pixels.shape[0], pixels.shape[1]
    above = np.zeros_like(pixels)
    above[1:] = pixels[:-1]
    lines = (pixels.astype(np.int16) - above).astype(np.uint8)
    lines = lines.reshape(height, width * 3)
    filters = np.full((height, 1), PngPacker.FILTER_UP, dtype=np.uint8)
    raw = np.concatenate((filters, lines), axis=1).tobytes()
    header = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    return (PngPacker.SIGNATURE
            + PngPacker._chunk(b'IHDR', header)
            + PngPacker._chunk(b'IDAT', zlib.compress(raw,
                                                      PngPacker.LEVEL))
            + PngPacker._chunk(b'IEND', b''))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SIGNATURE = b'\x89PNG\r\n\x1a\n'
  #  The filter of PNG that stores a line as its difference from the
  #  line above, and how hard zlib packs.
  FILTER_UP = 2
  LEVEL = 6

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
