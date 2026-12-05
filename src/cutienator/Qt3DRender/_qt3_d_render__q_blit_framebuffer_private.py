"""
Qt3DRender::QBlitFramebufferPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qblitframebuffer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QBlitFramebufferPrivate to be private: it declares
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBlitFramebufferPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QBlitFramebufferPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QBlitFramebufferPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QBlitFramebufferPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QBlitFramebufferPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QBlitFramebufferPrivate that Python can read are attributes, 7
  in all: 'm_source', 'm_destination', 'm_sourceRect', 'm_destinationRect',
  'm_sourceAttachmentPoint', 'm_destinationAttachmentPoint',
  'm_interpolationMethod'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBlitFramebuffer
    *Qt3DRender::QBlitFramebufferPrivate::q_func() const': takes in Python
    what 'QBlitFramebuffer *Qt3DRender::QBlitFramebufferPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QBlitFramebufferPrivate is created at the first use,
    not by 'Qt3DRender::QBlitFramebufferPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QBlitFramebufferPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QBlitFramebufferPrivate'

  #  A C++ Qt3DRender::QBlitFramebufferPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QBlitFramebufferPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QBlitFramebufferPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_destination = Field()
  m_sourceRect = Field()
  m_destinationRect = Field()
  m_sourceAttachmentPoint = Field()
  m_destinationAttachmentPoint = Field()
  m_interpolationMethod = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> Optional[Qt3DRender.QRenderTarget]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTarget *
    Qt3DRender::QBlitFramebufferPrivate::m_source'.
    """
    #  reads the data member QRenderTarget *
    #      Qt3DRender::QBlitFramebufferPrivate::m_source
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QBlitFramebufferPrivate8m_source',
    )
    return Qt3DRender.QRenderTarget._cuteAt(address)

  @m_destination.GET
  def _getM_destination(self) -> Optional[Qt3DRender.QRenderTarget]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTarget *
    Qt3DRender::QBlitFramebufferPrivate::m_destination'.
    """
    #  reads the data member QRenderTarget *
    #      Qt3DRender::QBlitFramebufferPrivate::m_destination
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QBlitFramebufferPrivate13m_destination',
    )
    return Qt3DRender.QRenderTarget._cuteAt(address)

  @m_sourceRect.GET
  def _getM_sourceRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    Qt3DRender::QBlitFramebufferPrivate::m_sourceRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QBlitFramebufferPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect
    #      Qt3DRender::QBlitFramebufferPrivate::m_sourceRect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QBlitFramebufferPrivate12m_sourceRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_destinationRect.GET
  def _getM_destinationRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    Qt3DRender::QBlitFramebufferPrivate::m_destinationRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QBlitFramebufferPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect
    #      Qt3DRender::QBlitFramebufferPrivate::m_destinationRect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QBlitFramebufferPrivate17m_destinationRec'
        't',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_sourceAttachmentPoint.GET
  def _getM_sourceAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QBlitFramebufferPrivate::m_sourceAttachmentPoint'.
    """
    #  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QBlitFramebufferPrivate::m_sourceAttachmentPoint
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender23QBlitFramebufferPrivate23m_sourceAttachme'
        'ntPoint',
    ))

  @m_destinationAttachmentPoint.GET
  def _getM_destinationAttachmentPoint(
      self,
  ) -> Qt3DRender.QRenderTargetOutput.AttachmentPoint:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QBlitFramebufferPrivate::m_destinationAttachmentPoint'.
    """
    #  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QBlitFramebufferPrivate::m_destinationAttachmentPoint
    return Qt3DRender.QRenderTargetOutput.AttachmentPoint(self.uglySide.call(
        'ritual_get_10Qt3DRender23QBlitFramebufferPrivate28m_destinationAtt'
        'achmentPoint',
    ))

  @m_interpolationMethod.GET
  def _getM_interpolationMethod(
      self,
  ) -> Qt3DRender.QBlitFramebuffer.InterpolationMethod:
    """
    Reads Qt's data member 'Qt3DRender::QBlitFramebuffer::InterpolationMethod
    Qt3DRender::QBlitFramebufferPrivate::m_interpolationMethod'.
    """
    #  reads the data member QBlitFramebuffer::InterpolationMethod
    #      Qt3DRender::QBlitFramebufferPrivate::m_interpolationMethod
    return Qt3DRender.QBlitFramebuffer.InterpolationMethod(
        self.uglySide.call(
            'ritual_get_10Qt3DRender23QBlitFramebufferPrivate21m_interpolat'
            'ionMethod',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: Qt3DRender.QRenderTarget) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTarget *
    Qt3DRender::QBlitFramebufferPrivate::m_source'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderTarget, NoneType)):
      raise TypeException(
          'm_source', value, Qt3DRender.QRenderTarget, NoneType)
    #  writes the data member QRenderTarget *
    #      Qt3DRender::QBlitFramebufferPrivate::m_source
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate8m_source',
        self._addressOf(value),
    )

  @m_destination.SET
  def _setM_destination(self, value: Qt3DRender.QRenderTarget) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTarget *
    Qt3DRender::QBlitFramebufferPrivate::m_destination'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderTarget, NoneType)):
      raise TypeException(
          'm_destination', value, Qt3DRender.QRenderTarget, NoneType)
    #  writes the data member QRenderTarget *
    #      Qt3DRender::QBlitFramebufferPrivate::m_destination
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate13m_destination',
        self._addressOf(value),
    )

  @m_sourceRect.SET
  def _setM_sourceRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    Qt3DRender::QBlitFramebufferPrivate::m_sourceRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_sourceRect', value, QRect)
    #  writes the data member QRect
    #      Qt3DRender::QBlitFramebufferPrivate::m_sourceRect
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate12m_sourceRect',
        self._valueOf(value),
    )

  @m_destinationRect.SET
  def _setM_destinationRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    Qt3DRender::QBlitFramebufferPrivate::m_destinationRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_destinationRect', value, QRect)
    #  writes the data member QRect
    #      Qt3DRender::QBlitFramebufferPrivate::m_destinationRect
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate17m_destinationRec'
        't',
        self._valueOf(value),
    )

  @m_sourceAttachmentPoint.SET
  def _setM_sourceAttachmentPoint(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QBlitFramebufferPrivate::m_sourceAttachmentPoint'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'm_sourceAttachmentPoint', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member
    #      Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QBlitFramebufferPrivate::m_sourceAttachmentPoint
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate23m_sourceAttachme'
        'ntPoint',
        value.value,
    )

  @m_destinationAttachmentPoint.SET
  def _setM_destinationAttachmentPoint(
      self,
      value: Qt3DRender.QRenderTargetOutput.AttachmentPoint,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput::AttachmentPoint
    Qt3DRender::QBlitFramebufferPrivate::m_destinationAttachmentPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderTargetOutput.AttachmentPoint):
      raise TypeException(
          'm_destinationAttachmentPoint', value, Qt3DRender.QRenderTargetOutput.AttachmentPoint)
    #  writes the data member
    #      Qt3DRender::QRenderTargetOutput::AttachmentPoint
    #      Qt3DRender::QBlitFramebufferPrivate::m_destinationAttachmentPoint
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate28m_destinationAtt'
        'achmentPoint',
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
    Qt3DRender::QBlitFramebufferPrivate::m_interpolationMethod'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlitFramebuffer.InterpolationMethod):
      raise TypeException(
          'm_interpolationMethod', value, Qt3DRender.QBlitFramebuffer.InterpolationMethod)
    #  writes the data member QBlitFramebuffer::InterpolationMethod
    #      Qt3DRender::QBlitFramebufferPrivate::m_interpolationMethod
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QBlitFramebufferPrivate21m_interpolationM'
        'ethod',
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
    'Qt3DRender::QBlitFramebufferPrivate::QBlitFramebufferPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qblitframebufferprivate.html
    """
    #  Qt3DRender::QBlitFramebufferPrivate::QBlitFramebufferPrivate()
    self._noteCreation(QBlitFramebufferPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender23QBlitFramebufferPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QBlitFramebuffer]:
    """
    Calls Qt's 'QBlitFramebuffer
    *Qt3DRender::QBlitFramebufferPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qblitframebufferprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QBlitFramebuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBlitFramebuffer *Qt3DRender::QBlitFramebufferPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender23QBlitFramebufferPrivate6q_funcEv',
    )
    return Qt3DRender.QBlitFramebuffer._cuteAt(address)
