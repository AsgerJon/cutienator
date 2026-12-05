"""
QQuickAnimatedSpritePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimatedsprite_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickAnimatedSpritePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickAnimatedSprite, QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnimatedSpritePrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickAnimatedSpritePrivate: a plain Python object
  standing in front of one C++ QQuickAnimatedSpritePrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's
  QQuickAnimatedSpritePrivate is built on Qt's QQuickItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAnimatedSpritePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickAnimatedSpritePrivate that Python can read are attributes, 13 in all:
  'm_sprite', 'm_spriteEngine', 'm_timestamp', 'm_curFrame', 'm_pleaseReset',
  'm_running', 'm_paused', 'm_interpolate', 'm_sheetSize', 'm_loops',
  'm_curLoop', 'm_pauseOffset', 'm_finishBehavior'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAnimatedSprite *QQuickAnimatedSpritePrivate::q_func()
    const': takes in Python what 'QQuickAnimatedSprite
    *QQuickAnimatedSpritePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickAnimatedSpritePrivate is created at the first use, not by
    'QQuickAnimatedSpritePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnimatedSpritePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnimatedSpritePrivate'

  #  A C++ QQuickAnimatedSpritePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnimatedSpritePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnimatedSpritePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sprite = Field()
  m_spriteEngine = Field()
  m_timestamp = Field()
  m_curFrame = Field()
  m_pleaseReset = Field()
  m_running = Field()
  m_paused = Field()
  m_interpolate = Field()
  m_sheetSize = Field()
  m_loops = Field()
  m_curLoop = Field()
  m_pauseOffset = Field()
  m_finishBehavior = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sprite.GET
  def _getM_sprite(self) -> Optional[QQuickSprite]:
    """
    Reads Qt's data member 'QQuickSprite *
    QQuickAnimatedSpritePrivate::m_sprite'.
    """
    #  reads the data member QQuickSprite *
    #      QQuickAnimatedSpritePrivate::m_sprite
    address = self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate8m_sprite',
    )
    from . import QQuickSprite
    return QQuickSprite._cuteAt(address)

  @m_spriteEngine.GET
  def _getM_spriteEngine(self) -> Optional[QQuickSpriteEngine]:
    """
    Reads Qt's data member 'QQuickSpriteEngine *
    QQuickAnimatedSpritePrivate::m_spriteEngine'.
    """
    #  reads the data member QQuickSpriteEngine *
    #      QQuickAnimatedSpritePrivate::m_spriteEngine
    address = self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate14m_spriteEngine',
    )
    from . import QQuickSpriteEngine
    return QQuickSpriteEngine._cuteAt(address)

  @m_timestamp.GET
  def _getM_timestamp(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QQuickAnimatedSpritePrivate::m_timestamp' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickAnimatedSpritePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QQuickAnimatedSpritePrivate::m_timestamp
    address = self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate11m_timestamp',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_curFrame.GET
  def _getM_curFrame(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedSpritePrivate::m_curFrame'.
    """
    #  reads the data member int QQuickAnimatedSpritePrivate::m_curFrame
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate10m_curFrame',
    )

  @m_pleaseReset.GET
  def _getM_pleaseReset(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedSpritePrivate::m_pleaseReset'.
    """
    #  reads the data member bool QQuickAnimatedSpritePrivate::m_pleaseReset
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate13m_pleaseReset',
    )

  @m_running.GET
  def _getM_running(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedSpritePrivate::m_running'.
    """
    #  reads the data member bool QQuickAnimatedSpritePrivate::m_running
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate9m_running',
    )

  @m_paused.GET
  def _getM_paused(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedSpritePrivate::m_paused'.
    """
    #  reads the data member bool QQuickAnimatedSpritePrivate::m_paused
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate8m_paused',
    )

  @m_interpolate.GET
  def _getM_interpolate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedSpritePrivate::m_interpolate'.
    """
    #  reads the data member bool QQuickAnimatedSpritePrivate::m_interpolate
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate13m_interpolate',
    )

  @m_sheetSize.GET
  def _getM_sheetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickAnimatedSpritePrivate::m_sheetSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickAnimatedSpritePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickAnimatedSpritePrivate::m_sheetSize
    address = self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate11m_sheetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_loops.GET
  def _getM_loops(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedSpritePrivate::m_loops'.
    """
    #  reads the data member int QQuickAnimatedSpritePrivate::m_loops
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate7m_loops',
    )

  @m_curLoop.GET
  def _getM_curLoop(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedSpritePrivate::m_curLoop'.
    """
    #  reads the data member int QQuickAnimatedSpritePrivate::m_curLoop
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate9m_curLoop',
    )

  @m_pauseOffset.GET
  def _getM_pauseOffset(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedSpritePrivate::m_pauseOffset'.
    """
    #  reads the data member int QQuickAnimatedSpritePrivate::m_pauseOffset
    return self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate13m_pauseOffset',
    )

  @m_finishBehavior.GET
  def _getM_finishBehavior(self) -> QQuickAnimatedSprite.FinishBehavior:
    """
    Reads Qt's data member 'QQuickAnimatedSprite::FinishBehavior
    QQuickAnimatedSpritePrivate::m_finishBehavior'.
    """
    #  reads the data member QQuickAnimatedSprite::FinishBehavior
    #      QQuickAnimatedSpritePrivate::m_finishBehavior
    return QQuickAnimatedSprite.FinishBehavior(self.uglySide.call(
        'ritual_get_27QQuickAnimatedSpritePrivate16m_finishBehavior',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sprite.SET
  def _setM_sprite(self, value: QQuickSprite) -> None:
    """
    Writes Qt's data member 'QQuickSprite *
    QQuickAnimatedSpritePrivate::m_sprite'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickSprite
    if not isinstance(value, (QQuickSprite, NoneType)):
      raise TypeException('m_sprite', value, QQuickSprite, NoneType)
    #  writes the data member QQuickSprite *
    #      QQuickAnimatedSpritePrivate::m_sprite
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate8m_sprite',
        self._addressOf(value),
    )

  @m_spriteEngine.SET
  def _setM_spriteEngine(self, value: QQuickSpriteEngine) -> None:
    """
    Writes Qt's data member 'QQuickSpriteEngine *
    QQuickAnimatedSpritePrivate::m_spriteEngine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickSpriteEngine
    if not isinstance(value, (QQuickSpriteEngine, NoneType)):
      raise TypeException(
          'm_spriteEngine', value, QQuickSpriteEngine, NoneType)
    #  writes the data member QQuickSpriteEngine *
    #      QQuickAnimatedSpritePrivate::m_spriteEngine
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate14m_spriteEngine',
        self._addressOf(value),
    )

  @m_timestamp.SET
  def _setM_timestamp(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QQuickAnimatedSpritePrivate::m_timestamp'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_timestamp', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QQuickAnimatedSpritePrivate::m_timestamp
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate11m_timestamp',
        self._valueOf(value),
    )

  @m_curFrame.SET
  def _setM_curFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatedSpritePrivate::m_curFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_curFrame', value, int)
    #  writes the data member int QQuickAnimatedSpritePrivate::m_curFrame
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate10m_curFrame', value,
    )

  @m_pleaseReset.SET
  def _setM_pleaseReset(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAnimatedSpritePrivate::m_pleaseReset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pleaseReset', value, bool)
    #  writes the data member bool QQuickAnimatedSpritePrivate::m_pleaseReset
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate13m_pleaseReset', value,
    )

  @m_running.SET
  def _setM_running(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAnimatedSpritePrivate::m_running'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_running', value, bool)
    #  writes the data member bool QQuickAnimatedSpritePrivate::m_running
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate9m_running', value,
    )

  @m_paused.SET
  def _setM_paused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAnimatedSpritePrivate::m_paused'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_paused', value, bool)
    #  writes the data member bool QQuickAnimatedSpritePrivate::m_paused
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate8m_paused', value,
    )

  @m_interpolate.SET
  def _setM_interpolate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAnimatedSpritePrivate::m_interpolate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_interpolate', value, bool)
    #  writes the data member bool QQuickAnimatedSpritePrivate::m_interpolate
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate13m_interpolate', value,
    )

  @m_sheetSize.SET
  def _setM_sheetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickAnimatedSpritePrivate::m_sheetSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_sheetSize', value, QSize)
    #  writes the data member QSize QQuickAnimatedSpritePrivate::m_sheetSize
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate11m_sheetSize',
        self._valueOf(value),
    )

  @m_loops.SET
  def _setM_loops(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatedSpritePrivate::m_loops'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loops', value, int)
    #  writes the data member int QQuickAnimatedSpritePrivate::m_loops
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate7m_loops', value,
    )

  @m_curLoop.SET
  def _setM_curLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatedSpritePrivate::m_curLoop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_curLoop', value, int)
    #  writes the data member int QQuickAnimatedSpritePrivate::m_curLoop
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate9m_curLoop', value,
    )

  @m_pauseOffset.SET
  def _setM_pauseOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatedSpritePrivate::m_pauseOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pauseOffset', value, int)
    #  writes the data member int QQuickAnimatedSpritePrivate::m_pauseOffset
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate13m_pauseOffset', value,
    )

  @m_finishBehavior.SET
  def _setM_finishBehavior(
      self,
      value: QQuickAnimatedSprite.FinishBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QQuickAnimatedSprite::FinishBehavior
    QQuickAnimatedSpritePrivate::m_finishBehavior'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnimatedSprite.FinishBehavior):
      raise TypeException(
          'm_finishBehavior', value, QQuickAnimatedSprite.FinishBehavior)
    #  writes the data member QQuickAnimatedSprite::FinishBehavior
    #      QQuickAnimatedSpritePrivate::m_finishBehavior
    self.uglySide.call(
        'ritual_set_27QQuickAnimatedSpritePrivate16m_finishBehavior',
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
    'QQuickAnimatedSpritePrivate::QQuickAnimatedSpritePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedspriteprivate.html
    """
    #  QQuickAnimatedSpritePrivate::QQuickAnimatedSpritePrivate()
    self._noteCreation(QQuickAnimatedSpritePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickAnimatedSpritePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickAnimatedSprite]:
    """
    Calls Qt's 'QQuickAnimatedSprite *QQuickAnimatedSpritePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedspriteprivate.html#q_func

    Returns
    -------

    Optional[QQuickAnimatedSprite]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnimatedSprite *QQuickAnimatedSpritePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickAnimatedSpritePrivate6q_funcEv',
    )
    return QQuickAnimatedSprite._cuteAt(address)
