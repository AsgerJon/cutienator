"""
Qt3DRender::Render::ClearBuffers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/clearbuffers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::ClearBuffers to be private: it declares the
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

  from ..QtGui import QColor, QVector4D

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ClearBuffers(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::ClearBuffers: a plain Python
  object standing in front of one C++ Qt3DRender::Render::ClearBuffers.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::ClearBuffers is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ClearBuffers that has a ritual
  and that Python can call so far, 8 names in all: 'type', 'clearDepthValue',
  'clearStencilValue', 'bufferId', 'clearColor', 'clearColorAsColor',
  'clearsAllColorBuffers', 'syncFromFrontEnd'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::ClearBuffers that Python can read are attributes, 6 in
  all: 'm_type', 'm_clearColorAsColor', 'm_clearColor', 'm_clearDepthValue',
  'm_clearStencilValue', 'm_colorBufferId'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ClearBuffers is created at the first use, not
    by 'Qt3DRender::Render::ClearBuffers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::ClearBuffers.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ClearBuffers'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ClearBuffers, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_clearColorAsColor = Field()
  m_clearColor = Field()
  m_clearDepthValue = Field()
  m_clearStencilValue = Field()
  m_colorBufferId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Qt3DRender.QClearBuffers.BufferType:
    """
    Reads Qt's data member 'Qt3DRender::QClearBuffers::BufferType
    Qt3DRender::Render::ClearBuffers::m_type'.
    """
    #  reads the data member QClearBuffers::BufferType
    #      Qt3DRender::Render::ClearBuffers::m_type
    return Qt3DRender.QClearBuffers.BufferType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12ClearBuffers6m_type',
    ))

  @m_clearColorAsColor.GET
  def _getM_clearColorAsColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    Qt3DRender::Render::ClearBuffers::m_clearColorAsColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::ClearBuffers. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      Qt3DRender::Render::ClearBuffers::m_clearColorAsColor
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12ClearBuffers19m_clearColorAsColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_clearColor.GET
  def _getM_clearColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    Qt3DRender::Render::ClearBuffers::m_clearColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::ClearBuffers. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector4D
    #      Qt3DRender::Render::ClearBuffers::m_clearColor
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12ClearBuffers12m_clearColor',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_clearDepthValue.GET
  def _getM_clearDepthValue(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::ClearBuffers::m_clearDepthValue'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::ClearBuffers::m_clearDepthValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12ClearBuffers17m_clearDepthValue',
    )

  @m_clearStencilValue.GET
  def _getM_clearStencilValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::ClearBuffers::m_clearStencilValue'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::ClearBuffers::m_clearStencilValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12ClearBuffers19m_clearStencilValue',
    )

  @m_colorBufferId.GET
  def _getM_colorBufferId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::ClearBuffers::m_colorBufferId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::ClearBuffers. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::ClearBuffers::m_colorBufferId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12ClearBuffers15m_colorBufferId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  def type(self) -> Qt3DRender.QClearBuffers.BufferType:
    """
    Calls Qt's 'QClearBuffers::BufferType
    Qt3DRender::Render::ClearBuffers::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html#type

    Returns
    -------

    Qt3DRender.QClearBuffers.BufferType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QClearBuffers.BufferType(number)' gives.
    """
    #  QClearBuffers::BufferType Qt3DRender::Render::ClearBuffers::type()
    #      const
    return Qt3DRender.QClearBuffers.BufferType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers4typeEv',
    ))

  def clearDepthValue(self) -> float:
    """
    Calls Qt's 'float Qt3DRender::Render::ClearBuffers::clearDepthValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html
    """
    #  float Qt3DRender::Render::ClearBuffers::clearDepthValue() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers15clearDepthValueEv',
    )

  def clearStencilValue(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::ClearBuffers::clearStencilValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html
    """
    #  int Qt3DRender::Render::ClearBuffers::clearStencilValue() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers17clearStencilValueEv',
    )

  def bufferId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::ClearBuffers::bufferId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html#bufferId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::ClearBuffers::bufferId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers8bufferIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def clearColor(self) -> QVector4D:
    """
    Calls Qt's 'QVector4D Qt3DRender::Render::ClearBuffers::clearColor()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html#clearColor

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  QVector4D Qt3DRender::Render::ClearBuffers::clearColor() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers10clearColorEv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def clearColorAsColor(self) -> QColor:
    """
    Calls Qt's 'QColor Qt3DRender::Render::ClearBuffers::clearColorAsColor()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor Qt3DRender::Render::ClearBuffers::clearColorAsColor() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers17clearColorAsColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def clearsAllColorBuffers(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::ClearBuffers::clearsAllColorBuffers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html
    """
    #  bool Qt3DRender::Render::ClearBuffers::clearsAllColorBuffers() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12ClearBuffers21clearsAllColorBuffers'
        'Ev',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Qt3DRender.QClearBuffers.BufferType) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QClearBuffers::BufferType
    Qt3DRender::Render::ClearBuffers::m_type'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QClearBuffers.BufferType):
      raise TypeException(
          'm_type', value, Qt3DRender.QClearBuffers.BufferType)
    #  writes the data member QClearBuffers::BufferType
    #      Qt3DRender::Render::ClearBuffers::m_type
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12ClearBuffers6m_type', value.value,
    )

  @m_clearColorAsColor.SET
  def _setM_clearColorAsColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    Qt3DRender::Render::ClearBuffers::m_clearColorAsColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_clearColorAsColor', value, QColor)
    #  writes the data member QColor
    #      Qt3DRender::Render::ClearBuffers::m_clearColorAsColor
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12ClearBuffers19m_clearColorAsColor',
        self._valueOf(value),
    )

  @m_clearColor.SET
  def _setM_clearColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    Qt3DRender::Render::ClearBuffers::m_clearColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_clearColor', value, QVector4D)
    #  writes the data member QVector4D
    #      Qt3DRender::Render::ClearBuffers::m_clearColor
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12ClearBuffers12m_clearColor',
        self._valueOf(value),
    )

  @m_clearDepthValue.SET
  def _setM_clearDepthValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::ClearBuffers::m_clearDepthValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_clearDepthValue', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::ClearBuffers::m_clearDepthValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12ClearBuffers17m_clearDepthValue',
        value,
    )

  @m_clearStencilValue.SET
  def _setM_clearStencilValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::ClearBuffers::m_clearStencilValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_clearStencilValue', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::ClearBuffers::m_clearStencilValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12ClearBuffers19m_clearStencilValue',
        value,
    )

  @m_colorBufferId.SET
  def _setM_colorBufferId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::ClearBuffers::m_colorBufferId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_colorBufferId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::ClearBuffers::m_colorBufferId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12ClearBuffers15m_colorBufferId',
        self._valueOf(value),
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
    'Qt3DRender::Render::ClearBuffers::ClearBuffers()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html#ClearBuffers
    """
    #  Qt3DRender::Render::ClearBuffers::ClearBuffers()
    self._noteCreation(ClearBuffers, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12ClearBuffersC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::ClearBuffers::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-clearbuffers.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::ClearBuffers::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render12ClearBuffers16syncFromFrontEndEPKN8Q'
        't3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render12ClearBuffers16syncFromFrontEnd'
          'EPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
