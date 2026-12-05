"""
QOpenGL2PaintEngineState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglpaintengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGL2PaintEngineState to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtGui import QPainterState


class QOpenGL2PaintEngineState(QPainterState):
  """
  The cute side of Qt's QOpenGL2PaintEngineState: a plain Python object
  standing in front of one C++ QOpenGL2PaintEngineState.

  It is built on the cute 'QPainterState', as Qt's QOpenGL2PaintEngineState
  is built on Qt's QPainterState, and has everything that class has.

  C++ hands a QOpenGL2PaintEngineState around as a copy, so every C++
  QOpenGL2PaintEngineState behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QOpenGL2PaintEngineState yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGL2PaintEngineState that Python can read are attributes, 11 in all:
  'isNew', 'needsClipBufferClear', 'clipTestEnabled', 'canRestoreClip',
  'matrixChanged', 'compositionModeChanged', 'opacityChanged',
  'renderHintsChanged', 'clipChanged', 'currentClip', 'rectangleClip'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGL2PaintEngineState::~QOpenGL2PaintEngineState()': the
    destructor: Python removes its C++ QOpenGL2PaintEngineState by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGL2PaintEngineState is created at the first use, not by
    'QOpenGL2PaintEngineState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGL2PaintEngineState back gives a copy the ritual
    made for Python, in a new cute QOpenGL2PaintEngineState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGL2PaintEngineState'

  #  Qt's '~QOpenGL2PaintEngineState()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGL2PaintEngineState behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QOpenGL2PaintEngineStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGL2PaintEngineState, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  isNew = Field()
  needsClipBufferClear = Field()
  clipTestEnabled = Field()
  canRestoreClip = Field()
  matrixChanged = Field()
  compositionModeChanged = Field()
  opacityChanged = Field()
  renderHintsChanged = Field()
  clipChanged = Field()
  currentClip = Field()
  rectangleClip = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isNew.GET
  def _getIsNew(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::isNew'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::isNew
    return self.uglySide.call('ritual_get_24QOpenGL2PaintEngineState5isNew')

  @needsClipBufferClear.GET
  def _getNeedsClipBufferClear(self) -> int:
    """
    Reads Qt's data member 'uint
    QOpenGL2PaintEngineState::needsClipBufferClear'.
    """
    #  reads the data member uint
    #      QOpenGL2PaintEngineState::needsClipBufferClear
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState20needsClipBufferClear',
    )

  @clipTestEnabled.GET
  def _getClipTestEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::clipTestEnabled'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::clipTestEnabled
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState15clipTestEnabled',
    )

  @canRestoreClip.GET
  def _getCanRestoreClip(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::canRestoreClip'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::canRestoreClip
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState14canRestoreClip',
    )

  @matrixChanged.GET
  def _getMatrixChanged(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::matrixChanged'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::matrixChanged
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState13matrixChanged',
    )

  @compositionModeChanged.GET
  def _getCompositionModeChanged(self) -> int:
    """
    Reads Qt's data member 'uint
    QOpenGL2PaintEngineState::compositionModeChanged'.
    """
    #  reads the data member uint
    #      QOpenGL2PaintEngineState::compositionModeChanged
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState22compositionModeChanged',
    )

  @opacityChanged.GET
  def _getOpacityChanged(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::opacityChanged'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::opacityChanged
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState14opacityChanged',
    )

  @renderHintsChanged.GET
  def _getRenderHintsChanged(self) -> int:
    """
    Reads Qt's data member 'uint
    QOpenGL2PaintEngineState::renderHintsChanged'.
    """
    #  reads the data member uint
    #      QOpenGL2PaintEngineState::renderHintsChanged
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState18renderHintsChanged',
    )

  @clipChanged.GET
  def _getClipChanged(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::clipChanged'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::clipChanged
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState11clipChanged',
    )

  @currentClip.GET
  def _getCurrentClip(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineState::currentClip'.
    """
    #  reads the data member uint QOpenGL2PaintEngineState::currentClip
    return self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState11currentClip',
    )

  @rectangleClip.GET
  def _getRectangleClip(self) -> QRect:
    """
    Reads Qt's data member 'QRect QOpenGL2PaintEngineState::rectangleClip' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGL2PaintEngineState. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QOpenGL2PaintEngineState::rectangleClip
    address = self.uglySide.call(
        'ritual_get_24QOpenGL2PaintEngineState13rectangleClip',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isNew.SET
  def _setIsNew(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::isNew'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isNew', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::isNew
    self.uglySide.call('ritual_set_24QOpenGL2PaintEngineState5isNew', value)

  @needsClipBufferClear.SET
  def _setNeedsClipBufferClear(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QOpenGL2PaintEngineState::needsClipBufferClear'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needsClipBufferClear', value, int)
    #  writes the data member uint
    #      QOpenGL2PaintEngineState::needsClipBufferClear
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState20needsClipBufferClear', value,
    )

  @clipTestEnabled.SET
  def _setClipTestEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::clipTestEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clipTestEnabled', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::clipTestEnabled
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState15clipTestEnabled', value,
    )

  @canRestoreClip.SET
  def _setCanRestoreClip(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::canRestoreClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('canRestoreClip', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::canRestoreClip
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState14canRestoreClip', value,
    )

  @matrixChanged.SET
  def _setMatrixChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::matrixChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('matrixChanged', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::matrixChanged
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState13matrixChanged', value,
    )

  @compositionModeChanged.SET
  def _setCompositionModeChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QOpenGL2PaintEngineState::compositionModeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('compositionModeChanged', value, int)
    #  writes the data member uint
    #      QOpenGL2PaintEngineState::compositionModeChanged
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState22compositionModeChanged',
        value,
    )

  @opacityChanged.SET
  def _setOpacityChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::opacityChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('opacityChanged', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::opacityChanged
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState14opacityChanged', value,
    )

  @renderHintsChanged.SET
  def _setRenderHintsChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QOpenGL2PaintEngineState::renderHintsChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderHintsChanged', value, int)
    #  writes the data member uint
    #      QOpenGL2PaintEngineState::renderHintsChanged
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState18renderHintsChanged', value,
    )

  @clipChanged.SET
  def _setClipChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::clipChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clipChanged', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::clipChanged
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState11clipChanged', value,
    )

  @currentClip.SET
  def _setCurrentClip(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineState::currentClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentClip', value, int)
    #  writes the data member uint QOpenGL2PaintEngineState::currentClip
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState11currentClip', value,
    )

  @rectangleClip.SET
  def _setRectangleClip(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QOpenGL2PaintEngineState::rectangleClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rectangleClip', value, QRect)
    #  writes the data member QRect QOpenGL2PaintEngineState::rectangleClip
    self.uglySide.call(
        'ritual_set_24QOpenGL2PaintEngineState13rectangleClip',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGL2PaintEngineState:
    """
    Gives a new QOpenGL2PaintEngineState made by Qt's copy constructor: a C++
    QOpenGL2PaintEngineState of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGL2PaintEngineState(self)

  def __deepcopy__(self, memo: dict) -> QOpenGL2PaintEngineState:
    """As '__copy__': C++ copies a QOpenGL2PaintEngineState whole."""
    return QOpenGL2PaintEngineState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGL2PaintEngineState) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGL2PaintEngineState::QOpenGL2PaintEngineState(const
    QOpenGL2PaintEngineState &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintenginestate.html

    Parameters
    ----------

    other : QOpenGL2PaintEngineState
      Passed on as a value: Qt reads the C++ QOpenGL2PaintEngineState, which
      stays Python's own.
    """
    #  QOpenGL2PaintEngineState::QOpenGL2PaintEngineState(const
    #      QOpenGL2PaintEngineState &other)
    self._noteCreation(QOpenGL2PaintEngineState, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN24QOpenGL2PaintEngineStateC1ERKS_',
        self._valueOf(other),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGL2PaintEngineState::QOpenGL2PaintEngineState()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintenginestate.html
    """
    #  QOpenGL2PaintEngineState::QOpenGL2PaintEngineState()
    self._noteCreation(QOpenGL2PaintEngineState, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN24QOpenGL2PaintEngineStateC1Ev',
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
