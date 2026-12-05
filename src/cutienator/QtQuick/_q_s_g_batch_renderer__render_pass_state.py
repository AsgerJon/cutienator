"""
QSGBatchRenderer::RenderPassState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::RenderPassState to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class RenderPassState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::RenderPassState: a plain Python
  object standing in front of one C++ QSGBatchRenderer::RenderPassState.

  C++ hands a QSGBatchRenderer::RenderPassState around as a copy, so every
  C++ QSGBatchRenderer::RenderPassState behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::RenderPassState yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::RenderPassState that Python can read are attributes, 5 in
  all: 'viewport', 'clearColor', 'dsClear', 'viewportSet', 'scissorSet'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::RenderPassState::~RenderPassState()': the
    destructor: Python removes its C++ QSGBatchRenderer::RenderPassState by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::RenderPassState is created at the first use,
    not by 'QSGBatchRenderer::RenderPassState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::RenderPassState back gives a copy
    the ritual made for Python, in a new cute
    QSGBatchRenderer::RenderPassState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::RenderPassState'

  #  Qt's '~QSGBatchRenderer::RenderPassState()'. Naming it makes this a
  #  value class: Python owns every C++ QSGBatchRenderer::RenderPassState
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer15RenderPassStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::RenderPassState, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  viewport = Field()
  clearColor = Field()
  dsClear = Field()
  viewportSet = Field()
  scissorSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewport.GET
  def _getViewport(self) -> QRhiViewport:
    """
    Reads Qt's data member 'QRhiViewport
    QSGBatchRenderer::RenderPassState::viewport' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::RenderPassState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRhiViewport
    #      QSGBatchRenderer::RenderPassState::viewport
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer15RenderPassState8viewport',
    )
    from ..QtGui import QRhiViewport
    return QRhiViewport._cuteInside(address, self)

  @clearColor.GET
  def _getClearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QSGBatchRenderer::RenderPassState::clearColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::RenderPassState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor
    #      QSGBatchRenderer::RenderPassState::clearColor
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer15RenderPassState10clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @dsClear.GET
  def _getDsClear(self) -> QRhiDepthStencilClearValue:
    """
    Reads Qt's data member 'QRhiDepthStencilClearValue
    QSGBatchRenderer::RenderPassState::dsClear' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::RenderPassState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRhiDepthStencilClearValue
    #      QSGBatchRenderer::RenderPassState::dsClear
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer15RenderPassState7dsClear',
    )
    from ..QtGui import QRhiDepthStencilClearValue
    return QRhiDepthStencilClearValue._cuteInside(address, self)

  @viewportSet.GET
  def _getViewportSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::RenderPassState::viewportSet'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::RenderPassState::viewportSet
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer15RenderPassState11viewportSet',
    )

  @scissorSet.GET
  def _getScissorSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::RenderPassState::scissorSet'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::RenderPassState::scissorSet
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer15RenderPassState10scissorSet',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewport.SET
  def _setViewport(self, value: QRhiViewport) -> None:
    """
    Writes Qt's data member 'QRhiViewport
    QSGBatchRenderer::RenderPassState::viewport'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiViewport
    if not isinstance(value, QRhiViewport):
      raise TypeException('viewport', value, QRhiViewport)
    #  writes the data member QRhiViewport
    #      QSGBatchRenderer::RenderPassState::viewport
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer15RenderPassState8viewport',
        self._valueOf(value),
    )

  @clearColor.SET
  def _setClearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QSGBatchRenderer::RenderPassState::clearColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('clearColor', value, QColor)
    #  writes the data member QColor
    #      QSGBatchRenderer::RenderPassState::clearColor
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer15RenderPassState10clearColor',
        self._valueOf(value),
    )

  @dsClear.SET
  def _setDsClear(self, value: QRhiDepthStencilClearValue) -> None:
    """
    Writes Qt's data member 'QRhiDepthStencilClearValue
    QSGBatchRenderer::RenderPassState::dsClear'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiDepthStencilClearValue
    if not isinstance(value, QRhiDepthStencilClearValue):
      raise TypeException('dsClear', value, QRhiDepthStencilClearValue)
    #  writes the data member QRhiDepthStencilClearValue
    #      QSGBatchRenderer::RenderPassState::dsClear
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer15RenderPassState7dsClear',
        self._valueOf(value),
    )

  @viewportSet.SET
  def _setViewportSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::RenderPassState::viewportSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('viewportSet', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::RenderPassState::viewportSet
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer15RenderPassState11viewportSet', value,
    )

  @scissorSet.SET
  def _setScissorSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::RenderPassState::scissorSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scissorSet', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::RenderPassState::scissorSet
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer15RenderPassState10scissorSet', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RenderPassState:
    """
    Gives a new QSGBatchRenderer::RenderPassState made by Qt's copy
    constructor: a C++ QSGBatchRenderer::RenderPassState of its own, which
    Python owns, holding what this one holds.
    """
    return RenderPassState(self)

  def __deepcopy__(self, memo: dict) -> RenderPassState:
    """As '__copy__': C++ copies a QSGBatchRenderer::RenderPassState whole."""
    return RenderPassState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::RenderPassState::RenderPassState()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderpassstate.html
    """
    #  QSGBatchRenderer::RenderPassState::RenderPassState()
    self._noteCreation(RenderPassState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer15RenderPassStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RenderPassState) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::RenderPassState::RenderPassState(const
    QSGBatchRenderer::RenderPassState &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-renderpassstate.html

    Parameters
    ----------

    other : RenderPassState
      Passed on as a value: Qt reads the C++
      QSGBatchRenderer::RenderPassState, which stays Python's own.
    """
    #  QSGBatchRenderer::RenderPassState::RenderPassState(const
    #      QSGBatchRenderer::RenderPassState &other)
    self._noteCreation(RenderPassState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer15RenderPassStateC1ERKS0_',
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
