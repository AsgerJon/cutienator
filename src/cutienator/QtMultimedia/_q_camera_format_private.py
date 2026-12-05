"""
QCameraFormatPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qcameradevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCameraFormatPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QVideoFrameFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCameraFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCameraFormat = WAIT['QCameraFormat']


class QCameraFormatPrivate(QSharedData):
  """
  The cute side of Qt's QCameraFormatPrivate: a plain Python object standing
  in front of one C++ QCameraFormatPrivate.

  It is built on the cute 'QSharedData', as Qt's QCameraFormatPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QCameraFormatPrivate around as a copy, so every C++
  QCameraFormatPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCameraFormatPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'getColorRange', 'getColorSpace',
  'handle', 'create'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QCameraFormatPrivate that Python can read are
  attributes, 6 in all: 'pixelFormat', 'resolution', 'minFrameRate',
  'maxFrameRate', 'colorRange', 'colorSpace'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCameraFormatPrivate::~QCameraFormatPrivate()': the destructor:
    Python removes its C++ QCameraFormatPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCameraFormatPrivate is created at the first use, not by
    'QCameraFormatPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCameraFormatPrivate back gives a copy the ritual
    made for Python, in a new cute QCameraFormatPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCameraFormat)
  def getColorRange(format: QCameraFormat) -> QVideoFrameFormat.ColorRange:
    """
    Calls Qt's 'QVideoFrameFormat::ColorRange
    QCameraFormatPrivate::getColorRange(const QCameraFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameraformatprivate.html#getColorRange

    Parameters
    ----------

    format : QCameraFormat
      Passed on as a value: Qt reads the C++ QCameraFormat, which stays
      Python's own.

    Returns
    -------

    QVideoFrameFormat.ColorRange
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QVideoFrameFormat.ColorRange(number)' gives.
    """
    #  QVideoFrameFormat::ColorRange
    #      QCameraFormatPrivate::getColorRange(const QCameraFormat &format)
    return QVideoFrameFormat.ColorRange(Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QCameraFormatPrivate13getColorRangeERK13QCameraFormat',
        CuteMixin._valueOf(format),
    ))

  @staticmethod
  @overload(QCameraFormat)
  def getColorSpace(format: QCameraFormat) -> QVideoFrameFormat.ColorSpace:
    """
    Calls Qt's 'QVideoFrameFormat::ColorSpace
    QCameraFormatPrivate::getColorSpace(const QCameraFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameraformatprivate.html#getColorSpace

    Parameters
    ----------

    format : QCameraFormat
      Passed on as a value: Qt reads the C++ QCameraFormat, which stays
      Python's own.

    Returns
    -------

    QVideoFrameFormat.ColorSpace
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QVideoFrameFormat.ColorSpace(number)' gives.
    """
    #  QVideoFrameFormat::ColorSpace
    #      QCameraFormatPrivate::getColorSpace(const QCameraFormat &format)
    return QVideoFrameFormat.ColorSpace(Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QCameraFormatPrivate13getColorSpaceERK13QCameraFormat',
        CuteMixin._valueOf(format),
    ))

  @staticmethod
  @overload(QCameraFormat)
  def handle(format: QCameraFormat) -> Optional[QCameraFormatPrivate]:
    """
    Calls Qt's 'const QCameraFormatPrivate
    *QCameraFormatPrivate::handle(const QCameraFormat &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qcameraformatprivate.html#handle

    Parameters
    ----------

    format : QCameraFormat
      Passed on as a value: Qt reads the C++ QCameraFormat, which stays
      Python's own.

    Returns
    -------

    Optional[QCameraFormatPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCameraFormatPrivate *QCameraFormatPrivate::handle(const
    #      QCameraFormat &format)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QCameraFormatPrivate6handleERK13QCameraFormat',
        CuteMixin._valueOf(format),
    )
    return QCameraFormatPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCameraFormatPrivate'

  #  Qt's '~QCameraFormatPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCameraFormatPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QCameraFormatPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCameraFormatPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pixelFormat = Field()
  resolution = Field()
  minFrameRate = Field()
  maxFrameRate = Field()
  colorRange = Field()
  colorSpace = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixelFormat.GET
  def _getPixelFormat(self) -> QVideoFrameFormat.PixelFormat:
    """
    Reads Qt's data member 'QVideoFrameFormat::PixelFormat
    QCameraFormatPrivate::pixelFormat'.
    """
    #  reads the data member QVideoFrameFormat::PixelFormat
    #      QCameraFormatPrivate::pixelFormat
    return QVideoFrameFormat.PixelFormat(self.uglySide.call(
        'ritual_get_20QCameraFormatPrivate11pixelFormat',
    ))

  @resolution.GET
  def _getResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize QCameraFormatPrivate::resolution' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCameraFormatPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QCameraFormatPrivate::resolution
    address = self.uglySide.call(
        'ritual_get_20QCameraFormatPrivate10resolution',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @minFrameRate.GET
  def _getMinFrameRate(self) -> float:
    """
    Reads Qt's data member 'float QCameraFormatPrivate::minFrameRate'.
    """
    #  reads the data member float QCameraFormatPrivate::minFrameRate
    return self.uglySide.call(
        'ritual_get_20QCameraFormatPrivate12minFrameRate',
    )

  @maxFrameRate.GET
  def _getMaxFrameRate(self) -> float:
    """
    Reads Qt's data member 'float QCameraFormatPrivate::maxFrameRate'.
    """
    #  reads the data member float QCameraFormatPrivate::maxFrameRate
    return self.uglySide.call(
        'ritual_get_20QCameraFormatPrivate12maxFrameRate',
    )

  @colorRange.GET
  def _getColorRange(self) -> QVideoFrameFormat.ColorRange:
    """
    Reads Qt's data member 'QVideoFrameFormat::ColorRange
    QCameraFormatPrivate::colorRange'.
    """
    #  reads the data member QVideoFrameFormat::ColorRange
    #      QCameraFormatPrivate::colorRange
    return QVideoFrameFormat.ColorRange(self.uglySide.call(
        'ritual_get_20QCameraFormatPrivate10colorRange',
    ))

  @colorSpace.GET
  def _getColorSpace(self) -> QVideoFrameFormat.ColorSpace:
    """
    Reads Qt's data member 'QVideoFrameFormat::ColorSpace
    QCameraFormatPrivate::colorSpace'.
    """
    #  reads the data member QVideoFrameFormat::ColorSpace
    #      QCameraFormatPrivate::colorSpace
    return QVideoFrameFormat.ColorSpace(self.uglySide.call(
        'ritual_get_20QCameraFormatPrivate10colorSpace',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pixelFormat.SET
  def _setPixelFormat(self, value: QVideoFrameFormat.PixelFormat) -> None:
    """
    Writes Qt's data member 'QVideoFrameFormat::PixelFormat
    QCameraFormatPrivate::pixelFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVideoFrameFormat.PixelFormat):
      raise TypeException(
          'pixelFormat', value, QVideoFrameFormat.PixelFormat)
    #  writes the data member QVideoFrameFormat::PixelFormat
    #      QCameraFormatPrivate::pixelFormat
    self.uglySide.call(
        'ritual_set_20QCameraFormatPrivate11pixelFormat', value.value,
    )

  @resolution.SET
  def _setResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QCameraFormatPrivate::resolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('resolution', value, QSize)
    #  writes the data member QSize QCameraFormatPrivate::resolution
    self.uglySide.call(
        'ritual_set_20QCameraFormatPrivate10resolution',
        self._valueOf(value),
    )

  @minFrameRate.SET
  def _setMinFrameRate(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCameraFormatPrivate::minFrameRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minFrameRate', value, int, float)
    #  writes the data member float QCameraFormatPrivate::minFrameRate
    self.uglySide.call(
        'ritual_set_20QCameraFormatPrivate12minFrameRate', value,
    )

  @maxFrameRate.SET
  def _setMaxFrameRate(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCameraFormatPrivate::maxFrameRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxFrameRate', value, int, float)
    #  writes the data member float QCameraFormatPrivate::maxFrameRate
    self.uglySide.call(
        'ritual_set_20QCameraFormatPrivate12maxFrameRate', value,
    )

  @colorRange.SET
  def _setColorRange(self, value: QVideoFrameFormat.ColorRange) -> None:
    """
    Writes Qt's data member 'QVideoFrameFormat::ColorRange
    QCameraFormatPrivate::colorRange'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVideoFrameFormat.ColorRange):
      raise TypeException('colorRange', value, QVideoFrameFormat.ColorRange)
    #  writes the data member QVideoFrameFormat::ColorRange
    #      QCameraFormatPrivate::colorRange
    self.uglySide.call(
        'ritual_set_20QCameraFormatPrivate10colorRange', value.value,
    )

  @colorSpace.SET
  def _setColorSpace(self, value: QVideoFrameFormat.ColorSpace) -> None:
    """
    Writes Qt's data member 'QVideoFrameFormat::ColorSpace
    QCameraFormatPrivate::colorSpace'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVideoFrameFormat.ColorSpace):
      raise TypeException('colorSpace', value, QVideoFrameFormat.ColorSpace)
    #  writes the data member QVideoFrameFormat::ColorSpace
    #      QCameraFormatPrivate::colorSpace
    self.uglySide.call(
        'ritual_set_20QCameraFormatPrivate10colorSpace', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCameraFormatPrivate:
    """
    Gives a new QCameraFormatPrivate made by Qt's copy constructor: a C++
    QCameraFormatPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QCameraFormatPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCameraFormatPrivate:
    """As '__copy__': C++ copies a QCameraFormatPrivate whole."""
    return QCameraFormatPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCameraFormatPrivate::QCameraFormatPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameraformatprivate.html#QCameraFormatPrivate
    """
    #  QCameraFormatPrivate::QCameraFormatPrivate()
    self._noteCreation(QCameraFormatPrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QCameraFormatPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCameraFormatPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCameraFormatPrivate::QCameraFormatPrivate(const QCameraFormatPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcameraformatprivate.html#QCameraFormatPrivate

    Parameters
    ----------

    other : QCameraFormatPrivate
      Passed on as a value: Qt reads the C++ QCameraFormatPrivate, which
      stays Python's own.
    """
    #  QCameraFormatPrivate::QCameraFormatPrivate(const QCameraFormatPrivate
    #      &other)
    self._noteCreation(QCameraFormatPrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QCameraFormatPrivateC1ERKS_',
        self._valueOf(other),
    ))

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

  def create(self) -> QCameraFormat:
    """
    Calls Qt's 'QCameraFormat QCameraFormatPrivate::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qcameraformatprivate.html#create

    Returns
    -------

    QCameraFormat
      A new cute QCameraFormat around the copy Qt gave back. Python owns it.
    """
    #  QCameraFormat QCameraFormatPrivate::create()
    address = self.uglySide.call('ritual_ZN20QCameraFormatPrivate6createEv')
    from . import QCameraFormat
    return QCameraFormat._cuteOwning(address)
