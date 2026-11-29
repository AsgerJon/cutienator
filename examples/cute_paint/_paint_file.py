"""PaintFile reads and writes the files of Cute Paint, '.cutepaint',
which keep every layer of a picture as it is."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import tempfile
import zipfile
from typing import TYPE_CHECKING

from cutienator.QtGui import QImage

from ._layer import Layer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  from ._document import Document


class PaintFile:
  """
  The file of Cute Paint, ending in '.cutepaint': a zip file holding the
  picture as it is, every layer apart, so opening it gives back what was
  saved, pixel for pixel.

  What it holds
  -------------

  - 'picture.json': the kind of file and its version, the width and
    height of the picture, the index of the current layer, and each
    layer, the bottom one first: its name, whether it is shown, its
    opacity, and where its pixels are.
  - 'layers/000.rgba' and on: the pixels of each layer as Qt's format
    'RGBA8888_Premultiplied' lays them out, which 'QImage.bits' gives:
    four bytes a pixel, red, green, blue and alpha, line after line, the
    same on every machine. Qt turns the format of the layers into it and
    back without losing a bit.

  A file is written beside the one it replaces first, and put in its
  place when whole, so a failed save leaves the old file as it was.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _pixelsOf(image: QImage) -> bytes:
    """Gives the pixels of an image as the file keeps them."""
    kept = image.convertToFormat(PaintFile.PIXEL_FORMAT)
    return bytes(kept.bits())

  @staticmethod
  def _imageOf(data: bytes, width: int, height: int) -> QImage:
    """
    Gives the image of pixels as the file keeps them.

    Raises
    ------

    ValueError
      There are not as many bytes as the size says.
    """
    if len(data) != 4 * width * height:
      infoSpec = """A layer holds %d bytes, where %d x %d pixels take
      %d."""
      info = infoSpec % (len(data), width, height, 4 * width * height)
      raise ValueError(' '.join(info.split()))
    image = QImage(width, height, PaintFile.PIXEL_FORMAT)
    image.bits()[:] = data
    return image

  @classmethod
  def write(cls, document: Document, path: str) -> None:
    """
    Writes the picture of a document to a file of Cute Paint.

    Raises
    ------

    OSError
      The file could not be written; the old one, if any, is as it was.
    """
    layers, described = document.getLayers(), []
    folder = os.path.dirname(os.path.abspath(path))
    handle, written = tempfile.mkstemp(suffix=cls.SUFFIX, dir=folder)
    os.close(handle)
    try:
      with zipfile.ZipFile(written, 'w', zipfile.ZIP_DEFLATED) as kept:
        for index, layer in enumerate(layers):
          name = 'layers/%03d.rgba' % index
          kept.writestr(name, cls._pixelsOf(layer.getImage()))
          described.append(dict(
              name=layer.getName(), visible=layer.isVisible(),
              opacity=layer.getOpacity(), pixels=name))
        record = dict(
            format=cls.FORMAT_NAME, version=cls.VERSION,
            width=document.getWidth(), height=document.getHeight(),
            current=document.getCurrentIndex(), layers=described)
        kept.writestr(cls.RECORD_NAME, json.dumps(record, indent=1))
      os.replace(written, path)
    except BaseException:
      os.remove(written)
      raise

  @classmethod
  def _readRecord(cls, kept: zipfile.ZipFile, path: str) -> Dict[str, Any]:
    """
    Gives the description of the picture in a file, checked.

    Raises
    ------

    ValueError
      It is no file of Cute Paint, or one of a newer version, or what it
      says does not hold together.
    """
    try:
      record = json.loads(kept.read(cls.RECORD_NAME).decode('utf-8'))
    except KeyError:
      infoSpec = """'%s' is no file of Cute Paint: it holds no '%s'."""
      raise ValueError(infoSpec % (path, cls.RECORD_NAME)) from None
    if record.get('format') != cls.FORMAT_NAME:
      infoSpec = """'%s' is no file of Cute Paint."""
      raise ValueError(infoSpec % path)
    if record.get('version', 0) > cls.VERSION:
      infoSpec = """'%s' is of version %s of the files of Cute Paint, and
      this Cute Paint reads version %d and before."""
      info = infoSpec % (path, record['version'], cls.VERSION)
      raise ValueError(' '.join(info.split()))
    count = len(record.get('layers', ()))
    if not count or not 0 <= record.get('current', -1) < count:
      infoSpec = """'%s' holds %d layers, the current one at %r."""
      info = infoSpec % (path, count, record.get('current'))
      raise ValueError(info)
    return record

  @classmethod
  def read(cls, path: str) -> Tuple[int, int, List[Layer], int]:
    """
    Reads a file of Cute Paint, and gives the width and the height of
    its picture, its layers, the bottom one first, and the index of the
    current one.

    Raises
    ------

    OSError
      The file cannot be read.

    ValueError
      It is no file of Cute Paint, or a broken one.
    """
    try:
      kept = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
      infoSpec = """'%s' is no file of Cute Paint: it is no zip file."""
      raise ValueError(infoSpec % path) from None
    with kept:
      record = cls._readRecord(kept, path)
      width, height = int(record['width']), int(record['height'])
      layers = []
      for described in record['layers']:
        layer = Layer()
        layer.setName(str(described['name']))
        layer.setImage(cls._imageOf(
            kept.read(described['pixels']), width, height))
        layer.setVisible(bool(described['visible']))
        layer.setOpacity(float(described['opacity']))
        layers.append(layer)
    return width, height, layers, int(record['current'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FORMAT_NAME = 'cutepaint'
  VERSION = 1
  SUFFIX = '.cutepaint'
  RECORD_NAME = 'picture.json'
  #  The format the pixels of each layer are kept in.
  PIXEL_FORMAT = QImage.Format.Format_RGBA8888_Premultiplied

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
