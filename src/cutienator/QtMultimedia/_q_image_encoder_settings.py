"""
QImageEncoderSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QImageEncoderSettings in
#  'QtMultimedia/private/qplatformimagecapture_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QImageCapture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QSize
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QSize = WAIT['QSize']


class QImageEncoderSettings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QImageEncoderSettings: how a QImageCapture writes its
  pictures, the format of the file, the size and the quality.
  'QPlatformImageCapture.imageSettings' gives them, and 'setImageSettings'
  takes them:

    settings = QImageEncoderSettings()
    settings.setFormat(QImageCapture.FileFormat.PNG)
    settings.setResolution(QSize(640, 480))
    source.setImageSettings(settings)

  A program makes one, and copies one. Two with the same three settings are
  equal.

  What exists
  -----------

  Every function Qt's QImageEncoderSettings offers a program: 'format',
  'setFormat', 'resolution', 'setResolution', 'quality', 'setQuality', and
  '==' and '!='. It can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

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
  __qt_class__ = 'QImageEncoderSettings'

  #  Fallback Variables

  #  Private Variables
  #  Qt's destructor of the class. Naming it makes this a value class:
  #  Python owns every C++ object behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_cute_image_encoder_settings_drop'

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def format(self) -> QImageCapture.FileFormat:
    """
    Calls Qt's 'QImageCapture::FileFormat QImageEncoderSettings::format()
    const': the format of the file. 'UnspecifiedFormat', which leaves it to
    Qt, until it is set.
    """
    #  QImageCapture::FileFormat QImageEncoderSettings::format() const
    return QImageCapture.FileFormat(self.uglySide.call(
        'ritual_cute_image_encoder_settings_format'))

  def resolution(self) -> QSize:
    """
    Calls Qt's 'QSize QImageEncoderSettings::resolution() const': the size
    the picture is made, a copy. Not valid, which leaves the picture as it
    came, until it is set.
    """
    #  QSize QImageEncoderSettings::resolution() const
    address = self.uglySide.call(
        'ritual_cute_image_encoder_settings_resolution')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def quality(self) -> QImageCapture.Quality:
    """
    Calls Qt's 'QImageCapture::Quality QImageEncoderSettings::quality()
    const': how much of the picture is kept. 'NormalQuality' until it is set.
    """
    #  QImageCapture::Quality QImageEncoderSettings::quality() const
    return QImageCapture.Quality(self.uglySide.call(
        'ritual_cute_image_encoder_settings_quality'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QImageCapture.FileFormat)
  def setFormat(self, format: QImageCapture.FileFormat) -> None:
    """
    Calls Qt's 'void
    QImageEncoderSettings::setFormat(QImageCapture::FileFormat format)': the
    format of the file.

    Parameters
    ----------

    format : QImageCapture.FileFormat
      Passed on as its number.
    """
    #  void QImageEncoderSettings::setFormat(QImageCapture::FileFormat
    #      format)
    self.uglySide.call(
        'ritual_cute_image_encoder_settings_set_format',
        format.value,
    )

  @overload(QSize)
  def setResolution(self, resolution: QSize) -> None:
    """
    Calls Qt's 'void QImageEncoderSettings::setResolution(const QSize
    &resolution)': the size the picture is made. Not valid leaves it as it
    came.

    Parameters
    ----------

    resolution : QSize
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  void QImageEncoderSettings::setResolution(const QSize &resolution)
    self.uglySide.call(
        'ritual_cute_image_encoder_settings_set_resolution',
        self._valueOf(resolution),
    )

  @overload(int, int)
  def setResolution(self, width: int, height: int) -> None:
    """
    Calls Qt's 'void QImageEncoderSettings::setResolution(int width, int
    height)': the size the picture is made.

    Parameters
    ----------

    width : int
      Passed on as it is, in pixels.

    height : int
      Passed on as it is, in pixels.
    """
    #  void QImageEncoderSettings::setResolution(int width, int height)
    self.uglySide.call(
        'ritual_cute_image_encoder_settings_set_resolution_of', width,
        height,
    )

  @overload(QImageCapture.Quality)
  def setQuality(self, quality: QImageCapture.Quality) -> None:
    """
    Calls Qt's 'void QImageEncoderSettings::setQuality(QImageCapture::Quality
    quality)': how much of the picture is kept, for a format that can leave
    some out.

    Parameters
    ----------

    quality : QImageCapture.Quality
      Passed on as its number.
    """
    #  void QImageEncoderSettings::setQuality(QImageCapture::Quality quality)
    self.uglySide.call(
        'ritual_cute_image_encoder_settings_set_quality',
        quality.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QImageEncoderSettings:
    """
    Gives a new QImageEncoderSettings made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QImageEncoderSettings(self)

  def __deepcopy__(self, memo: dict) -> QImageEncoderSettings:
    """As '__copy__': C++ copies a QImageEncoderSettings whole."""
    return QImageEncoderSettings(self)

  @overload(THIS)
  def __eq__(self, rhs: QImageEncoderSettings) -> bool:
    """
    Calls Qt's 'bool operator==(const QImageEncoderSettings &a, const
    QImageEncoderSettings &b)': whether the format, the size and the quality
    are the same in both.
    """
    #  bool operator==(const QImageEncoderSettings &a, const
    #      QImageEncoderSettings &b)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_image_encoder_settings_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QImageEncoderSettings) -> bool:
    """
    Calls Qt's 'bool operator!=(const QImageEncoderSettings &a, const
    QImageEncoderSettings &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QImageEncoderSettings &a, const
    #      QImageEncoderSettings &b)
    return not Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_image_encoder_settings_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QImageEncoderSettings::QImageEncoderSettings()', which is called at the
    first use: no format, no size and 'NormalQuality'.
    """
    #  QImageEncoderSettings::QImageEncoderSettings()
    self._noteCreation(QImageEncoderSettings, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_image_encoder_settings_new',
    ))

  @overload(THIS)
  def __init__(self, other: QImageEncoderSettings) -> None:
    """
    Calls C++'s copy constructor of QImageEncoderSettings at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QImageEncoderSettings
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QImageEncoderSettings::QImageEncoderSettings(const
    #      QImageEncoderSettings &other)
    self._noteCreation(QImageEncoderSettings, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_image_encoder_settings_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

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
