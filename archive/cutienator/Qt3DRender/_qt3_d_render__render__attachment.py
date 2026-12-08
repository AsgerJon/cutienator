"""
Qt3DRender::Render::Attachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/attachmentpack_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::Attachment to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender


class Attachment(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::Attachment: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Attachment.

  C++ hands a Qt3DRender::Render::Attachment around as a copy, so every C++
  Qt3DRender::Render::Attachment behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::Attachment yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::Attachment that Python can read are attributes, 6 in
  all: 'm_name', 'm_mipLevel', 'm_layer', 'm_textureUuid', 'm_point',
  'm_face'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::Attachment::~Attachment()': the destructor:
    Python removes its C++ Qt3DRender::Render::Attachment by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Attachment is created at the first use, not
    by 'Qt3DRender::Render::Attachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::Attachment back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Render::Attachment.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Attachment'

  #  Qt's '~Qt3DRender::Render::Attachment()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::Attachment behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render10AttachmentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Attachment, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_mipLevel = Field()
  m_layer = Field()
  m_textureUuid = Field()
  m_point = Field()
  m_face = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DRender::Render::Attachment::m_name'.
    """
    #  reads the data member QString Qt3DRender::Render::Attachment::m_name
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10Attachment6m_name',
    )

  @m_mipLevel.GET
  def _getM_mipLevel(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::Attachment::m_mipLevel'.
    """
    #  reads the data member int Qt3DRender::Render::Attachment::m_mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10Attachment10m_mipLevel',
    )

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::Attachment::m_layer'.
    """
    #  reads the data member int Qt3DRender::Render::Attachment::m_layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10Attachment7m_layer',
    )

  @m_textureUuid.GET
  def _getM_textureUuid(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Attachment::m_textureUuid' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Attachment. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Attachment::m_textureUuid
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10Attachment13m_textureUuid',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_point.GET
  def _getM_point(self) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::Attachment::m_point'.
    """
    #  reads the data member QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::Attachment::m_point
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10Attachment7m_point',
    ))

  @m_face.GET
  def _getM_face(self) -> Qt3DRender.QAbstractTexture.CubeMapFace:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::Render::Attachment::m_face'.
    """
    #  reads the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::Render::Attachment::m_face
    return Qt3DRender.QAbstractTexture.CubeMapFace(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10Attachment6m_face',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DRender::Render::Attachment::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DRender::Render::Attachment::m_name
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10Attachment6m_name', value,
    )

  @m_mipLevel.SET
  def _setM_mipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::Render::Attachment::m_mipLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevel', value, int)
    #  writes the data member int Qt3DRender::Render::Attachment::m_mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10Attachment10m_mipLevel', value,
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::Render::Attachment::m_layer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int Qt3DRender::Render::Attachment::m_layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10Attachment7m_layer', value,
    )

  @m_textureUuid.SET
  def _setM_textureUuid(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Attachment::m_textureUuid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_textureUuid', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Attachment::m_textureUuid
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10Attachment13m_textureUuid',
        self._valueOf(value),
    )

  @m_point.SET
  def _setM_point(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::Attachment::m_point'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'm_point', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::Attachment::m_point
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10Attachment7m_point', value.value,
    )

  @m_face.SET
  def _setM_face(
      self,
      value: Qt3DRender.QAbstractTexture.CubeMapFace,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::Render::Attachment::m_face'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.CubeMapFace):
      raise TypeException(
          'm_face', value, Qt3DRender.QAbstractTexture.CubeMapFace)
    #  writes the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::Render::Attachment::m_face
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10Attachment6m_face', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Attachment:
    """
    Gives a new Qt3DRender::Render::Attachment made by Qt's copy constructor:
    a C++ Qt3DRender::Render::Attachment of its own, which Python owns,
    holding what this one holds.
    """
    return Attachment(self)

  def __deepcopy__(self, memo: dict) -> Attachment:
    """As '__copy__': C++ copies a Qt3DRender::Render::Attachment whole."""
    return Attachment(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::Attachment::Attachment()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attachment.html#Attachment
    """
    #  Qt3DRender::Render::Attachment::Attachment()
    self._noteCreation(Attachment, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10AttachmentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Attachment) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::Attachment::Attachment(const
    Qt3DRender::Render::Attachment &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attachment.html#Attachment

    Parameters
    ----------

    other : Attachment
      Passed on as a value: Qt reads the C++ Qt3DRender::Render::Attachment,
      which stays Python's own.
    """
    #  Qt3DRender::Render::Attachment::Attachment(const
    #      Qt3DRender::Render::Attachment &other)
    self._noteCreation(Attachment, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10AttachmentC1ERKS1_',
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
