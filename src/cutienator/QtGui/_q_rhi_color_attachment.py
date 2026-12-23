"""
QRhiColorAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiColorAttachment in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiRenderBuffer, QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiColorAttachment(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiColorAttachment: one thing a pass draws its
  colors into, a QRhiTexture or a QRhiRenderBuffer, with the layer and
  the level of it. A QRhiTextureRenderTargetDescription takes one, or a
  list of them.

  A program makes one, as in C++: 'QRhiColorAttachment(texture)'. C++
  hands one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'texture', 'setTexture', 'renderBuffer', 'setRenderBuffer', 'layer',
  'setLayer', 'level', 'setLevel', 'resolveTexture',
  'setResolveTexture', 'resolveLayer', 'setResolveLayer',
  'resolveLevel', 'setResolveLevel', 'multiViewCount' and
  'setMultiViewCount'. It can be made from Python, in 4 ways; see
  '__init__'. Every function Qt's class has is here.

  What to expect
  --------------

  - One of 'texture' and 'renderBuffer' is set, never both. A render
    buffer is for several samples a point; 'resolveTexture' is then the
    texture Qt brings them down to one in, as each pass ends, and the one
    a program goes on with.
  - The layer is the face of a cube map, the slice of a 3D texture or the
    element of a texture array; the level is the mip level, 0 the
    largest.
  - It holds addresses: as in C++, it keeps no texture and no render
    buffer alive. A program removes those, with 'deleteLater()', after
    what draws into them. What it gives back is the very cute object it was
    handed, which refuses every use once its C++ object is gone; a copy
    gives the same.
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
  __qt_class__ = 'QRhiColorAttachment'

  #  What C++ makes a QRhiColorAttachment of, unasked, where a
  #  QRhiColorAttachment is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QRhiColorAttachment is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiTexture', 'QRhiRenderBuffer',)

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_color_attachment_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiColorAttachment::texture() const': the
    texture that is drawn into.

    Returns
    -------

    Optional[QRhiTexture]
      The very cute QRhiTexture the attachment was handed, or None where none
      is set.
    """
    #  QRhiTexture *QRhiColorAttachment::texture() const
    address = self.uglySide.call('ritual_cute_rhi_color_attachment_texture')
    return self._giveHanded('texture', QRhiTexture, address)

  def renderBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const':
    the render buffer that is drawn into.

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The very cute QRhiRenderBuffer the attachment was handed, or None where
      none is set.
    """
    #  QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const
    address = self.uglySide.call(
        'ritual_cute_rhi_color_attachment_render_buffer')
    return self._giveHanded('renderBuffer', QRhiRenderBuffer, address)

  def layer(self) -> int:
    """Calls Qt's 'int QRhiColorAttachment::layer() const': the layer that is
    drawn into; 0 at first."""
    #  int QRhiColorAttachment::layer() const
    return self.uglySide.call('ritual_cute_rhi_color_attachment_layer')

  def level(self) -> int:
    """Calls Qt's 'int QRhiColorAttachment::level() const': the mip level
    that is drawn into; 0, the largest, at first."""
    #  int QRhiColorAttachment::level() const
    return self.uglySide.call('ritual_cute_rhi_color_attachment_level')

  def resolveTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiColorAttachment::resolveTexture() const':
    the texture Qt brings several samples a point down to one in.

    Returns
    -------

    Optional[QRhiTexture]
      The very cute QRhiTexture the attachment was handed, or None where none
      is set.
    """
    #  QRhiTexture *QRhiColorAttachment::resolveTexture() const
    address = self.uglySide.call(
        'ritual_cute_rhi_color_attachment_resolve_texture')
    return self._giveHanded('resolveTexture', QRhiTexture, address)

  def resolveLayer(self) -> int:
    """Calls Qt's 'int QRhiColorAttachment::resolveLayer() const': the layer
    of 'resolveTexture' Qt writes; 0 at first."""
    #  int QRhiColorAttachment::resolveLayer() const
    return self.uglySide.call(
        'ritual_cute_rhi_color_attachment_resolve_layer')

  def resolveLevel(self) -> int:
    """Calls Qt's 'int QRhiColorAttachment::resolveLevel() const': the mip
    level of 'resolveTexture' Qt writes; 0 at first."""
    #  int QRhiColorAttachment::resolveLevel() const
    return self.uglySide.call(
        'ritual_cute_rhi_color_attachment_resolve_level')

  def multiViewCount(self) -> int:
    """Calls Qt's 'int QRhiColorAttachment::multiViewCount() const': how many
    layers one pass draws into at once, as for the two eyes of a headset; 0
    at first, and 0 or 1 for one alone."""
    #  int QRhiColorAttachment::multiViewCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_color_attachment_multi_view_count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiTexture)
  @overload(NoneType)
  def setTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setTexture(QRhiTexture *tex)': the
    texture that is drawn into, made with the flag
    'QRhiTexture.Flag.RenderTarget'. Qt allows no render buffer beside it.

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object, which the attachment does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiColorAttachment::setTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_color_attachment_set_texture', self._addressOf(tex))
    self._noteHanded(texture=tex)

  @overload(QRhiRenderBuffer)
  @overload(NoneType)
  def setRenderBuffer(self, rb: Optional[QRhiRenderBuffer]) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setRenderBuffer(QRhiRenderBuffer
    *rb)': the render buffer that is drawn into, of the type
    'QRhiRenderBuffer.Type.Color'. Qt allows no texture beside it.

    Parameters
    ----------

    rb : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object, which the attachment does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiColorAttachment::setRenderBuffer(QRhiRenderBuffer *rb)
    self.uglySide.call(
        'ritual_cute_rhi_color_attachment_set_render_buffer',
        self._addressOf(rb))
    self._noteHanded(renderBuffer=rb)

  @overload(int)
  def setLayer(self, layer: int) -> None:
    """Calls Qt's 'void QRhiColorAttachment::setLayer(int layer)'."""
    #  void QRhiColorAttachment::setLayer(int layer)
    self.uglySide.call('ritual_cute_rhi_color_attachment_set_layer', layer)

  @overload(int)
  def setLevel(self, level: int) -> None:
    """Calls Qt's 'void QRhiColorAttachment::setLevel(int level)'."""
    #  void QRhiColorAttachment::setLevel(int level)
    self.uglySide.call('ritual_cute_rhi_color_attachment_set_level', level)

  @overload(QRhiTexture)
  @overload(NoneType)
  def setResolveTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QRhiColorAttachment::setResolveTexture(QRhiTexture
    *tex)': the texture Qt brings several samples a point down to one in, as
    each pass ends. It has one sample a point and the size of what is drawn
    into.

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object, which the attachment does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiColorAttachment::setResolveTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_color_attachment_set_resolve_texture',
        self._addressOf(tex))
    self._noteHanded(resolveTexture=tex)

  @overload(int)
  def setResolveLayer(self, layer: int) -> None:
    """Calls Qt's 'void QRhiColorAttachment::setResolveLayer(int layer)'."""
    #  void QRhiColorAttachment::setResolveLayer(int layer)
    self.uglySide.call(
        'ritual_cute_rhi_color_attachment_set_resolve_layer', layer)

  @overload(int)
  def setResolveLevel(self, level: int) -> None:
    """Calls Qt's 'void QRhiColorAttachment::setResolveLevel(int level)'."""
    #  void QRhiColorAttachment::setResolveLevel(int level)
    self.uglySide.call(
        'ritual_cute_rhi_color_attachment_set_resolve_level', level)

  @overload(int)
  def setMultiViewCount(self, count: int) -> None:
    """Calls Qt's 'void QRhiColorAttachment::setMultiViewCount(int count)':
    from 2 on, one pass draws into that many layers at once, from 'layer' on,
    and the texture is a texture array. Only where
    'QRhi.isFeatureSupported(QRhi.Feature.MultiView)' holds."""
    #  void QRhiColorAttachment::setMultiViewCount(int count)
    self.uglySide.call(
        'ritual_cute_rhi_color_attachment_set_multi_view_count', count)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiColorAttachment:
    """
    Gives a new QRhiColorAttachment made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiColorAttachment(self)

  def __deepcopy__(self, memo: dict) -> QRhiColorAttachment:
    """As '__copy__': C++ copies a QRhiColorAttachment whole."""
    return QRhiColorAttachment(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiColorAttachment::QRhiColorAttachment()', which is called at the
    first use: neither a texture nor a render buffer yet. A render target
    takes none like that; see 'QRhi.newTextureRenderTarget'.
    """
    #  QRhiColorAttachment::QRhiColorAttachment()
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_color_attachment_new',
    ))

  @overload(QRhiTexture)
  def __init__(self, texture: QRhiTexture) -> None:
    """
    Calls Qt's 'QRhiColorAttachment::QRhiColorAttachment(QRhiTexture
    *texture)' at once: layer 0 and level 0 of the texture.

    Parameters
    ----------

    texture : QRhiTexture
      Passed on as the address of its C++ object, which the attachment
      does not keep alive; see 'setTexture'.
    """
    #  QRhiColorAttachment::QRhiColorAttachment(QRhiTexture *texture)
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_color_attachment_new_of_texture',
        self._addressOf(texture),
    ))
    self._getUglySide()
    self._noteHanded(texture=texture)

  @overload(QRhiRenderBuffer)
  def __init__(self, renderBuffer: QRhiRenderBuffer) -> None:
    """
    Calls Qt's 'QRhiColorAttachment::QRhiColorAttachment(QRhiRenderBuffer
    *renderBuffer)' at once.

    Parameters
    ----------

    renderBuffer : QRhiRenderBuffer
      Passed on as the address of its C++ object, which the attachment
      does not keep alive; see 'setRenderBuffer'.
    """
    #  QRhiColorAttachment::QRhiColorAttachment(QRhiRenderBuffer
    #      *renderBuffer)
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_color_attachment_new_of_render_buffer',
        self._addressOf(renderBuffer),
    ))
    self._getUglySide()
    self._noteHanded(renderBuffer=renderBuffer)

  @overload(THIS)
  def __init__(self, other: QRhiColorAttachment) -> None:
    """
    Calls C++'s copy constructor of QRhiColorAttachment at once, as C++ does:
    it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiColorAttachment
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiColorAttachment::QRhiColorAttachment(const QRhiColorAttachment
    #      &other)
    self._noteCreation(QRhiColorAttachment, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_color_attachment_copy',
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
