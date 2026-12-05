"""
QQuickSpriteSequencePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickspritesequence_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickSpriteSequencePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQuickItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickSpriteSequence

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSpriteSequencePrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickSpriteSequencePrivate: a plain Python object
  standing in front of one C++ QQuickSpriteSequencePrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's
  QQuickSpriteSequencePrivate is built on Qt's QQuickItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSpriteSequencePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickSpriteSequencePrivate that Python can read are attributes, 11 in all:
  'm_sprites', 'm_spriteEngine', 'm_timestamp', 'm_curFrame',
  'm_pleaseReset', 'm_running', 'm_interpolate', 'm_goalState', 'm_curState',
  'm_curStateIdx', 'm_sheetSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickSpriteSequence *QQuickSpriteSequencePrivate::q_func()
    const': takes in Python what 'QQuickSpriteSequence
    *QQuickSpriteSequencePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickSpriteSequencePrivate is created at the first use, not by
    'QQuickSpriteSequencePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSpriteSequencePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSpriteSequencePrivate'

  #  A C++ QQuickSpriteSequencePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSpriteSequencePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickSpriteSequencePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sprites = Field()
  m_spriteEngine = Field()
  m_timestamp = Field()
  m_curFrame = Field()
  m_pleaseReset = Field()
  m_running = Field()
  m_interpolate = Field()
  m_goalState = Field()
  m_curState = Field()
  m_curStateIdx = Field()
  m_sheetSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sprites.GET
  def _getM_sprites(self) -> QList[QQuickSprite]:
    """
    Reads Qt's data member 'QList<QQuickSprite *>
    QQuickSpriteSequencePrivate::m_sprites' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickSpriteSequencePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickSprite *>
    #      QQuickSpriteSequencePrivate::m_sprites
    address = self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate9m_sprites',
    )
    from . import QQuickSprite
    return QList[QQuickSprite]._cuteInside(address, self)

  @m_spriteEngine.GET
  def _getM_spriteEngine(self) -> Optional[QQuickSpriteEngine]:
    """
    Reads Qt's data member 'QQuickSpriteEngine *
    QQuickSpriteSequencePrivate::m_spriteEngine'.
    """
    #  reads the data member QQuickSpriteEngine *
    #      QQuickSpriteSequencePrivate::m_spriteEngine
    address = self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate14m_spriteEngine',
    )
    from . import QQuickSpriteEngine
    return QQuickSpriteEngine._cuteAt(address)

  @m_timestamp.GET
  def _getM_timestamp(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QQuickSpriteSequencePrivate::m_timestamp' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickSpriteSequencePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QQuickSpriteSequencePrivate::m_timestamp
    address = self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate11m_timestamp',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_curFrame.GET
  def _getM_curFrame(self) -> int:
    """
    Reads Qt's data member 'int QQuickSpriteSequencePrivate::m_curFrame'.
    """
    #  reads the data member int QQuickSpriteSequencePrivate::m_curFrame
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate10m_curFrame',
    )

  @m_pleaseReset.GET
  def _getM_pleaseReset(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSpriteSequencePrivate::m_pleaseReset'.
    """
    #  reads the data member bool QQuickSpriteSequencePrivate::m_pleaseReset
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate13m_pleaseReset',
    )

  @m_running.GET
  def _getM_running(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSpriteSequencePrivate::m_running'.
    """
    #  reads the data member bool QQuickSpriteSequencePrivate::m_running
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate9m_running',
    )

  @m_interpolate.GET
  def _getM_interpolate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSpriteSequencePrivate::m_interpolate'.
    """
    #  reads the data member bool QQuickSpriteSequencePrivate::m_interpolate
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate13m_interpolate',
    )

  @m_goalState.GET
  def _getM_goalState(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickSpriteSequencePrivate::m_goalState'.
    """
    #  reads the data member QString QQuickSpriteSequencePrivate::m_goalState
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate11m_goalState',
    )

  @m_curState.GET
  def _getM_curState(self) -> str:
    """
    Reads Qt's data member 'QString QQuickSpriteSequencePrivate::m_curState'.
    """
    #  reads the data member QString QQuickSpriteSequencePrivate::m_curState
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate10m_curState',
    )

  @m_curStateIdx.GET
  def _getM_curStateIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickSpriteSequencePrivate::m_curStateIdx'.
    """
    #  reads the data member int QQuickSpriteSequencePrivate::m_curStateIdx
    return self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate13m_curStateIdx',
    )

  @m_sheetSize.GET
  def _getM_sheetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickSpriteSequencePrivate::m_sheetSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickSpriteSequencePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickSpriteSequencePrivate::m_sheetSize
    address = self.uglySide.call(
        'ritual_get_27QQuickSpriteSequencePrivate11m_sheetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sprites.SET
  def _setM_sprites(self, value: QList[QQuickSprite]) -> None:
    """
    Writes Qt's data member 'QList<QQuickSprite *>
    QQuickSpriteSequencePrivate::m_sprites'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickSprite
    if isinstance(value, (list, tuple)):
      value = QList[QQuickSprite](value)
    if not isinstance(value, QList[QQuickSprite]):
      raise TypeException('m_sprites', value, QList[QQuickSprite])
    #  writes the data member QList<QQuickSprite *>
    #      QQuickSpriteSequencePrivate::m_sprites
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate9m_sprites',
        self._valueOf(value),
    )

  @m_spriteEngine.SET
  def _setM_spriteEngine(self, value: QQuickSpriteEngine) -> None:
    """
    Writes Qt's data member 'QQuickSpriteEngine *
    QQuickSpriteSequencePrivate::m_spriteEngine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickSpriteEngine
    if not isinstance(value, (QQuickSpriteEngine, NoneType)):
      raise TypeException(
          'm_spriteEngine', value, QQuickSpriteEngine, NoneType)
    #  writes the data member QQuickSpriteEngine *
    #      QQuickSpriteSequencePrivate::m_spriteEngine
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate14m_spriteEngine',
        self._addressOf(value),
    )

  @m_timestamp.SET
  def _setM_timestamp(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QQuickSpriteSequencePrivate::m_timestamp'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_timestamp', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QQuickSpriteSequencePrivate::m_timestamp
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate11m_timestamp',
        self._valueOf(value),
    )

  @m_curFrame.SET
  def _setM_curFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickSpriteSequencePrivate::m_curFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_curFrame', value, int)
    #  writes the data member int QQuickSpriteSequencePrivate::m_curFrame
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate10m_curFrame', value,
    )

  @m_pleaseReset.SET
  def _setM_pleaseReset(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickSpriteSequencePrivate::m_pleaseReset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pleaseReset', value, bool)
    #  writes the data member bool QQuickSpriteSequencePrivate::m_pleaseReset
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate13m_pleaseReset', value,
    )

  @m_running.SET
  def _setM_running(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSpriteSequencePrivate::m_running'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_running', value, bool)
    #  writes the data member bool QQuickSpriteSequencePrivate::m_running
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate9m_running', value,
    )

  @m_interpolate.SET
  def _setM_interpolate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickSpriteSequencePrivate::m_interpolate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_interpolate', value, bool)
    #  writes the data member bool QQuickSpriteSequencePrivate::m_interpolate
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate13m_interpolate', value,
    )

  @m_goalState.SET
  def _setM_goalState(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickSpriteSequencePrivate::m_goalState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_goalState', value, str)
    #  writes the data member QString
    #      QQuickSpriteSequencePrivate::m_goalState
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate11m_goalState', value,
    )

  @m_curState.SET
  def _setM_curState(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickSpriteSequencePrivate::m_curState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_curState', value, str)
    #  writes the data member QString QQuickSpriteSequencePrivate::m_curState
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate10m_curState', value,
    )

  @m_curStateIdx.SET
  def _setM_curStateIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickSpriteSequencePrivate::m_curStateIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_curStateIdx', value, int)
    #  writes the data member int QQuickSpriteSequencePrivate::m_curStateIdx
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate13m_curStateIdx', value,
    )

  @m_sheetSize.SET
  def _setM_sheetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickSpriteSequencePrivate::m_sheetSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_sheetSize', value, QSize)
    #  writes the data member QSize QQuickSpriteSequencePrivate::m_sheetSize
    self.uglySide.call(
        'ritual_set_27QQuickSpriteSequencePrivate11m_sheetSize',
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
    'QQuickSpriteSequencePrivate::QQuickSpriteSequencePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspritesequenceprivate.html
    """
    #  QQuickSpriteSequencePrivate::QQuickSpriteSequencePrivate()
    self._noteCreation(QQuickSpriteSequencePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickSpriteSequencePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickSpriteSequence]:
    """
    Calls Qt's 'QQuickSpriteSequence *QQuickSpriteSequencePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspritesequenceprivate.html#q_func

    Returns
    -------

    Optional[QQuickSpriteSequence]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSpriteSequence *QQuickSpriteSequencePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickSpriteSequencePrivate6q_funcEv',
    )
    from . import QQuickSpriteSequence
    return QQuickSpriteSequence._cuteAt(address)
