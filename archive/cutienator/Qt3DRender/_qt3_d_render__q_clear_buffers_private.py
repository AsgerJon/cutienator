"""
Qt3DRender::QClearBuffersPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qclearbuffers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QClearBuffersPrivate to be private: it declares the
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QClearBuffersPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QClearBuffersPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QClearBuffersPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QClearBuffersPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QClearBuffersPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QClearBuffersPrivate that Python can read are attributes, 5 in
  all: 'm_buffersType', 'm_clearColor', 'm_clearDepthValue',
  'm_clearStencilValue', 'm_buffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QClearBuffers *Qt3DRender::QClearBuffersPrivate::q_func()
    const': takes in Python what 'QClearBuffers
    *Qt3DRender::QClearBuffersPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QClearBuffersPrivate is created at the first use, not
    by 'Qt3DRender::QClearBuffersPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QClearBuffersPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QClearBuffersPrivate'

  #  A C++ Qt3DRender::QClearBuffersPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QClearBuffersPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QClearBuffersPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_buffersType = Field()
  m_clearColor = Field()
  m_clearDepthValue = Field()
  m_clearStencilValue = Field()
  m_buffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buffersType.GET
  def _getM_buffersType(self) -> Qt3DRender.QClearBuffers.BufferType:
    """
    Reads Qt's data member 'Qt3DRender::QClearBuffers::BufferType
    Qt3DRender::QClearBuffersPrivate::m_buffersType'.
    """
    #  reads the data member QClearBuffers::BufferType
    #      Qt3DRender::QClearBuffersPrivate::m_buffersType
    return Qt3DRender.QClearBuffers.BufferType(self.uglySide.call(
        'ritual_get_10Qt3DRender20QClearBuffersPrivate13m_buffersType',
    ))

  @m_clearColor.GET
  def _getM_clearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    Qt3DRender::QClearBuffersPrivate::m_clearColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QClearBuffersPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor
    #      Qt3DRender::QClearBuffersPrivate::m_clearColor
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QClearBuffersPrivate12m_clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_clearDepthValue.GET
  def _getM_clearDepthValue(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QClearBuffersPrivate::m_clearDepthValue'.
    """
    #  reads the data member float
    #      Qt3DRender::QClearBuffersPrivate::m_clearDepthValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender20QClearBuffersPrivate17m_clearDepthValue',
    )

  @m_clearStencilValue.GET
  def _getM_clearStencilValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QClearBuffersPrivate::m_clearStencilValue'.
    """
    #  reads the data member int
    #      Qt3DRender::QClearBuffersPrivate::m_clearStencilValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender20QClearBuffersPrivate19m_clearStencilValue',
    )

  @m_buffer.GET
  def _getM_buffer(self) -> Optional[Qt3DRender.QRenderTargetOutput]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTargetOutput *
    Qt3DRender::QClearBuffersPrivate::m_buffer'.
    """
    #  reads the data member QRenderTargetOutput *
    #      Qt3DRender::QClearBuffersPrivate::m_buffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender20QClearBuffersPrivate8m_buffer',
    )
    return Qt3DRender.QRenderTargetOutput._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buffersType.SET
  def _setM_buffersType(
      self,
      value: Qt3DRender.QClearBuffers.BufferType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QClearBuffers::BufferType
    Qt3DRender::QClearBuffersPrivate::m_buffersType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QClearBuffers.BufferType):
      raise TypeException(
          'm_buffersType', value, Qt3DRender.QClearBuffers.BufferType)
    #  writes the data member QClearBuffers::BufferType
    #      Qt3DRender::QClearBuffersPrivate::m_buffersType
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QClearBuffersPrivate13m_buffersType',
        value.value,
    )

  @m_clearColor.SET
  def _setM_clearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    Qt3DRender::QClearBuffersPrivate::m_clearColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_clearColor', value, QColor)
    #  writes the data member QColor
    #      Qt3DRender::QClearBuffersPrivate::m_clearColor
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QClearBuffersPrivate12m_clearColor',
        self._valueOf(value),
    )

  @m_clearDepthValue.SET
  def _setM_clearDepthValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QClearBuffersPrivate::m_clearDepthValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_clearDepthValue', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QClearBuffersPrivate::m_clearDepthValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QClearBuffersPrivate17m_clearDepthValue',
        value,
    )

  @m_clearStencilValue.SET
  def _setM_clearStencilValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QClearBuffersPrivate::m_clearStencilValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_clearStencilValue', value, int)
    #  writes the data member int
    #      Qt3DRender::QClearBuffersPrivate::m_clearStencilValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QClearBuffersPrivate19m_clearStencilValue',
        value,
    )

  @m_buffer.SET
  def _setM_buffer(self, value: Qt3DRender.QRenderTargetOutput) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTargetOutput *
    Qt3DRender::QClearBuffersPrivate::m_buffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderTargetOutput, NoneType)):
      raise TypeException(
          'm_buffer', value, Qt3DRender.QRenderTargetOutput, NoneType)
    #  writes the data member QRenderTargetOutput *
    #      Qt3DRender::QClearBuffersPrivate::m_buffer
    self.uglySide.call(
        'ritual_set_10Qt3DRender20QClearBuffersPrivate8m_buffer',
        self._addressOf(value),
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
    'Qt3DRender::QClearBuffersPrivate::QClearBuffersPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qclearbuffersprivate.html
    """
    #  Qt3DRender::QClearBuffersPrivate::QClearBuffersPrivate()
    self._noteCreation(QClearBuffersPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender20QClearBuffersPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QClearBuffers]:
    """
    Calls Qt's 'QClearBuffers *Qt3DRender::QClearBuffersPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qclearbuffersprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QClearBuffers]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QClearBuffers *Qt3DRender::QClearBuffersPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender20QClearBuffersPrivate6q_funcEv',
    )
    return Qt3DRender.QClearBuffers._cuteAt(address)
