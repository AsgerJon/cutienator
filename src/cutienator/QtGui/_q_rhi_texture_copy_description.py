"""
QRhiTextureCopyDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiTextureCopyDescription in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QPoint, QSize


class QRhiTextureCopyDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureCopyDescription: which part of which
  layer and level of one texture is copied, and to where in which layer
  and level of another. 'QRhiResourceUpdateBatch.copyTexture' takes one.

  A program makes one, as in C++, and sets what differs from the whole
  of the first level: 'desc = QRhiTextureCopyDescription()',
  'desc.setPixelSize(QSize(8, 8))'. C++ hands one around as a copy, so
  every C++ object behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'pixelSize', 'setPixelSize', 'sourceLayer', 'setSourceLayer',
  'sourceLevel', 'setSourceLevel', 'sourceTopLeft', 'setSourceTopLeft',
  'destinationLayer', 'setDestinationLayer', 'destinationLevel',
  'setDestinationLevel', 'destinationTopLeft' and
  'setDestinationTopLeft'. It can be made from Python, in 2 ways; see
  '__init__'. Every function Qt's class has is here.

  What to expect
  --------------

  - Qt has no '==' for the class: two cute objects are equal when they
    are the same object.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureCopyDescription'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_copy_description_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiTextureCopyDescription::pixelSize() const': how
    many pixels are copied; an empty QSize, as at first, stands for the whole
    of the source level.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it; changing
      it changes nothing here.
    """
    #  QSize QRhiTextureCopyDescription::pixelSize() const
    address = self.uglySide.call(
        'ritual_cute_rhi_copy_description_pixel_size')
    return QSize._cuteOwning(address)

  def sourceLayer(self) -> int:
    """Calls Qt's 'int QRhiTextureCopyDescription::sourceLayer() const': the
    layer copied from; 0 at first."""
    #  int QRhiTextureCopyDescription::sourceLayer() const
    return self.uglySide.call(
        'ritual_cute_rhi_copy_description_source_layer')

  def sourceLevel(self) -> int:
    """Calls Qt's 'int QRhiTextureCopyDescription::sourceLevel() const': the
    mip level copied from; 0 at first."""
    #  int QRhiTextureCopyDescription::sourceLevel() const
    return self.uglySide.call(
        'ritual_cute_rhi_copy_description_source_level')

  def sourceTopLeft(self) -> QPoint:
    """
    Calls Qt's 'QPoint QRhiTextureCopyDescription::sourceTopLeft() const':
    the top left pixel that is copied; (0, 0) at first.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QPoint QRhiTextureCopyDescription::sourceTopLeft() const
    address = self.uglySide.call(
        'ritual_cute_rhi_copy_description_source_top_left')
    return QPoint._cuteOwning(address)

  def destinationLayer(self) -> int:
    """Calls Qt's 'int QRhiTextureCopyDescription::destinationLayer() const':
    the layer copied to; 0 at first."""
    #  int QRhiTextureCopyDescription::destinationLayer() const
    return self.uglySide.call(
        'ritual_cute_rhi_copy_description_destination_layer')

  def destinationLevel(self) -> int:
    """Calls Qt's 'int QRhiTextureCopyDescription::destinationLevel() const':
    the mip level copied to; 0 at first."""
    #  int QRhiTextureCopyDescription::destinationLevel() const
    return self.uglySide.call(
        'ritual_cute_rhi_copy_description_destination_level')

  def destinationTopLeft(self) -> QPoint:
    """
    Calls Qt's 'QPoint QRhiTextureCopyDescription::destinationTopLeft()
    const': where in the destination the top left pixel goes; (0, 0) at
    first.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QPoint QRhiTextureCopyDescription::destinationTopLeft() const
    address = self.uglySide.call(
        'ritual_cute_rhi_copy_description_destination_top_left')
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize)
  def setPixelSize(self, sz: QSize) -> None:
    """
    Calls Qt's 'void QRhiTextureCopyDescription::setPixelSize(const QSize
    &sz)'.

    Parameters
    ----------

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QRhiTextureCopyDescription::setPixelSize(const QSize &sz)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_pixel_size', self._valueOf(sz))

  @overload(int)
  def setSourceLayer(self, layer: int) -> None:
    """Calls Qt's 'void QRhiTextureCopyDescription::setSourceLayer(int
    layer)'."""
    #  void QRhiTextureCopyDescription::setSourceLayer(int layer)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_source_layer', layer)

  @overload(int)
  def setSourceLevel(self, level: int) -> None:
    """Calls Qt's 'void QRhiTextureCopyDescription::setSourceLevel(int
    level)'."""
    #  void QRhiTextureCopyDescription::setSourceLevel(int level)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_source_level', level)

  @overload(QPoint)
  def setSourceTopLeft(self, p: QPoint) -> None:
    """
    Calls Qt's 'void QRhiTextureCopyDescription::setSourceTopLeft(const
    QPoint &p)'.

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QRhiTextureCopyDescription::setSourceTopLeft(const QPoint &p)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_source_top_left',
        self._valueOf(p))

  @overload(int)
  def setDestinationLayer(self, layer: int) -> None:
    """Calls Qt's 'void QRhiTextureCopyDescription::setDestinationLayer(int
    layer)'."""
    #  void QRhiTextureCopyDescription::setDestinationLayer(int layer)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_destination_layer', layer)

  @overload(int)
  def setDestinationLevel(self, level: int) -> None:
    """Calls Qt's 'void QRhiTextureCopyDescription::setDestinationLevel(int
    level)'."""
    #  void QRhiTextureCopyDescription::setDestinationLevel(int level)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_destination_level', level)

  @overload(QPoint)
  def setDestinationTopLeft(self, p: QPoint) -> None:
    """
    Calls Qt's 'void QRhiTextureCopyDescription::setDestinationTopLeft(const
    QPoint &p)'.

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QRhiTextureCopyDescription::setDestinationTopLeft(const QPoint
    #      &p)
    self.uglySide.call(
        'ritual_cute_rhi_copy_description_set_destination_top_left',
        self._valueOf(p))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureCopyDescription:
    """
    Gives a new QRhiTextureCopyDescription made by C++'s copy constructor: a
    C++ object of its own, which Python owns, holding what this one holds.
    """
    return QRhiTextureCopyDescription(self)

  def __deepcopy__(self, memo: dict) -> QRhiTextureCopyDescription:
    """As '__copy__': C++ copies a QRhiTextureCopyDescription whole."""
    return QRhiTextureCopyDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureCopyDescription::QRhiTextureCopyDescription()', which
    is called at the first use: the whole of level 0 of layer 0, to
    level 0 of layer 0.
    """
    #  QRhiTextureCopyDescription::QRhiTextureCopyDescription()
    self._noteCreation(
        QRhiTextureCopyDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_copy_description_new'))

  @overload(THIS)
  def __init__(self, other: QRhiTextureCopyDescription) -> None:
    """
    Calls C++'s copy constructor of QRhiTextureCopyDescription at once, as
    C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiTextureCopyDescription
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiTextureCopyDescription::QRhiTextureCopyDescription(const
    #      QRhiTextureCopyDescription &other)
    self._noteCreation(QRhiTextureCopyDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_copy_description_copy',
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
