"""
Qt3DRender::Render::BlitFramebuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/blitframebuffer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::BlitFramebuffer to be private: it declares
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

  from ..QtCore import QRect

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BlitFramebuffer(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::BlitFramebuffer: a plain Python
  object standing in front of one C++ Qt3DRender::Render::BlitFramebuffer.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::BlitFramebuffer is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::BlitFramebuffer that has a
  ritual and that Python can call so far, 8 names in all: 'syncFromFrontEnd',
  'sourceRenderTargetId', 'destinationRenderTargetId', 'sourceRect',
  'destinationRect', 'sourceAttachmentPoint', 'destinationAttachmentPoint',
  'interpolationMethod'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::Render::BlitFramebuffer
  that Python can read are attributes, 7 in all: 'm_sourceRenderTargetId',
  'm_destinationRenderTargetId', 'm_sourceRect', 'm_destinationRect',
  'm_sourceAttachmentPoint', 'm_destinationAttachmentPoint',
  'm_interpolationMethod'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::BlitFramebuffer is created at the first use,
    not by 'Qt3DRender::Render::BlitFramebuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::BlitFramebuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::BlitFramebuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::BlitFramebuffer, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sourceRenderTargetId = Field()
  m_destinationRenderTargetId = Field()
  m_sourceRect = Field()
  m_destinationRect = Field()
  m_sourceAttachmentPoint = Field()
  m_destinationAttachmentPoint = Field()
  m_interpolationMethod = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceRenderTargetId.GET
  def _getM_sourceRenderTargetId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::BlitFramebuffer::m_sourceRenderTargetId' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::BlitFramebuffer. It keeps this object
    alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::BlitFramebuffer::m_sourceRenderTargetId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15BlitFramebuffer22m_sourceRenderTar'
        'getId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_destinationRenderTargetId.GET
  def _getM_destinationRenderTargetId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::BlitFramebuffer::m_destinationRenderTargetId' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::BlitFramebuffer. It keeps
    this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::BlitFramebuffer::m_destinationRenderTargetId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15BlitFramebuffer27m_destinationRend'
        'erTargetId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_sourceRect.GET
  def _getM_sourceRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    Qt3DRender::Render::BlitFramebuffer::m_sourceRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::BlitFramebuffer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect
    #      Qt3DRender::Render::BlitFramebuffer::m_sourceRect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15BlitFramebuffer12m_sourceRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_destinationRect.GET
  def _getM_destinationRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    Qt3DRender::Render::BlitFramebuffer::m_destinationRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::BlitFramebuffer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect
    #      Qt3DRender::Render::BlitFramebuffer::m_destinationRect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15BlitFramebuffer17m_destinationRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_sourceAttachmentPoint.GET
  def _getM_sourceAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::BlitFramebuffer::m_sourceAttachmentPoint'.
    """
    #  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::BlitFramebuffer::m_sourceAttachmentPoint
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15BlitFramebuffer23m_sourceAttachmen'
        'tPoint',
    ))

  @m_destinationAttachmentPoint.GET
  def _getM_destinationAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::BlitFramebuffer::m_destinationAttachmentPoint'.
    """
    #  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::BlitFramebuffer::m_destinationAttachmentPoint
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15BlitFramebuffer28m_destinationAtta'
        'chmentPoint',
    ))

  @m_interpolationMethod.GET
  def _getM_interpolationMethod(
      self,
  ) -> Qt3DRender.QBlitFramebuffer.InterpolationMethod:
    """
    Reads Qt's data member 'Qt3DRender::QBlitFramebuffer::InterpolationMethod
    Qt3DRender::Render::BlitFramebuffer::m_interpolationMethod'.
    """
    #  reads the data member QBlitFramebuffer::InterpolationMethod
    #      Qt3DRender::Render::BlitFramebuffer::m_interpolationMethod
    return Qt3DRender.QBlitFramebuffer.InterpolationMethod(
        self.uglySide.call(
            'ritual_get_10Qt3DRender6Render15BlitFramebuffer21m_interpolati'
            'onMethod',
        ))

  def sourceRenderTargetId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::BlitFramebuffer::sourceRenderTargetId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DRender::Render::BlitFramebuffer::sourceRenderTargetId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer20sourceRenderTarget'
        'IdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def destinationRenderTargetId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::BlitFramebuffer::destinationRenderTargetId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DRender::Render::BlitFramebuffer::destinationRenderTargetId()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer25destinationRenderT'
        'argetIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def sourceRect(self) -> QRect:
    """
    Calls Qt's 'QRect Qt3DRender::Render::BlitFramebuffer::sourceRect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html#sourceRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect Qt3DRender::Render::BlitFramebuffer::sourceRect() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer10sourceRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def destinationRect(self) -> QRect:
    """
    Calls Qt's 'QRect Qt3DRender::Render::BlitFramebuffer::destinationRect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect Qt3DRender::Render::BlitFramebuffer::destinationRect() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer15destinationRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def sourceAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Calls Qt's 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::BlitFramebuffer::sourceAttachmentPoint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Returns
    -------

    Qt3DRender.QRenderTargetOutput.AttachmentPoint
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QRenderTargetOutput.AttachmentPoint(number)' gives.
    """
    #  Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::BlitFramebuffer::sourceAttachmentPoint() const
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer21sourceAttachmentPo'
        'intEv',
    ))

  def destinationAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Calls Qt's 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::BlitFramebuffer::destinationAttachmentPoint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Returns
    -------

    Qt3DRender.QRenderTargetOutput.AttachmentPoint
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QRenderTargetOutput.AttachmentPoint(number)' gives.
    """
    #  Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::BlitFramebuffer::destinationAttachmentPoint()
    #      const
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer26destinationAttachm'
        'entPointEv',
    ))

  def interpolationMethod(
      self,
  ) -> Qt3DRender.QBlitFramebuffer.InterpolationMethod:
    """
    Calls Qt's 'QBlitFramebuffer::InterpolationMethod
    Qt3DRender::Render::BlitFramebuffer::interpolationMethod() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Returns
    -------

    Qt3DRender.QBlitFramebuffer.InterpolationMethod
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QBlitFramebuffer.InterpolationMethod(number)' gives.
    """
    #  QBlitFramebuffer::InterpolationMethod
    #      Qt3DRender::Render::BlitFramebuffer::interpolationMethod() const
    return Qt3DRender.QBlitFramebuffer.InterpolationMethod(
        self.uglySide.call(
            'ritual_ZNK10Qt3DRender6Render15BlitFramebuffer19interpolationM'
            'ethodEv',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceRenderTargetId.SET
  def _setM_sourceRenderTargetId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::BlitFramebuffer::m_sourceRenderTargetId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_sourceRenderTargetId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::BlitFramebuffer::m_sourceRenderTargetId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer22m_sourceRenderTar'
        'getId',
        self._valueOf(value),
    )

  @m_destinationRenderTargetId.SET
  def _setM_destinationRenderTargetId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::BlitFramebuffer::m_destinationRenderTargetId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException(
          'm_destinationRenderTargetId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::BlitFramebuffer::m_destinationRenderTargetId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer27m_destinationRend'
        'erTargetId',
        self._valueOf(value),
    )

  @m_sourceRect.SET
  def _setM_sourceRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    Qt3DRender::Render::BlitFramebuffer::m_sourceRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_sourceRect', value, QRect)
    #  writes the data member QRect
    #      Qt3DRender::Render::BlitFramebuffer::m_sourceRect
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer12m_sourceRect',
        self._valueOf(value),
    )

  @m_destinationRect.SET
  def _setM_destinationRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    Qt3DRender::Render::BlitFramebuffer::m_destinationRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_destinationRect', value, QRect)
    #  writes the data member QRect
    #      Qt3DRender::Render::BlitFramebuffer::m_destinationRect
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer17m_destinationRect',
        self._valueOf(value),
    )

  @m_sourceAttachmentPoint.SET
  def _setM_sourceAttachmentPoint(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::BlitFramebuffer::m_sourceAttachmentPoint'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'm_sourceAttachmentPoint', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member
    #      Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::BlitFramebuffer::m_sourceAttachmentPoint
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer23m_sourceAttachmen'
        'tPoint',
        value.value,
    )

  @m_destinationAttachmentPoint.SET
  def _setM_destinationAttachmentPoint(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::Render::BlitFramebuffer::m_destinationAttachmentPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'm_destinationAttachmentPoint', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member
    #      Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::Render::BlitFramebuffer::m_destinationAttachmentPoint
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer28m_destinationAtta'
        'chmentPoint',
        value.value,
    )

  @m_interpolationMethod.SET
  def _setM_interpolationMethod(
      self,
      value: Qt3DRender.QBlitFramebuffer.InterpolationMethod,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QBlitFramebuffer::InterpolationMethod
    Qt3DRender::Render::BlitFramebuffer::m_interpolationMethod'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlitFramebuffer.InterpolationMethod):
      raise TypeException(
          'm_interpolationMethod', value, Qt3DRender.QBlitFramebuffer.InterpolationMethod)
    #  writes the data member QBlitFramebuffer::InterpolationMethod
    #      Qt3DRender::Render::BlitFramebuffer::m_interpolationMethod
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15BlitFramebuffer21m_interpolationMe'
        'thod',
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
    'Qt3DRender::Render::BlitFramebuffer::BlitFramebuffer()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html
    """
    #  Qt3DRender::Render::BlitFramebuffer::BlitFramebuffer()
    self._noteCreation(BlitFramebuffer, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render15BlitFramebufferC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::BlitFramebuffer::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-blitframebuffer.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::BlitFramebuffer::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render15BlitFramebuffer16syncFromFrontEndEPK'
        'N8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render15BlitFramebuffer16syncFromFront'
          'EndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
