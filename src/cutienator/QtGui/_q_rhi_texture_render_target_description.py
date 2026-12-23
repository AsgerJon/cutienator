"""
QRhiTextureRenderTargetDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QRhiTextureRenderTargetDescription in 'rhi/qrhi.h', a folder of headers
#  ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiColorAttachment, QRhiRenderBuffer, QRhiShadingRateMap
from . import QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiTextureRenderTargetDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureRenderTargetDescription: all that a
  render target made of textures draws into: a QRhiColorAttachment for
  each picture its colors go to, and where its depth and its stencil go,
  a QRhiRenderBuffer or a QRhiTexture. 'QRhi.newTextureRenderTarget'
  takes one.

  A program makes one, as in C++:
  'QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture))'.
  C++ hands one around as a copy, so every C++ object behind a cute one
  is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'setColorAttachments', 'colorAttachmentAt', 'colorAttachmentCount',
  'depthStencilBuffer', 'setDepthStencilBuffer', 'depthTexture',
  'setDepthTexture', 'depthLayer', 'setDepthLayer',
  'depthResolveTexture', 'setDepthResolveTexture', 'shadingRateMap' and
  'setShadingRateMap'. It can be made from Python, in 5 ways; see
  '__init__'.

  What to expect
  --------------

  - 'setColorAttachments' takes a list of Python, where C++ takes a list
    in braces or two iterators. The description keeps a copy of each
    element.
  - 'colorAttachmentAt' gives a copy, where C++ gives the address of the
    attachment inside the description.
  - C++ makes a QRhiColorAttachment of a texture by itself where one is
    taken. Python says it: 'QRhiColorAttachment(texture)'.
  - Depth and stencil go into 'depthStencilBuffer' or into
    'depthTexture', never both. The render buffer is the usual one; the
    texture is for depth a shader reads afterwards.
  - It holds addresses: as in C++, it keeps no texture and no render
    buffer alive. A program removes those, with 'deleteLater()', after
    what draws into them. What it gives back is the very cute object it was
    handed, as of QRhiColorAttachment.
  - Qt has no '==' for the class: two cute objects are equal when they
    are the same object.

  What is left out, and why
  -------------------------

  - Qt's 'cbeginColorAttachments' and 'cendColorAttachments': iterators
    of C++; 'colorAttachmentCount' and 'colorAttachmentAt' stand for
    them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _arrayOf(attachments: List[Any]) -> Any:
    """Gives an array of 'ctypes' of the addresses of the C++ objects
    behind a list of cute attachments, which the caller keeps by a name
    until its ritual has run. Raises TypeException for an element that
    is no QRhiColorAttachment."""
    addresses = []
    for item in attachments:
      if not isinstance(item, QRhiColorAttachment):
        raise TypeException('attachment', item, QRhiColorAttachment)
      addresses.append(CuteMixin._valueOf(item, 'QRhiColorAttachment'))
    return (ctypes.c_void_p * len(addresses))(*addresses)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureRenderTargetDescription'

  #  What C++ makes a QRhiTextureRenderTargetDescription of, unasked, where a
  #  QRhiTextureRenderTargetDescription is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QRhiTextureRenderTargetDescription is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRhiColorAttachment',)

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_target_description_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def depthStencilBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer
    *QRhiTextureRenderTargetDescription::depthStencilBuffer() const': the
    render buffer depth and stencil go into.

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The very cute QRhiRenderBuffer the description was handed, or None
      where none is set.
    """
    #  QRhiRenderBuffer
    #      *QRhiTextureRenderTargetDescription::depthStencilBuffer() const
    address = self.uglySide.call(
        'ritual_cute_rhi_target_description_depth_stencil_buffer')
    return self._giveHanded('depthStencilBuffer', QRhiRenderBuffer, address)

  def depthTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QRhiTextureRenderTargetDescription::depthTexture() const': the texture
    depth goes into.

    Returns
    -------

    Optional[QRhiTexture]
      The very cute QRhiTexture the description was handed, or None
      where none is set.
    """
    #  QRhiTexture *QRhiTextureRenderTargetDescription::depthTexture() const
    address = self.uglySide.call(
        'ritual_cute_rhi_target_description_depth_texture')
    return self._giveHanded('depthTexture', QRhiTexture, address)

  def depthLayer(self) -> int:
    """Calls Qt's 'int QRhiTextureRenderTargetDescription::depthLayer()
    const': the element of 'depthTexture' depth goes into, where that is a
    texture array; -1, no one element, at first."""
    #  int QRhiTextureRenderTargetDescription::depthLayer() const
    return self.uglySide.call(
        'ritual_cute_rhi_target_description_depth_layer')

  def depthResolveTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QRhiTextureRenderTargetDescription::depthResolveTexture() const': the
    texture Qt brings a depth with several samples a point down to one in.

    Returns
    -------

    Optional[QRhiTexture]
      The very cute QRhiTexture the description was handed, or None
      where none is set.
    """
    #  QRhiTexture *QRhiTextureRenderTargetDescription::depthResolveTexture()
    #      const
    address = self.uglySide.call(
        'ritual_cute_rhi_target_description_depth_resolve_texture')
    return self._giveHanded('depthResolveTexture', QRhiTexture, address)

  def shadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Calls Qt's 'QRhiShadingRateMap
    *QRhiTextureRenderTargetDescription::shadingRateMap() const': how finely
    each part of the picture is shaded.

    Returns
    -------

    Optional[QRhiShadingRateMap]
      The very cute QRhiShadingRateMap the description was handed, or None
      where none is set.
    """
    #  QRhiShadingRateMap
    #      *QRhiTextureRenderTargetDescription::shadingRateMap() const
    address = self.uglySide.call(
        'ritual_cute_rhi_target_description_shading_rate_map')
    return self._giveHanded('shadingRateMap', QRhiShadingRateMap, address)

  def colorAttachmentCount(self) -> int:
    """Calls Qt's 'qsizetype
    QRhiTextureRenderTargetDescription::colorAttachmentCount() const'."""
    #  qsizetype QRhiTextureRenderTargetDescription::colorAttachmentCount()
    #      const
    return self.uglySide.call(
        'ritual_cute_rhi_target_description_color_attachment_count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiRenderBuffer)
  @overload(NoneType)
  def setDepthStencilBuffer(
      self,
      renderBuffer: Optional[QRhiRenderBuffer],
  ) -> None:
    """
    Calls Qt's 'void QRhiTextureRenderTargetDescription::
    setDepthStencilBuffer(QRhiRenderBuffer *renderBuffer)': the render buffer
    depth and stencil go into, of the type
    'QRhiRenderBuffer.Type.DepthStencil'. Qt allows no 'depthTexture' beside
    it.

    Parameters
    ----------

    renderBuffer : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object, which the description does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiTextureRenderTargetDescription::
    #      setDepthStencilBuffer(QRhiRenderBuffer *renderBuffer)
    self.uglySide.call(
        'ritual_cute_rhi_target_description_set_depth_stencil_buffer',
        self._addressOf(renderBuffer))
    self._noteHanded(depthStencilBuffer=renderBuffer)

  @overload(QRhiTexture)
  @overload(NoneType)
  def setDepthTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setDepthTexture(QRhiTexture
    *texture)': the texture depth goes into, of a format for it, as
    'QRhiTexture.Format.D32F'; stencil too where the format holds it, as
    'D24S8'. Qt allows no 'depthStencilBuffer' beside it.

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object, which the description does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiTextureRenderTargetDescription::setDepthTexture(QRhiTexture
    #      *texture)
    self.uglySide.call(
        'ritual_cute_rhi_target_description_set_depth_texture',
        self._addressOf(texture))
    self._noteHanded(depthTexture=texture)

  @overload(int)
  def setDepthLayer(self, depthLayer: int) -> None:
    """Calls Qt's 'void QRhiTextureRenderTargetDescription::setDepthLayer(int
    depthLayer)': Qt allows no number beyond the elements the texture has."""
    #  void QRhiTextureRenderTargetDescription::setDepthLayer(int depthLayer)
    self.uglySide.call(
        'ritual_cute_rhi_target_description_set_depth_layer', depthLayer)

  @overload(QRhiTexture)
  @overload(NoneType)
  def setDepthResolveTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setDepthResolveTexture(QRhiTexture
    *tex)': the texture Qt brings a depth with several samples a point down
    to one in, of the format of 'depthTexture'. Only where
    'QRhi.isFeatureSupported(QRhi.Feature.ResolveDepthStencil)' holds.

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object, which the description does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiTextureRenderTargetDescription::
    #      setDepthResolveTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_cute_rhi_target_description_set_depth_resolve_texture',
        self._addressOf(tex))
    self._noteHanded(depthResolveTexture=tex)

  @overload(QRhiShadingRateMap)
  @overload(NoneType)
  def setShadingRateMap(self, map: Optional[QRhiShadingRateMap]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setShadingRateMap(QRhiShadingRateMap
    *map)': how finely each part of the picture is shaded. Only where
    'QRhi.isFeatureSupported(QRhi.Feature.VariableRateShadingMap)' holds.

    Parameters
    ----------

    map : Optional[QRhiShadingRateMap]
      Passed on as the address of its C++ object, which the description does
      not keep alive. None is passed on as no object.
    """
    #  void QRhiTextureRenderTargetDescription::
    #      setShadingRateMap(QRhiShadingRateMap *map)
    self.uglySide.call(
        'ritual_cute_rhi_target_description_set_shading_rate_map',
        self._addressOf(map))
    self._noteHanded(shadingRateMap=map)

  @overload(list)
  def setColorAttachments(self, list: List[QRhiColorAttachment]) -> None:
    """
    Calls Qt's 'void
    QRhiTextureRenderTargetDescription::setColorAttachments(InputIterator
    first, InputIterator last)': the attachments given take the place of
    those the description had.

    Parameters
    ----------

    list : List[QRhiColorAttachment]
      A list of Python. The description keeps a copy of each element,
      which stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiColorAttachment. Nothing reaches C++ then.
    """
    #  template<typename InputIterator> void
    #      QRhiTextureRenderTargetDescription::setColorAttachments(
    #      InputIterator first, InputIterator last)
    held = self._arrayOf(list)
    self.uglySide.call(
        'ritual_cute_rhi_target_description_set_color_attachments',
        ctypes.addressof(held), len(held))
    self._noteHanded(
        colorAttachments=(*(one.__handed_in__ for one in list),))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureRenderTargetDescription:
    """
    Gives a new QRhiTextureRenderTargetDescription made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiTextureRenderTargetDescription(self)

  def __deepcopy__(self, memo: dict) -> QRhiTextureRenderTargetDescription:
    """As '__copy__': C++ copies a QRhiTextureRenderTargetDescription
    whole."""
    return QRhiTextureRenderTargetDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiTextureRenderTargetDescription::
    QRhiTextureRenderTargetDescription()', which is called at the first
    use: nothing to draw into yet.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription()
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_target_description_new'))

  @overload(QRhiColorAttachment)
  def __init__(self, colorAttachment: QRhiColorAttachment) -> None:
    """
    Calls Qt's 'QRhiTextureRenderTargetDescription::
    QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    &colorAttachment)' at once: one picture for the colors, and no depth.

    Parameters
    ----------

    colorAttachment : QRhiColorAttachment
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    #      &colorAttachment)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_target_description_new_of_color',
            self._valueOf(colorAttachment)))
    self._getUglySide()
    self._noteHanded(colorAttachments=(colorAttachment.__handed_in__,))

  @overload(QRhiColorAttachment, QRhiRenderBuffer)
  def __init__(
      self,
      colorAttachment: QRhiColorAttachment,
      depthStencilBuffer: QRhiRenderBuffer,
  ) -> None:
    """
    Calls Qt's 'QRhiTextureRenderTargetDescription::
    QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    &colorAttachment, QRhiRenderBuffer *depthStencilBuffer)' at once: one
    picture for the colors, and a render buffer for depth and stencil.

    Parameters
    ----------

    colorAttachment : QRhiColorAttachment
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.

    depthStencilBuffer : QRhiRenderBuffer
      Passed on as the address of its C++ object, which the description
      does not keep alive; see 'setDepthStencilBuffer'.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    #      &colorAttachment, QRhiRenderBuffer *depthStencilBuffer)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_cute_rhi_target_description_new_of_color_and_buffer',
            self._valueOf(colorAttachment),
            self._addressOf(depthStencilBuffer)))
    self._getUglySide()
    self._noteHanded(
        colorAttachments=(colorAttachment.__handed_in__,),
        depthStencilBuffer=depthStencilBuffer)

  @overload(QRhiColorAttachment, QRhiTexture)
  def __init__(
      self,
      colorAttachment: QRhiColorAttachment,
      depthTexture: QRhiTexture,
  ) -> None:
    """
    Calls Qt's 'QRhiTextureRenderTargetDescription::
    QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    &colorAttachment, QRhiTexture *depthTexture)' at once: one picture
    for the colors, and a texture for depth.

    Parameters
    ----------

    colorAttachment : QRhiColorAttachment
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.

    depthTexture : QRhiTexture
      Passed on as the address of its C++ object, which the description
      does not keep alive; see 'setDepthTexture'.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const QRhiColorAttachment
    #      &colorAttachment, QRhiTexture *depthTexture)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_cute_rhi_target_description_new_of_color_and_texture',
            self._valueOf(colorAttachment),
            self._addressOf(depthTexture)))
    self._getUglySide()
    self._noteHanded(
        colorAttachments=(colorAttachment.__handed_in__,),
        depthTexture=depthTexture)

  @overload(THIS)
  def __init__(self, other: QRhiTextureRenderTargetDescription) -> None:
    """
    Calls C++'s copy constructor of QRhiTextureRenderTargetDescription at
    once, as C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiTextureRenderTargetDescription
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiTextureRenderTargetDescription::
    #      QRhiTextureRenderTargetDescription(const
    #      QRhiTextureRenderTargetDescription &other)
    self._noteCreation(
        QRhiTextureRenderTargetDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_target_description_copy',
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

  @overload(int)
  def colorAttachmentAt(self, index: int) -> QRhiColorAttachment:
    """
    Calls Qt's 'const QRhiColorAttachment
    *QRhiTextureRenderTargetDescription::colorAttachmentAt(qsizetype
    index) const'.

    Returns
    -------

    QRhiColorAttachment
      A new cute QRhiColorAttachment around a copy of the attachment at
      'index'. Python owns it; changing it changes nothing in the
      description.

    Raises
    ------

    IndexError
      The description has no attachment at 'index'.
    """
    #  const QRhiColorAttachment
    #      *QRhiTextureRenderTargetDescription::colorAttachmentAt(qsizetype
    #      index) const
    if not 0 <= index < self.colorAttachmentCount():
      infoSpec = """QRhiTextureRenderTargetDescription.colorAttachmentAt:
      no attachment at %d, the description has %d."""
      info = infoSpec % (index, self.colorAttachmentCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_target_description_color_attachment_at', index)
    attachment = QRhiColorAttachment._cuteOwning(address)
    handed = (self.__handed_in__ or {}).get('colorAttachments', None)
    attachment.__handed_in__ = None if handed is None else handed[index]
    return attachment

  def _checkAttached(self) -> None:
    """
    Refuses a description a render target would read through no address:
    Qt takes it that each color attachment has a texture or a render
    buffer, and looks neither up before reading its size.

    Raises
    ------

    ValueError
      A color attachment has neither a texture nor a render buffer.
    """
    for index in range(self.colorAttachmentCount()):
      item = self.colorAttachmentAt(index)
      if item.uglySide.call(
          'ritual_cute_rhi_color_attachment_texture') is not None:
        continue
      if item.uglySide.call(
          'ritual_cute_rhi_color_attachment_render_buffer') is not None:
        continue
      infoSpec = """The color attachment at %d of the description has
      neither a texture nor a render buffer, and Qt would read one of
      the two through no address. Hand it one, as
      'QRhiColorAttachment(texture)'."""
      raise ValueError(' '.join((infoSpec % index).split()))
