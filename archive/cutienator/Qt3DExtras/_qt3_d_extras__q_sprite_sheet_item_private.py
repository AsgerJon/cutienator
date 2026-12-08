"""
Qt3DExtras::QSpriteSheetItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qspritesheetitem_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QSpriteSheetItemPrivate to be private: it declares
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
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSpriteSheetItemPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DExtras::QSpriteSheetItemPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QSpriteSheetItemPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DExtras::QSpriteSheetItemPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QSpriteSheetItemPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QSpriteSheetItemPrivate that Python can read are attributes, 4
  in all: 'm_x', 'm_y', 'm_width', 'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSpriteSheetItem
    *Qt3DExtras::QSpriteSheetItemPrivate::q_func() const': takes in Python
    what 'QSpriteSheetItem *Qt3DExtras::QSpriteSheetItemPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QSpriteSheetItemPrivate is created at the first use,
    not by 'Qt3DExtras::QSpriteSheetItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QSpriteSheetItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QSpriteSheetItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QSpriteSheetItemPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_x = Field()
  m_y = Field()
  m_width = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_x.GET
  def _getM_x(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QSpriteSheetItemPrivate::m_x'.
    """
    #  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_x
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate3m_x',
    )

  @m_y.GET
  def _getM_y(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QSpriteSheetItemPrivate::m_y'.
    """
    #  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_y
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate3m_y',
    )

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DExtras::QSpriteSheetItemPrivate::m_width'.
    """
    #  reads the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_width
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate7m_width',
    )

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DExtras::QSpriteSheetItemPrivate::m_height'.
    """
    #  reads the data member int
    #      Qt3DExtras::QSpriteSheetItemPrivate::m_height
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras23QSpriteSheetItemPrivate8m_height',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_x.SET
  def _setM_x(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::QSpriteSheetItemPrivate::m_x'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_x', value, int)
    #  writes the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_x
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate3m_x', value,
    )

  @m_y.SET
  def _setM_y(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::QSpriteSheetItemPrivate::m_y'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_y', value, int)
    #  writes the data member int Qt3DExtras::QSpriteSheetItemPrivate::m_y
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate3m_y', value,
    )

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QSpriteSheetItemPrivate::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int
    #      Qt3DExtras::QSpriteSheetItemPrivate::m_width
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate7m_width', value,
    )

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QSpriteSheetItemPrivate::m_height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int
    #      Qt3DExtras::QSpriteSheetItemPrivate::m_height
    self.uglySide.call(
        'ritual_set_10Qt3DExtras23QSpriteSheetItemPrivate8m_height', value,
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
    'Qt3DExtras::QSpriteSheetItemPrivate::QSpriteSheetItemPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetitemprivate.html
    """
    #  Qt3DExtras::QSpriteSheetItemPrivate::QSpriteSheetItemPrivate()
    self._noteCreation(QSpriteSheetItemPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras23QSpriteSheetItemPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.QSpriteSheetItem]:
    """
    Calls Qt's 'QSpriteSheetItem
    *Qt3DExtras::QSpriteSheetItemPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetitemprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QSpriteSheetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpriteSheetItem *Qt3DExtras::QSpriteSheetItemPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras23QSpriteSheetItemPrivate6q_funcEv',
    )
    return Qt3DExtras.QSpriteSheetItem._cuteAt(address)
