"""
QSGBatchRenderer::ClipState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::ClipState to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ClipState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::ClipState: a plain Python object
  standing in front of one C++ QSGBatchRenderer::ClipState.

  C++ hands a QSGBatchRenderer::ClipState around as a copy, so every C++
  QSGBatchRenderer::ClipState behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::ClipState that has a ritual and
  that Python can call so far, 1 name in all: 'reset'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::ClipState that Python can read are attributes, 4 in all:
  'clipList', 'type', 'scissor', 'stencilRef'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::ClipState::~ClipState()': the destructor: Python
    removes its C++ QSGBatchRenderer::ClipState by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::ClipState is created at the first use, not by
    'QSGBatchRenderer::ClipState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::ClipState back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::ClipState.
  """

  #  The enums Qt writes inside QSGBatchRenderer::ClipState, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ClipTypeBit(CuteFlags):
    """
    The flags enum 'QSGBatchRenderer::ClipState::ClipTypeBit' of Qt, with the
    3 names Qt gives in it. Qt names the type of its combinations
    'QSGBatchRenderer::ClipState::ClipType'.
    """

    NoClip = 0x0
    ScissorClip = 0x1
    StencilClip = 0x2

  ClipType = ClipTypeBit

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::ClipState'

  #  Qt's '~QSGBatchRenderer::ClipState()'. Naming it makes this a value
  #  class: Python owns every C++ QSGBatchRenderer::ClipState behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer9ClipStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::ClipState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  clipList = Field()
  type = Field()
  scissor = Field()
  stencilRef = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipList.GET
  def _getClipList(self) -> Optional[QSGClipNode]:
    """
    Reads Qt's data member 'const QSGClipNode *
    QSGBatchRenderer::ClipState::clipList'.
    """
    #  reads the data member const QSGClipNode *
    #      QSGBatchRenderer::ClipState::clipList
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ClipState8clipList',
    )
    from . import QSGClipNode
    return QSGClipNode._cuteAt(address)

  @type.GET
  def _getType(self) -> ClipType:
    """
    Reads Qt's data member 'QSGBatchRenderer::ClipState::ClipType
    QSGBatchRenderer::ClipState::type'.
    """
    #  reads the data member ClipType QSGBatchRenderer::ClipState::type
    return ClipState.ClipType(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ClipState4type',
    ))

  @scissor.GET
  def _getScissor(self) -> QRhiScissor:
    """
    Reads Qt's data member 'QRhiScissor QSGBatchRenderer::ClipState::scissor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGBatchRenderer::ClipState. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRhiScissor QSGBatchRenderer::ClipState::scissor
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ClipState7scissor',
    )
    from ..QtGui import QRhiScissor
    return QRhiScissor._cuteInside(address, self)

  @stencilRef.GET
  def _getStencilRef(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::ClipState::stencilRef'.
    """
    #  reads the data member int QSGBatchRenderer::ClipState::stencilRef
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ClipState10stencilRef',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipList.SET
  def _setClipList(self, value: QSGClipNode) -> None:
    """
    Writes Qt's data member 'const QSGClipNode *
    QSGBatchRenderer::ClipState::clipList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGClipNode
    if not isinstance(value, (QSGClipNode, NoneType)):
      raise TypeException('clipList', value, QSGClipNode, NoneType)
    #  writes the data member const QSGClipNode *
    #      QSGBatchRenderer::ClipState::clipList
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ClipState8clipList',
        self._addressOf(value),
    )

  @type.SET
  def _setType(self, value: ClipType) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::ClipState::ClipType
    QSGBatchRenderer::ClipState::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, ClipState.ClipType):
      raise TypeException('type', value, ClipState.ClipType)
    #  writes the data member ClipType QSGBatchRenderer::ClipState::type
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ClipState4type', value.value,
    )

  @scissor.SET
  def _setScissor(self, value: QRhiScissor) -> None:
    """
    Writes Qt's data member 'QRhiScissor
    QSGBatchRenderer::ClipState::scissor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiScissor
    if not isinstance(value, QRhiScissor):
      raise TypeException('scissor', value, QRhiScissor)
    #  writes the data member QRhiScissor
    #      QSGBatchRenderer::ClipState::scissor
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ClipState7scissor',
        self._valueOf(value),
    )

  @stencilRef.SET
  def _setStencilRef(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::ClipState::stencilRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stencilRef', value, int)
    #  writes the data member int QSGBatchRenderer::ClipState::stencilRef
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ClipState10stencilRef', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClipState:
    """
    Gives a new QSGBatchRenderer::ClipState made by Qt's copy constructor: a
    C++ QSGBatchRenderer::ClipState of its own, which Python owns, holding
    what this one holds.
    """
    return ClipState(self)

  def __deepcopy__(self, memo: dict) -> ClipState:
    """As '__copy__': C++ copies a QSGBatchRenderer::ClipState whole."""
    return ClipState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ClipState::ClipState()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-clipstate.html#ClipState
    """
    #  QSGBatchRenderer::ClipState::ClipState()
    self._noteCreation(ClipState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer9ClipStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ClipState) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ClipState::ClipState(const QSGBatchRenderer::ClipState
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-clipstate.html#ClipState

    Parameters
    ----------

    other : ClipState
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::ClipState,
      which stays Python's own.
    """
    #  QSGBatchRenderer::ClipState::ClipState(const
    #      QSGBatchRenderer::ClipState &other)
    self._noteCreation(ClipState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer9ClipStateC1ERKS0_',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::ClipState::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-clipstate.html#reset
    """
    #  void QSGBatchRenderer::ClipState::reset()
    self.uglySide.call('ritual_ZN16QSGBatchRenderer9ClipState5resetEv')
