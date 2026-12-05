"""
Qt3DRender::Render::ShaderImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/shaderimage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::ShaderImage to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ShaderImage(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::ShaderImage: a plain Python
  object standing in front of one C++ Qt3DRender::Render::ShaderImage.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::ShaderImage is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ShaderImage that has a ritual
  and that Python can call so far, 8 names in all: 'cleanup',
  'syncFromFrontEnd', 'textureId', 'mipLevel', 'layer', 'layered', 'access',
  'format'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DRender::Render::ShaderImage that Python can read are
  attributes, 6 in all: 'm_textureId', 'm_mipLevel', 'm_layer', 'm_layered',
  'm_access', 'm_format'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ShaderImage is created at the first use, not
    by 'Qt3DRender::Render::ShaderImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::ShaderImage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ShaderImage'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ShaderImage, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_textureId = Field()
  m_mipLevel = Field()
  m_layer = Field()
  m_layered = Field()
  m_access = Field()
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureId.GET
  def _getM_textureId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::ShaderImage::m_textureId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::ShaderImage. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::ShaderImage::m_textureId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11ShaderImage11m_textureId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_mipLevel.GET
  def _getM_mipLevel(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::ShaderImage::m_mipLevel'.
    """
    #  reads the data member int Qt3DRender::Render::ShaderImage::m_mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11ShaderImage10m_mipLevel',
    )

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::ShaderImage::m_layer'.
    """
    #  reads the data member int Qt3DRender::Render::ShaderImage::m_layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11ShaderImage7m_layer',
    )

  @m_layered.GET
  def _getM_layered(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Render::ShaderImage::m_layered'.
    """
    #  reads the data member bool Qt3DRender::Render::ShaderImage::m_layered
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11ShaderImage9m_layered',
    )

  @m_access.GET
  def _getM_access(self) -> Qt3DRender.QShaderImage.Access:
    """
    Reads Qt's data member 'Qt3DRender::QShaderImage::Access
    Qt3DRender::Render::ShaderImage::m_access'.
    """
    #  reads the data member QShaderImage::Access
    #      Qt3DRender::Render::ShaderImage::m_access
    return Qt3DRender.QShaderImage.Access(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11ShaderImage8m_access',
    ))

  @m_format.GET
  def _getM_format(self) -> Qt3DRender.QShaderImage.ImageFormat:
    """
    Reads Qt's data member 'Qt3DRender::QShaderImage::ImageFormat
    Qt3DRender::Render::ShaderImage::m_format'.
    """
    #  reads the data member QShaderImage::ImageFormat
    #      Qt3DRender::Render::ShaderImage::m_format
    return Qt3DRender.QShaderImage.ImageFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11ShaderImage8m_format',
    ))

  def textureId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::ShaderImage::textureId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#textureId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::ShaderImage::textureId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render11ShaderImage9textureIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def mipLevel(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::ShaderImage::mipLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#mipLevel
    """
    #  int Qt3DRender::Render::ShaderImage::mipLevel() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render11ShaderImage8mipLevelEv',
    )

  def layer(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::ShaderImage::layer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#layer
    """
    #  int Qt3DRender::Render::ShaderImage::layer() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render11ShaderImage5layerEv',
    )

  def layered(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::ShaderImage::layered() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#layered
    """
    #  bool Qt3DRender::Render::ShaderImage::layered() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render11ShaderImage7layeredEv',
    )

  def access(self) -> Qt3DRender.QShaderImage.Access:
    """
    Calls Qt's 'QShaderImage::Access
    Qt3DRender::Render::ShaderImage::access() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#access

    Returns
    -------

    Qt3DRender.QShaderImage.Access
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QShaderImage.Access(number)' gives.
    """
    #  QShaderImage::Access Qt3DRender::Render::ShaderImage::access() const
    return Qt3DRender.QShaderImage.Access(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render11ShaderImage6accessEv',
    ))

  def format(self) -> Qt3DRender.QShaderImage.ImageFormat:
    """
    Calls Qt's 'QShaderImage::ImageFormat
    Qt3DRender::Render::ShaderImage::format() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#format

    Returns
    -------

    Qt3DRender.QShaderImage.ImageFormat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QShaderImage.ImageFormat(number)' gives.
    """
    #  QShaderImage::ImageFormat Qt3DRender::Render::ShaderImage::format()
    #      const
    return Qt3DRender.QShaderImage.ImageFormat(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render11ShaderImage6formatEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureId.SET
  def _setM_textureId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::ShaderImage::m_textureId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_textureId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::ShaderImage::m_textureId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11ShaderImage11m_textureId',
        self._valueOf(value),
    )

  @m_mipLevel.SET
  def _setM_mipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::ShaderImage::m_mipLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevel', value, int)
    #  writes the data member int Qt3DRender::Render::ShaderImage::m_mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11ShaderImage10m_mipLevel', value,
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::Render::ShaderImage::m_layer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int Qt3DRender::Render::ShaderImage::m_layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11ShaderImage7m_layer', value,
    )

  @m_layered.SET
  def _setM_layered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::ShaderImage::m_layered'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_layered', value, bool)
    #  writes the data member bool Qt3DRender::Render::ShaderImage::m_layered
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11ShaderImage9m_layered', value,
    )

  @m_access.SET
  def _setM_access(self, value: Qt3DRender.QShaderImage.Access) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderImage::Access
    Qt3DRender::Render::ShaderImage::m_access'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderImage.Access):
      raise TypeException('m_access', value, Qt3DRender.QShaderImage.Access)
    #  writes the data member QShaderImage::Access
    #      Qt3DRender::Render::ShaderImage::m_access
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11ShaderImage8m_access', value.value,
    )

  @m_format.SET
  def _setM_format(self, value: Qt3DRender.QShaderImage.ImageFormat) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderImage::ImageFormat
    Qt3DRender::Render::ShaderImage::m_format'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderImage.ImageFormat):
      raise TypeException(
          'm_format', value, Qt3DRender.QShaderImage.ImageFormat)
    #  writes the data member QShaderImage::ImageFormat
    #      Qt3DRender::Render::ShaderImage::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11ShaderImage8m_format', value.value,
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
    'Qt3DRender::Render::ShaderImage::ShaderImage()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#ShaderImage
    """
    #  Qt3DRender::Render::ShaderImage::ShaderImage()
    self._noteCreation(ShaderImage, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render11ShaderImageC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::ShaderImage::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html#cleanup
    """
    #  void Qt3DRender::Render::ShaderImage::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render11ShaderImage7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::ShaderImage::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderimage.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::ShaderImage::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render11ShaderImage16syncFromFrontEndEPKN8Qt'
        '3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render11ShaderImage16syncFromFrontEndE'
          'PKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
