"""
Qt3DExtras::QSpriteGridPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qspritegrid_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::QSpriteGridPrivate to be private: it declares the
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
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSpriteGridPrivate(Qt3DExtras.QAbstractSpriteSheetPrivate):
  """
  The cute side of Qt's Qt3DExtras::QSpriteGridPrivate: a plain Python object
  standing in front of one C++ Qt3DExtras::QSpriteGridPrivate.

  It is built on the cute 'Qt3DExtras::QAbstractSpriteSheetPrivate', as Qt's
  Qt3DExtras::QSpriteGridPrivate is built on Qt's
  Qt3DExtras::QAbstractSpriteSheetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QSpriteGridPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'maxIndex', 'updateSizes',
  'updateTransform', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DExtras::QSpriteGridPrivate that
  Python can read are attributes, 3 in all: 'm_numColumns', 'm_numRows',
  'm_cellSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSpriteGrid *Qt3DExtras::QSpriteGridPrivate::q_func() const':
    takes in Python what 'QSpriteGrid
    *Qt3DExtras::QSpriteGridPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QSpriteGridPrivate is created at the first use, not
    by 'Qt3DExtras::QSpriteGridPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QSpriteGridPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QSpriteGridPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QSpriteGridPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_numColumns = Field()
  m_numRows = Field()
  m_cellSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_numColumns.GET
  def _getM_numColumns(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DExtras::QSpriteGridPrivate::m_numColumns'.
    """
    #  reads the data member int Qt3DExtras::QSpriteGridPrivate::m_numColumns
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras18QSpriteGridPrivate12m_numColumns',
    )

  @m_numRows.GET
  def _getM_numRows(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QSpriteGridPrivate::m_numRows'.
    """
    #  reads the data member int Qt3DExtras::QSpriteGridPrivate::m_numRows
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras18QSpriteGridPrivate9m_numRows',
    )

  @m_cellSize.GET
  def _getM_cellSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF
    Qt3DExtras::QSpriteGridPrivate::m_cellSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QSpriteGridPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF
    #      Qt3DExtras::QSpriteGridPrivate::m_cellSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras18QSpriteGridPrivate10m_cellSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  def maxIndex(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QSpriteGridPrivate::maxIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritegridprivate.html#maxIndex
    """
    #  int Qt3DExtras::QSpriteGridPrivate::maxIndex() const
    ritual = 'ritual_ZNK10Qt3DExtras18QSpriteGridPrivate8maxIndexEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10Qt3DExtras18QSpriteGridPrivate8maxIndexEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_numColumns.SET
  def _setM_numColumns(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QSpriteGridPrivate::m_numColumns'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numColumns', value, int)
    #  writes the data member int
    #      Qt3DExtras::QSpriteGridPrivate::m_numColumns
    self.uglySide.call(
        'ritual_set_10Qt3DExtras18QSpriteGridPrivate12m_numColumns', value,
    )

  @m_numRows.SET
  def _setM_numRows(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::QSpriteGridPrivate::m_numRows'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numRows', value, int)
    #  writes the data member int Qt3DExtras::QSpriteGridPrivate::m_numRows
    self.uglySide.call(
        'ritual_set_10Qt3DExtras18QSpriteGridPrivate9m_numRows', value,
    )

  @m_cellSize.SET
  def _setM_cellSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    Qt3DExtras::QSpriteGridPrivate::m_cellSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_cellSize', value, QSizeF)
    #  writes the data member QSizeF
    #      Qt3DExtras::QSpriteGridPrivate::m_cellSize
    self.uglySide.call(
        'ritual_set_10Qt3DExtras18QSpriteGridPrivate10m_cellSize',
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
    'Qt3DExtras::QSpriteGridPrivate::QSpriteGridPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritegridprivate.html
    """
    #  Qt3DExtras::QSpriteGridPrivate::QSpriteGridPrivate()
    self._noteCreation(QSpriteGridPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras18QSpriteGridPrivateC1Ev',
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

  def updateSizes(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSpriteGridPrivate::updateSizes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritegridprivate.html#updateSizes
    """
    #  void Qt3DExtras::QSpriteGridPrivate::updateSizes()
    ritual = 'ritual_ZN10Qt3DExtras18QSpriteGridPrivate11updateSizesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10Qt3DExtras18QSpriteGridPrivate11updateSizesEv'
    self.uglySide.call(ritual)

  def updateTransform(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSpriteGridPrivate::updateTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritegridprivate.html#updateTransform
    """
    #  void Qt3DExtras::QSpriteGridPrivate::updateTransform()
    ritual = 'ritual_ZN10Qt3DExtras18QSpriteGridPrivate15updateTransformEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras18QSpriteGridPrivate15updateTransformEv')
    self.uglySide.call(ritual)

  def q_func(self) -> Optional[Qt3DExtras.QSpriteGrid]:
    """
    Calls Qt's 'QSpriteGrid *Qt3DExtras::QSpriteGridPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritegridprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QSpriteGrid]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpriteGrid *Qt3DExtras::QSpriteGridPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras18QSpriteGridPrivate6q_funcEv',
    )
    return Qt3DExtras.QSpriteGrid._cuteAt(address)
