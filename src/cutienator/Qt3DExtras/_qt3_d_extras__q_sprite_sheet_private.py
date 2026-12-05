"""
Qt3DExtras::QSpriteSheetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qspritesheet_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::QSpriteSheetPrivate to be private: it declares the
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
from ..QtCore import QList
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSpriteSheetPrivate(Qt3DExtras.QAbstractSpriteSheetPrivate):
  """
  The cute side of Qt's Qt3DExtras::QSpriteSheetPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QSpriteSheetPrivate.

  It is built on the cute 'Qt3DExtras::QAbstractSpriteSheetPrivate', as Qt's
  Qt3DExtras::QSpriteSheetPrivate is built on Qt's
  Qt3DExtras::QAbstractSpriteSheetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QSpriteSheetPrivate that has a ritual
  and that Python can call so far, 4 names in all: 'maxIndex', 'updateSizes',
  'updateTransform', 'q_func'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DExtras::QSpriteSheetPrivate that
  Python can read are attributes, 1 in all: 'm_sprites'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSpriteSheet *Qt3DExtras::QSpriteSheetPrivate::q_func()
    const': takes in Python what 'QSpriteSheet
    *Qt3DExtras::QSpriteSheetPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QSpriteSheetPrivate is created at the first use, not
    by 'Qt3DExtras::QSpriteSheetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QSpriteSheetPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QSpriteSheetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QSpriteSheetPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sprites = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sprites.GET
  def _getM_sprites(self) -> QList[Qt3DExtras.QSpriteSheetItem]:
    """
    Reads Qt's data member 'QList<Qt3DExtras::QSpriteSheetItem *>
    Qt3DExtras::QSpriteSheetPrivate::m_sprites' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QSpriteSheetPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QSpriteSheetItem *>
    #      Qt3DExtras::QSpriteSheetPrivate::m_sprites
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras19QSpriteSheetPrivate9m_sprites',
    )
    return QList[Qt3DExtras.QSpriteSheetItem]._cuteInside(address, self)

  def maxIndex(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QSpriteSheetPrivate::maxIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetprivate.html#maxIndex
    """
    #  int Qt3DExtras::QSpriteSheetPrivate::maxIndex() const
    ritual = 'ritual_ZNK10Qt3DExtras19QSpriteSheetPrivate8maxIndexEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10Qt3DExtras19QSpriteSheetPrivate8maxIndexEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sprites.SET
  def _setM_sprites(self, value: QList[Qt3DExtras.QSpriteSheetItem]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DExtras::QSpriteSheetItem *>
    Qt3DExtras::QSpriteSheetPrivate::m_sprites'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DExtras.QSpriteSheetItem](value)
    if not isinstance(value, QList[Qt3DExtras.QSpriteSheetItem]):
      raise TypeException(
          'm_sprites', value, QList[Qt3DExtras.QSpriteSheetItem])
    #  writes the data member QList<QSpriteSheetItem *>
    #      Qt3DExtras::QSpriteSheetPrivate::m_sprites
    self.uglySide.call(
        'ritual_set_10Qt3DExtras19QSpriteSheetPrivate9m_sprites',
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
    'Qt3DExtras::QSpriteSheetPrivate::QSpriteSheetPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetprivate.html
    """
    #  Qt3DExtras::QSpriteSheetPrivate::QSpriteSheetPrivate()
    self._noteCreation(QSpriteSheetPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras19QSpriteSheetPrivateC1Ev',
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
    Calls Qt's 'void Qt3DExtras::QSpriteSheetPrivate::updateSizes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetprivate.html#updateSizes
    """
    #  void Qt3DExtras::QSpriteSheetPrivate::updateSizes()
    ritual = 'ritual_ZN10Qt3DExtras19QSpriteSheetPrivate11updateSizesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras19QSpriteSheetPrivate11updateSizesEv')
    self.uglySide.call(ritual)

  def updateTransform(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSpriteSheetPrivate::updateTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetprivate.html
    """
    #  void Qt3DExtras::QSpriteSheetPrivate::updateTransform()
    ritual = 'ritual_ZN10Qt3DExtras19QSpriteSheetPrivate15updateTransformEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras19QSpriteSheetPrivate15updateTransformE'
          'v')
    self.uglySide.call(ritual)

  def q_func(self) -> Optional[Qt3DExtras.QSpriteSheet]:
    """
    Calls Qt's 'QSpriteSheet *Qt3DExtras::QSpriteSheetPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheetprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QSpriteSheet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpriteSheet *Qt3DExtras::QSpriteSheetPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras19QSpriteSheetPrivate6q_funcEv',
    )
    return Qt3DExtras.QSpriteSheet._cuteAt(address)
