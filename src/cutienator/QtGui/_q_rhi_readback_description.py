"""
QRhiReadbackDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiReadbackDescription in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QRect
from . import QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiReadbackDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiReadbackDescription: which part of which layer
  and level of a texture is read back, from the memory of the graphics card
  to that of the program. 'QRhiResourceUpdateBatch.readBackTexture' takes
  one.

  A program makes one, as in C++, and sets what differs from the whole of
  the first level: 'desc = QRhiReadbackDescription(texture)',
  'desc.setLevel(1)'. C++ hands one around as a copy, so every C++ object
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'texture', 'setTexture', 'layer', 'setLayer', 'level', 'setLevel', 'rect'
  and 'setRect'. It can be made from Python, in 3 ways; see '__init__'.
  Every function Qt's class has is here.

  What to expect
  --------------

  - The texture is one made with 'QRhiTexture.Flag.UsedAsTransferSource',
    and no multisample texture: Qt reads no other back.
  - One without a texture stands for the picture of the window being
    drawn. Its batch is handed to 'swapChain.currentFrameCommandBuffer()',
    of a QRhiSwapChain with the flag 'UsedAsTransferSource'; every other
    command buffer refuses it.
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
  __qt_class__ = 'QRhiReadbackDescription'

  #  What C++ makes a QRhiReadbackDescription of, unasked, where a
  #  QRhiReadbackDescription is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QRhiReadbackDescription is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiTexture',)

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_readback_description_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiReadbackDescription::texture() const'.

    Returns
    -------

    Optional[QRhiTexture]
      The texture that is read, the very cute QRhiTexture that was handed
      over, or None where there is none, as at first.
    """
    #  QRhiTexture *QRhiReadbackDescription::texture() const
    address = self.uglySide.call(
        'ritual_cute_rhi_readback_description_texture')
    return self._giveHanded('texture', QRhiTexture, address)

  def layer(self) -> int:
    """Calls Qt's 'int QRhiReadbackDescription::layer() const': the layer
    read, as a face of a cube map or a texture of an array; 0 at first."""
    #  int QRhiReadbackDescription::layer() const
    return self.uglySide.call('ritual_cute_rhi_readback_description_layer')

  def level(self) -> int:
    """Calls Qt's 'int QRhiReadbackDescription::level() const': the mip
    level read; 0 at first."""
    #  int QRhiReadbackDescription::level() const
    return self.uglySide.call('ritual_cute_rhi_readback_description_level')

  def rect(self) -> QRect:
    """
    Calls Qt's 'QRect QRhiReadbackDescription::rect() const': which pixels
    are read; a QRect that is not valid, as at first, stands for the whole
    of the level.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QRect QRhiReadbackDescription::rect() const
    address = self.uglySide.call(
        'ritual_cute_rhi_readback_description_rect')
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiTexture)
  @overload(NoneType)
  def setTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QRhiReadbackDescription::setTexture(QRhiTexture
    *tex)'.

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None stands for the swap
      chain of the frame.
    """
    #  void QRhiReadbackDescription::setTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_readback_description_set_texture',
        self._addressOf(tex))
    self._noteHanded(texture=tex)

  @overload(int)
  def setLayer(self, layer: int) -> None:
    """Calls Qt's 'void QRhiReadbackDescription::setLayer(int layer)'."""
    #  void QRhiReadbackDescription::setLayer(int layer)
    self.uglySide.call(
        'ritual_cute_rhi_readback_description_set_layer', layer)

  @overload(int)
  def setLevel(self, level: int) -> None:
    """Calls Qt's 'void QRhiReadbackDescription::setLevel(int level)'."""
    #  void QRhiReadbackDescription::setLevel(int level)
    self.uglySide.call(
        'ritual_cute_rhi_readback_description_set_level', level)

  @overload(QRect)
  def setRect(self, rectangle: QRect) -> None:
    """
    Calls Qt's 'void QRhiReadbackDescription::setRect(const QRect
    &rectangle)'.

    Parameters
    ----------

    rectangle : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's
      own.
    """
    #  void QRhiReadbackDescription::setRect(const QRect &rectangle)
    self.uglySide.call(
        'ritual_cute_rhi_readback_description_set_rect',
        self._valueOf(rectangle))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiReadbackDescription:
    """
    Gives a new QRhiReadbackDescription made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiReadbackDescription(self)

  def __deepcopy__(self, memo: dict) -> QRhiReadbackDescription:
    """As '__copy__': C++ copies a QRhiReadbackDescription whole."""
    return QRhiReadbackDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackDescription::QRhiReadbackDescription()', which is called at
    the first use: no texture yet, and the whole of level 0 of layer 0.
    """
    #  QRhiReadbackDescription::QRhiReadbackDescription()
    self._noteCreation(
        QRhiReadbackDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_readback_description_new'))

  @overload(QRhiTexture)
  def __init__(self, texture: QRhiTexture) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackDescription::QRhiReadbackDescription(QRhiTexture
    *texture)', which is called at the first use: the whole of level 0 of
    layer 0 of 'texture'.

    Parameters
    ----------

    texture : QRhiTexture
      Passed on as the address of its C++ object.
    """
    #  QRhiReadbackDescription::QRhiReadbackDescription(QRhiTexture
    #      *texture)
    self._noteCreation(
        QRhiReadbackDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_readback_description_new_texture',
            self._addressOf(texture)))
    self._noteHanded(texture=texture)

  @overload(THIS)
  def __init__(self, other: QRhiReadbackDescription) -> None:
    """
    Calls C++'s copy constructor of QRhiReadbackDescription at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiReadbackDescription
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiReadbackDescription::QRhiReadbackDescription(const
    #      QRhiReadbackDescription &other)
    self._noteCreation(QRhiReadbackDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_readback_description_copy',
        self._valueOf(other),
    ))
    self._getUglySide()
    self.__handed_in__ = other.__handed_in__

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
