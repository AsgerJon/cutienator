"""
QSGOpaqueTextureMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgtexturematerial.h, Qt 6.12.0. Changes made here are lost, save
#  'compare', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSGMaterial, QSGRendererInterface, QSGTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGMaterialShader, QSGMaterialType

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGOpaqueTextureMaterial(QSGMaterial):
  """
  The cute side of Qt's QSGOpaqueTextureMaterial: a plain Python object
  standing in front of one C++ QSGOpaqueTextureMaterial.

  It is built on the cute 'QSGMaterial', as Qt's QSGOpaqueTextureMaterial is
  built on Qt's QSGMaterial, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGOpaqueTextureMaterial that has a ritual and that
  Python can call so far, 15 names in all: 'type', 'createShader', 'compare',
  'setTexture', 'texture', 'setMipmapFiltering', 'mipmapFiltering',
  'setFiltering', 'filtering', 'setHorizontalWrapMode', 'horizontalWrapMode',
  'setVerticalWrapMode', 'verticalWrapMode', 'setAnisotropyLevel',
  'anisotropyLevel'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QSGOpaqueTextureMaterial that Python can read are
  attributes, 7 in all: 'm_texture', 'm_filtering', 'm_mipmap_filtering',
  'm_horizontal_wrap', 'm_vertical_wrap', 'm_anisotropy_level', 'm_reserved';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSGOpaqueTextureMaterial is created at the first use, not by
    'QSGOpaqueTextureMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QSGOpaqueTextureMaterial.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGOpaqueTextureMaterial'

  #  A C++ QSGOpaqueTextureMaterial Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGOpaqueTextureMaterial'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGOpaqueTextureMaterial, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_filtering = Field()
  m_mipmap_filtering = Field()
  m_horizontal_wrap = Field()
  m_vertical_wrap = Field()
  m_anisotropy_level = Field()
  m_reserved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QSGTexture *
    QSGOpaqueTextureMaterial::m_texture'.
    """
    #  reads the data member QSGTexture * QSGOpaqueTextureMaterial::m_texture
    address = self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial9m_texture',
    )
    return QSGTexture._cuteAt(address)

  @m_filtering.GET
  def _getM_filtering(self) -> int:
    """
    Reads Qt's data member 'uint QSGOpaqueTextureMaterial::m_filtering'.
    """
    #  reads the data member uint QSGOpaqueTextureMaterial::m_filtering
    return self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial11m_filtering',
    )

  @m_mipmap_filtering.GET
  def _getM_mipmap_filtering(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGOpaqueTextureMaterial::m_mipmap_filtering'.
    """
    #  reads the data member uint
    #      QSGOpaqueTextureMaterial::m_mipmap_filtering
    return self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial18m_mipmap_filtering',
    )

  @m_horizontal_wrap.GET
  def _getM_horizontal_wrap(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGOpaqueTextureMaterial::m_horizontal_wrap'.
    """
    #  reads the data member uint QSGOpaqueTextureMaterial::m_horizontal_wrap
    return self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial17m_horizontal_wrap',
    )

  @m_vertical_wrap.GET
  def _getM_vertical_wrap(self) -> int:
    """
    Reads Qt's data member 'uint QSGOpaqueTextureMaterial::m_vertical_wrap'.
    """
    #  reads the data member uint QSGOpaqueTextureMaterial::m_vertical_wrap
    return self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial15m_vertical_wrap',
    )

  @m_anisotropy_level.GET
  def _getM_anisotropy_level(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGOpaqueTextureMaterial::m_anisotropy_level'.
    """
    #  reads the data member uint
    #      QSGOpaqueTextureMaterial::m_anisotropy_level
    return self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial18m_anisotropy_level',
    )

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'uint QSGOpaqueTextureMaterial::m_reserved'.
    """
    #  reads the data member uint QSGOpaqueTextureMaterial::m_reserved
    return self.uglySide.call(
        'ritual_get_24QSGOpaqueTextureMaterial10m_reserved',
    )

  def type(self) -> Optional[QSGMaterialType]:
    """
    Calls Qt's 'QSGMaterialType *QSGOpaqueTextureMaterial::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#type

    Returns
    -------

    Optional[QSGMaterialType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialType *QSGOpaqueTextureMaterial::type() const
    ritual = 'ritual_ZNK24QSGOpaqueTextureMaterial4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QSGOpaqueTextureMaterial4typeEv'
    address = self.uglySide.call(ritual)
    from . import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @overload(QSGRendererInterface.RenderMode)
  def createShader(
      self,
      renderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGMaterialShader]:
    """
    Calls Qt's 'QSGMaterialShader
    *QSGOpaqueTextureMaterial::createShader(QSGRendererInterface::RenderMode
    renderMode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#createShader

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGMaterialShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialShader
    #      *QSGOpaqueTextureMaterial::createShader(QSGRendererInterface::
    #      RenderMode renderMode) const
    ritual = (
        'ritual_ZNK24QSGOpaqueTextureMaterial12createShaderEN20QSGRendererI'
        'nterface10RenderModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QSGOpaqueTextureMaterial12createShaderEN20QSGRen'
          'dererInterface10RenderModeE')
    address = self.uglySide.call(ritual, renderMode.value)
    from . import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  @overload(QSGMaterial)
  def compare(self, other: QSGMaterial) -> int:
    """
    Calls Qt's 'int QSGOpaqueTextureMaterial::compare(const QSGMaterial
    *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#compare

    Parameters
    ----------

    other : QSGMaterial
      Passed on as the address of its C++ object.
    """
    #  int QSGOpaqueTextureMaterial::compare(const QSGMaterial *other) const
    if not self._isLike(other, QSGOpaqueTextureMaterial):
      #  Qt reads it as one: by hand on 2026-12-23 (the ledger's P247).
      raise TypeException('other', other, QSGOpaqueTextureMaterial)
    for one in (self, other):
      if one.texture() is None:
        infoSpec = """%r has no texture to compare: 'setTexture' gives it
        one."""
        raise RuntimeError(' '.join((infoSpec % (one,)).split()))
    ritual = 'ritual_ZNK24QSGOpaqueTextureMaterial7compareEPK11QSGMaterial'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QSGOpaqueTextureMaterial7compareEPK11QSGMaterial')
    return self.uglySide.call(ritual, self._addressOf(other))

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGOpaqueTextureMaterial::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGOpaqueTextureMaterial::texture() const
    address = self.uglySide.call(
        'ritual_ZNK24QSGOpaqueTextureMaterial7textureEv',
    )
    return QSGTexture._cuteAt(address)

  def mipmapFiltering(self) -> QSGTexture.Filtering:
    """
    Calls Qt's 'QSGTexture::Filtering
    QSGOpaqueTextureMaterial::mipmapFiltering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#mipmapFiltering

    Returns
    -------

    QSGTexture.Filtering
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGTexture.Filtering(number)' gives.
    """
    #  QSGTexture::Filtering QSGOpaqueTextureMaterial::mipmapFiltering()
    #      const
    return QSGTexture.Filtering(self.uglySide.call(
        'ritual_ZNK24QSGOpaqueTextureMaterial15mipmapFilteringEv',
    ))

  def filtering(self) -> QSGTexture.Filtering:
    """
    Calls Qt's 'QSGTexture::Filtering QSGOpaqueTextureMaterial::filtering()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#filtering

    Returns
    -------

    QSGTexture.Filtering
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGTexture.Filtering(number)' gives.
    """
    #  QSGTexture::Filtering QSGOpaqueTextureMaterial::filtering() const
    return QSGTexture.Filtering(self.uglySide.call(
        'ritual_ZNK24QSGOpaqueTextureMaterial9filteringEv',
    ))

  def horizontalWrapMode(self) -> QSGTexture.WrapMode:
    """
    Calls Qt's 'QSGTexture::WrapMode
    QSGOpaqueTextureMaterial::horizontalWrapMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#horizontalWrapMode

    Returns
    -------

    QSGTexture.WrapMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGTexture.WrapMode(number)' gives.
    """
    #  QSGTexture::WrapMode QSGOpaqueTextureMaterial::horizontalWrapMode()
    #      const
    return QSGTexture.WrapMode(self.uglySide.call(
        'ritual_ZNK24QSGOpaqueTextureMaterial18horizontalWrapModeEv',
    ))

  def verticalWrapMode(self) -> QSGTexture.WrapMode:
    """
    Calls Qt's 'QSGTexture::WrapMode
    QSGOpaqueTextureMaterial::verticalWrapMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#verticalWrapMode

    Returns
    -------

    QSGTexture.WrapMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGTexture.WrapMode(number)' gives.
    """
    #  QSGTexture::WrapMode QSGOpaqueTextureMaterial::verticalWrapMode()
    #      const
    return QSGTexture.WrapMode(self.uglySide.call(
        'ritual_ZNK24QSGOpaqueTextureMaterial16verticalWrapModeEv',
    ))

  def anisotropyLevel(self) -> QSGTexture.AnisotropyLevel:
    """
    Calls Qt's 'QSGTexture::AnisotropyLevel
    QSGOpaqueTextureMaterial::anisotropyLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#anisotropyLevel

    Returns
    -------

    QSGTexture.AnisotropyLevel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGTexture.AnisotropyLevel(number)' gives.
    """
    #  QSGTexture::AnisotropyLevel
    #      QSGOpaqueTextureMaterial::anisotropyLevel() const
    return QSGTexture.AnisotropyLevel(self.uglySide.call(
        'ritual_ZNK24QSGOpaqueTextureMaterial15anisotropyLevelEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QSGTexture) -> None:
    """
    Writes Qt's data member 'QSGTexture *
    QSGOpaqueTextureMaterial::m_texture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGTexture, NoneType)):
      raise TypeException('m_texture', value, QSGTexture, NoneType)
    #  writes the data member QSGTexture *
    #      QSGOpaqueTextureMaterial::m_texture
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial9m_texture',
        self._addressOf(value),
    )

  @m_filtering.SET
  def _setM_filtering(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGOpaqueTextureMaterial::m_filtering'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_filtering', value, int)
    #  writes the data member uint QSGOpaqueTextureMaterial::m_filtering
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial11m_filtering', value,
    )

  @m_mipmap_filtering.SET
  def _setM_mipmap_filtering(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGOpaqueTextureMaterial::m_mipmap_filtering'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipmap_filtering', value, int)
    #  writes the data member uint
    #      QSGOpaqueTextureMaterial::m_mipmap_filtering
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial18m_mipmap_filtering', value,
    )

  @m_horizontal_wrap.SET
  def _setM_horizontal_wrap(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGOpaqueTextureMaterial::m_horizontal_wrap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_horizontal_wrap', value, int)
    #  writes the data member uint
    #      QSGOpaqueTextureMaterial::m_horizontal_wrap
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial17m_horizontal_wrap', value,
    )

  @m_vertical_wrap.SET
  def _setM_vertical_wrap(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGOpaqueTextureMaterial::m_vertical_wrap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertical_wrap', value, int)
    #  writes the data member uint QSGOpaqueTextureMaterial::m_vertical_wrap
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial15m_vertical_wrap', value,
    )

  @m_anisotropy_level.SET
  def _setM_anisotropy_level(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGOpaqueTextureMaterial::m_anisotropy_level'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_anisotropy_level', value, int)
    #  writes the data member uint
    #      QSGOpaqueTextureMaterial::m_anisotropy_level
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial18m_anisotropy_level', value,
    )

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGOpaqueTextureMaterial::m_reserved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member uint QSGOpaqueTextureMaterial::m_reserved
    self.uglySide.call(
        'ritual_set_24QSGOpaqueTextureMaterial10m_reserved', value,
    )

  @overload(QSGTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Calls Qt's 'void QSGOpaqueTextureMaterial::setTexture(QSGTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#setTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGOpaqueTextureMaterial::setTexture(QSGTexture *texture)
    self.uglySide.call(
        'ritual_ZN24QSGOpaqueTextureMaterial10setTextureEP10QSGTexture',
        self._addressOf(texture),
    )

  @overload(QSGTexture.Filtering)
  def setMipmapFiltering(self, filteringType: QSGTexture.Filtering) -> None:
    """
    Calls Qt's 'void
    QSGOpaqueTextureMaterial::setMipmapFiltering(QSGTexture::Filtering
    filteringType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#setMipmapFiltering

    Parameters
    ----------

    filteringType : QSGTexture.Filtering
      Passed on as its number.
    """
    #  void
    #      QSGOpaqueTextureMaterial::setMipmapFiltering(QSGTexture::Filtering
    #      filteringType)
    self.uglySide.call(
        'ritual_ZN24QSGOpaqueTextureMaterial18setMipmapFilteringEN10QSGText'
        'ure9FilteringE',
        filteringType.value,
    )

  @overload(QSGTexture.Filtering)
  def setFiltering(self, filteringType: QSGTexture.Filtering) -> None:
    """
    Calls Qt's 'void
    QSGOpaqueTextureMaterial::setFiltering(QSGTexture::Filtering
    filteringType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#setFiltering

    Parameters
    ----------

    filteringType : QSGTexture.Filtering
      Passed on as its number.
    """
    #  void QSGOpaqueTextureMaterial::setFiltering(QSGTexture::Filtering
    #      filteringType)
    self.uglySide.call(
        'ritual_ZN24QSGOpaqueTextureMaterial12setFilteringEN10QSGTexture9Fi'
        'lteringE',
        filteringType.value,
    )

  @overload(QSGTexture.WrapMode)
  def setHorizontalWrapMode(self, mode: QSGTexture.WrapMode) -> None:
    """
    Calls Qt's 'void
    QSGOpaqueTextureMaterial::setHorizontalWrapMode(QSGTexture::WrapMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html

    Parameters
    ----------

    mode : QSGTexture.WrapMode
      Passed on as its number.
    """
    #  void QSGOpaqueTextureMaterial::setHorizontalWrapMode(QSGTexture::
    #      WrapMode mode)
    self.uglySide.call(
        'ritual_ZN24QSGOpaqueTextureMaterial21setHorizontalWrapModeEN10QSGT'
        'exture8WrapModeE',
        mode.value,
    )

  @overload(QSGTexture.WrapMode)
  def setVerticalWrapMode(self, mode: QSGTexture.WrapMode) -> None:
    """
    Calls Qt's 'void
    QSGOpaqueTextureMaterial::setVerticalWrapMode(QSGTexture::WrapMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#setVerticalWrapMode

    Parameters
    ----------

    mode : QSGTexture.WrapMode
      Passed on as its number.
    """
    #  void
    #      QSGOpaqueTextureMaterial::setVerticalWrapMode(QSGTexture::WrapMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN24QSGOpaqueTextureMaterial19setVerticalWrapModeEN10QSGTex'
        'ture8WrapModeE',
        mode.value,
    )

  @overload(QSGTexture.AnisotropyLevel)
  def setAnisotropyLevel(self, level: QSGTexture.AnisotropyLevel) -> None:
    """
    Calls Qt's 'void
    QSGOpaqueTextureMaterial::setAnisotropyLevel(QSGTexture::AnisotropyLevel
    level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html#setAnisotropyLevel

    Parameters
    ----------

    level : QSGTexture.AnisotropyLevel
      Passed on as its number.
    """
    #  void QSGOpaqueTextureMaterial::setAnisotropyLevel(QSGTexture::
    #      AnisotropyLevel level)
    self.uglySide.call(
        'ritual_ZN24QSGOpaqueTextureMaterial18setAnisotropyLevelEN10QSGText'
        'ure15AnisotropyLevelE',
        level.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGOpaqueTextureMaterial::QSGOpaqueTextureMaterial()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgopaquetexturematerial.html
    """
    #  QSGOpaqueTextureMaterial::QSGOpaqueTextureMaterial()
    self._noteCreation(QSGOpaqueTextureMaterial, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QSGOpaqueTextureMaterialC1Ev',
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
