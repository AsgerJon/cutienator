"""
Qt3DRender::QRenderTargetOutputData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendertargetoutput_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderTargetOutputData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class QRenderTargetOutputData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QRenderTargetOutputData: a plain Python
  object standing in front of one C++ Qt3DRender::QRenderTargetOutputData.

  C++ hands a Qt3DRender::QRenderTargetOutputData around as a copy, so every
  C++ Qt3DRender::QRenderTargetOutputData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QRenderTargetOutputData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderTargetOutputData that Python can read are attributes, 5
  in all: 'textureId', 'attachmentPoint', 'mipLevel', 'layer', 'face'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QRenderTargetOutputData::~QRenderTargetOutputData()':
    the destructor: Python removes its C++
    Qt3DRender::QRenderTargetOutputData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderTargetOutputData is created at the first use,
    not by 'Qt3DRender::QRenderTargetOutputData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QRenderTargetOutputData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::QRenderTargetOutputData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderTargetOutputData'

  #  Qt's '~Qt3DRender::QRenderTargetOutputData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QRenderTargetOutputData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender23QRenderTargetOutputDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderTargetOutputData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  textureId = Field()
  attachmentPoint = Field()
  mipLevel = Field()
  layer = Field()
  face = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureId.GET
  def _getTextureId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QRenderTargetOutputData::textureId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QRenderTargetOutputData. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QRenderTargetOutputData::textureId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QRenderTargetOutputData9textureId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @attachmentPoint.GET
  def _getAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QRenderTargetOutputData::attachmentPoint'.
    """
    #  reads the data member QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QRenderTargetOutputData::attachmentPoint
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender23QRenderTargetOutputData15attachmentPoint',
    ))

  @mipLevel.GET
  def _getMipLevel(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderTargetOutputData::mipLevel'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderTargetOutputData::mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QRenderTargetOutputData8mipLevel',
    )

  @layer.GET
  def _getLayer(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QRenderTargetOutputData::layer'.
    """
    #  reads the data member int Qt3DRender::QRenderTargetOutputData::layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QRenderTargetOutputData5layer',
    )

  @face.GET
  def _getFace(self) -> Qt3DRender.QAbstractTexture.CubeMapFace:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QRenderTargetOutputData::face'.
    """
    #  reads the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QRenderTargetOutputData::face
    return Qt3DRender.QAbstractTexture.CubeMapFace(self.uglySide.call(
        'ritual_get_10Qt3DRender23QRenderTargetOutputData4face',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureId.SET
  def _setTextureId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QRenderTargetOutputData::textureId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('textureId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QRenderTargetOutputData::textureId
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QRenderTargetOutputData9textureId',
        self._valueOf(value),
    )

  @attachmentPoint.SET
  def _setAttachmentPoint(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QRenderTargetOutputData::attachmentPoint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'attachmentPoint', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QRenderTargetOutputData::attachmentPoint
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QRenderTargetOutputData15attachmentPoint',
        value.value,
    )

  @mipLevel.SET
  def _setMipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderTargetOutputData::mipLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipLevel', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderTargetOutputData::mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QRenderTargetOutputData8mipLevel', value,
    )

  @layer.SET
  def _setLayer(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QRenderTargetOutputData::layer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('layer', value, int)
    #  writes the data member int Qt3DRender::QRenderTargetOutputData::layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QRenderTargetOutputData5layer', value,
    )

  @face.SET
  def _setFace(self, value: Qt3DRender.QAbstractTexture.CubeMapFace) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QRenderTargetOutputData::face'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.CubeMapFace):
      raise TypeException(
          'face', value, Qt3DRender.QAbstractTexture.CubeMapFace)
    #  writes the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QRenderTargetOutputData::face
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QRenderTargetOutputData4face', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRenderTargetOutputData:
    """
    Gives a new Qt3DRender::QRenderTargetOutputData made by Qt's copy
    constructor: a C++ Qt3DRender::QRenderTargetOutputData of its own, which
    Python owns, holding what this one holds.
    """
    return QRenderTargetOutputData(self)

  def __deepcopy__(self, memo: dict) -> QRenderTargetOutputData:
    """As '__copy__': C++ copies a Qt3DRender::QRenderTargetOutputData whole."""
    return QRenderTargetOutputData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderTargetOutputData::QRenderTargetOutputData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendertargetoutputdata.html
    """
    #  Qt3DRender::QRenderTargetOutputData::QRenderTargetOutputData()
    self._noteCreation(QRenderTargetOutputData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender23QRenderTargetOutputDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRenderTargetOutputData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderTargetOutputData::QRenderTargetOutputData(const
    Qt3DRender::QRenderTargetOutputData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendertargetoutputdata.html

    Parameters
    ----------

    other : QRenderTargetOutputData
      Passed on as a value: Qt reads the C++
      Qt3DRender::QRenderTargetOutputData, which stays Python's own.
    """
    #  Qt3DRender::QRenderTargetOutputData::QRenderTargetOutputData(const
    #      Qt3DRender::QRenderTargetOutputData &other)
    self._noteCreation(QRenderTargetOutputData, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender23QRenderTargetOutputDataC1ERKS0_',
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
