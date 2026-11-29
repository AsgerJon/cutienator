"""Filters are the filters of Cute Paint: each takes the image of a
layer and gives the filtered image."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, Qt
from cutienator.QtGui import QColor, QImage, QPainter

from ._layer import Layer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class Filters:
  """
  The filters of the menu 'Filters'. Each takes the image of a layer and
  gives a new image of the same size; 'Document.applyToCurrent' puts it
  in the place of the old one, in a step of the history.

  Every one is made of what Qt does itself, in C++: converting formats,
  scaling, inverting, and QPainter's modes of drawing one image over
  another. No pixel goes through Python one at a time.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def invert(image: QImage) -> QImage:
    """Gives the image with each color turned to its opposite, the alpha
    kept."""
    inverted = image.copy()
    inverted.invertPixels(QImage.InvertMode.InvertRgb)
    return inverted

  @staticmethod
  def desaturate(image: QImage) -> QImage:
    """Gives the image in shades of gray, the alpha kept."""
    gray = image.convertToFormat(QImage.Format.Format_Grayscale8)
    gray = gray.convertToFormat(Layer.FORMAT)
    gray.setAlphaChannel(image.convertToFormat(QImage.Format.Format_Alpha8))
    return gray

  @classmethod
  def sepia(cls, image: QImage) -> QImage:
    """Gives the image in the browns of an old photograph: in gray, then
    multiplied by a warm color, the alpha kept."""
    gray = image.convertToFormat(QImage.Format.Format_Grayscale8)
    toned = gray.convertToFormat(Layer.FORMAT)
    painter = QPainter(toned)
    painter.setCompositionMode(
        QPainter.CompositionMode.CompositionMode_Multiply)
    painter.fillRect(QRectF(0, 0, toned.width(), toned.height()),
                     QColor(*cls.SEPIA))
    painter.end()
    toned.setAlphaChannel(image.convertToFormat(QImage.Format.Format_Alpha8))
    return toned

  @staticmethod
  def pixelize(image: QImage, block: int = 10) -> QImage:
    """Gives the image in squares of a side in pixels, each of the mean
    color of the pixels it covers."""
    width, height = image.width(), image.height()
    small = image.scaled(max(1, width // block), max(1, height // block),
                         Qt.AspectRatioMode.IgnoreAspectRatio,
                         Qt.TransformationMode.SmoothTransformation)
    return small.scaled(width, height, Qt.AspectRatioMode.IgnoreAspectRatio,
                        Qt.TransformationMode.FastTransformation)

  @staticmethod
  def _pad(image: QImage, pad: int) -> QImage:
    """Gives the image with a border of a width around it, the pixels at
    each edge stretched out into it, so a blur sees no transparency
    beyond the edges."""
    width, height = image.width(), image.height()
    wide, high = width + 2 * pad, height + 2 * pad
    padded = Layer.createImage(wide, high)
    source = QPainter.CompositionMode.CompositionMode_Source
    painter = QPainter(padded)
    painter.setCompositionMode(source)
    painter.drawImage(QPointF(pad, pad), image)
    painter.drawImage(QRectF(0, pad, pad, height), image,
                      QRectF(0, 0, 1, height))
    painter.drawImage(QRectF(pad + width, pad, pad, height), image,
                      QRectF(width - 1, 0, 1, height))
    painter.end()
    top = padded.copy(0, pad, wide, 1)
    bottom = padded.copy(0, pad + height - 1, wide, 1)
    painter = QPainter(padded)
    painter.setCompositionMode(source)
    painter.drawImage(QRectF(0, 0, wide, pad), top)
    painter.drawImage(QRectF(0, pad + height, wide, pad), bottom)
    painter.end()
    return padded

  @staticmethod
  def _average(image: QImage, across: bool) -> QImage:
    """
    Gives each pixel the mean of the five pixels around it in a row, or
    in a column, of an image of the format 'DEEP'.

    The image is first made a fifth as strong in every channel, by
    keeping a fifth of it where a color of alpha 51 of 255 is drawn,
    with 'DestinationIn'. Five copies of that, shifted by -2 to 2
    pixels, are then added with 'Plus'. Plus with an opacity would not
    do: Qt adds first, stops at the brightest, and only then weighs by
    the opacity.
    """
    Mode = QPainter.CompositionMode
    whole = QRectF(0, 0, image.width(), image.height())
    fifth = image.copy()
    painter = QPainter(fifth)
    painter.setCompositionMode(Mode.CompositionMode_DestinationIn)
    painter.fillRect(whole, QColor(0, 0, 0, 51))
    painter.end()
    averaged = QImage(image.width(), image.height(), Filters.DEEP)
    averaged.fill(Qt.GlobalColor.transparent)
    painter = QPainter(averaged)
    painter.setCompositionMode(Mode.CompositionMode_Plus)
    for shift in (-2, -1, 0, 1, 2):
      at = QPointF(shift, 0) if across else QPointF(0, shift)
      painter.drawImage(at, fifth)
    painter.end()
    return averaged

  @classmethod
  def blur(cls, image: QImage, radius: float = 3.0) -> QImage:
    """Gives the image blurred about as a Gaussian blur of a radius does
    it: the mean of five pixels taken across and down again and again,
    which comes nearer a Gaussian blur each time. It is worked in 16
    bits a channel, 'DEEP', so the rounding of many passes adds up to
    nothing to be seen."""
    passes = max(1, min(32, int(round(radius * radius / 2.0))))
    pad = 2 * passes
    blurred = cls._pad(image, pad).convertToFormat(cls.DEEP)
    for _ in range(passes):
      blurred = cls._average(cls._average(blurred, True), False)
    blurred = blurred.convertToFormat(Layer.FORMAT)
    return blurred.copy(pad, pad, image.width(), image.height())

  @classmethod
  def dropShadow(cls, image: QImage) -> QImage:
    """Gives the image with a soft shadow under it, down and to the
    right, as of a light at the upper left."""
    across, down, radius, opacity = cls.SHADOW
    black = QColor(0, 0, 0)
    shadow = Layer.createImage(image.width(), image.height(), black)
    painter = QPainter(shadow)
    painter.setCompositionMode(
        QPainter.CompositionMode.CompositionMode_DestinationIn)
    painter.drawImage(QPointF(0, 0), image)
    painter.end()
    shadow = cls.blur(shadow, radius)
    result = Layer.createImage(image.width(), image.height())
    painter = QPainter(result)
    painter.setOpacity(opacity)
    painter.drawImage(QPointF(across, down), shadow)
    painter.setOpacity(1.0)
    painter.drawImage(QPointF(0, 0), image)
    painter.end()
    return result

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The format 'blur' works in: 16 bits a channel, premultiplied.
  DEEP = QImage.Format.Format_RGBA64_Premultiplied
  #  The warm color 'sepia' multiplies by.
  SEPIA = (255, 222, 170)
  #  The shadow of 'dropShadow': how far across and down it falls, the
  #  radius of its blur, and its opacity.
  SHADOW = (8, 8, 4.0, 0.6)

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
