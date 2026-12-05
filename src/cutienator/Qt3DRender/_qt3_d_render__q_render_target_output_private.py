"""
Qt3DRender::QRenderTargetOutputPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendertargetoutput_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderTargetOutputPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class QRenderTargetOutputPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderTargetOutputPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QRenderTargetOutputPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QRenderTargetOutputPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderTargetOutputPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderTargetOutputPrivate that Python can read are attributes,
  5 in all: 'm_texture', 'm_attachmentPoint', 'm_mipLevel', 'm_layer',
  'm_face'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRenderTargetOutput
    *Qt3DRender::QRenderTargetOutputPrivate::q_func() const': takes in Python
    what 'QRenderTargetOutput
    *Qt3DRender::QRenderTargetOutputPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderTargetOutputPrivate is created at the first
    use, not by 'Qt3DRender::QRenderTargetOutputPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderTargetOutputPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderTargetOutputPrivate'

  #  A C++ Qt3DRender::QRenderTargetOutputPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderTargetOutputPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderTargetOutputPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_texture = Field()
  m_attachmentPoint = Field()
  m_mipLevel = Field()
  m_layer = Field()
  m_face = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QRenderTargetOutputPrivate::m_texture'.
    """
    #  reads the data member QAbstractTexture *
    #      Qt3DRender::QRenderTargetOutputPrivate::m_texture
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderTargetOutputPrivate9m_texture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_attachmentPoint.GET
  def _getM_attachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QRenderTargetOutputPrivate::m_attachmentPoint'.
    """
    #  reads the data member QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QRenderTargetOutputPrivate::m_attachmentPoint
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderTargetOutputPrivate17m_attachmentP'
        'oint',
    ))

  @m_mipLevel.GET
  def _getM_mipLevel(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderTargetOutputPrivate::m_mipLevel'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderTargetOutputPrivate::m_mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderTargetOutputPrivate10m_mipLevel',
    )

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderTargetOutputPrivate::m_layer'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderTargetOutputPrivate::m_layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderTargetOutputPrivate7m_layer',
    )

  @m_face.GET
  def _getM_face(self) -> Qt3DRender.QAbstractTexture.CubeMapFace:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QRenderTargetOutputPrivate::m_face'.
    """
    #  reads the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QRenderTargetOutputPrivate::m_face
    return Qt3DRender.QAbstractTexture.CubeMapFace(self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderTargetOutputPrivate6m_face',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QRenderTargetOutputPrivate::m_texture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_texture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member QAbstractTexture *
    #      Qt3DRender::QRenderTargetOutputPrivate::m_texture
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderTargetOutputPrivate9m_texture',
        self._addressOf(value),
    )

  @m_attachmentPoint.SET
  def _setM_attachmentPoint(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QRenderTargetOutputPrivate::m_attachmentPoint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'm_attachmentPoint', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QRenderTargetOutputPrivate::m_attachmentPoint
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderTargetOutputPrivate17m_attachmentP'
        'oint',
        value.value,
    )

  @m_mipLevel.SET
  def _setM_mipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderTargetOutputPrivate::m_mipLevel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevel', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderTargetOutputPrivate::m_mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderTargetOutputPrivate10m_mipLevel',
        value,
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderTargetOutputPrivate::m_layer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderTargetOutputPrivate::m_layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderTargetOutputPrivate7m_layer', value,
    )

  @m_face.SET
  def _setM_face(
      self,
      value: Qt3DRender.QAbstractTexture.CubeMapFace,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QRenderTargetOutputPrivate::m_face'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.CubeMapFace):
      raise TypeException(
          'm_face', value, Qt3DRender.QAbstractTexture.CubeMapFace)
    #  writes the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QRenderTargetOutputPrivate::m_face
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderTargetOutputPrivate6m_face',
        value.value,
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
    'Qt3DRender::QRenderTargetOutputPrivate::QRenderTargetOutputPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendertargetoutputprivate.html
    """
    #  Qt3DRender::QRenderTargetOutputPrivate::QRenderTargetOutputPrivate()
    self._noteCreation(QRenderTargetOutputPrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender26QRenderTargetOutputPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QRenderTargetOutput]:
    """
    Calls Qt's 'QRenderTargetOutput
    *Qt3DRender::QRenderTargetOutputPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendertargetoutputprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderTargetOutput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderTargetOutput *Qt3DRender::QRenderTargetOutputPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender26QRenderTargetOutputPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderTargetOutput._cuteAt(address)
