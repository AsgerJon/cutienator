"""
QQStyleKitPropertyGroupSpace binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitglobal_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQStyleKitPropertyGroupSpace to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQStyleKitPropertyGroupSpace(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQStyleKitPropertyGroupSpace: a plain Python object
  standing in front of one C++ QQStyleKitPropertyGroupSpace.

  C++ hands a QQStyleKitPropertyGroupSpace around as a copy, so every C++
  QQStyleKitPropertyGroupSpace behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQStyleKitPropertyGroupSpace yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQStyleKitPropertyGroupSpace that Python can read are attributes, 2 in all:
  'size', 'start'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQStyleKitPropertyGroupSpace::~QQStyleKitPropertyGroupSpace()': the
    destructor: Python removes its C++ QQStyleKitPropertyGroupSpace by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQStyleKitPropertyGroupSpace is created at the first use, not by
    'QQStyleKitPropertyGroupSpace(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQStyleKitPropertyGroupSpace back gives a copy the
    ritual made for Python, in a new cute QQStyleKitPropertyGroupSpace.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQStyleKitPropertyGroupSpace'

  #  Qt's '~QQStyleKitPropertyGroupSpace()'. Naming it makes this a value
  #  class: Python owns every C++ QQStyleKitPropertyGroupSpace behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QQStyleKitPropertyGroupSpaceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQStyleKitPropertyGroupSpace, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  size = Field()
  start = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'PropertyPathId_t
    QQStyleKitPropertyGroupSpace::size'.
    """
    #  reads the data member PropertyPathId_t
    #      QQStyleKitPropertyGroupSpace::size
    return self.uglySide.call(
        'ritual_get_28QQStyleKitPropertyGroupSpace4size',
    )

  @start.GET
  def _getStart(self) -> int:
    """
    Reads Qt's data member 'PropertyPathId_t
    QQStyleKitPropertyGroupSpace::start'.
    """
    #  reads the data member PropertyPathId_t
    #      QQStyleKitPropertyGroupSpace::start
    return self.uglySide.call(
        'ritual_get_28QQStyleKitPropertyGroupSpace5start',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'PropertyPathId_t
    QQStyleKitPropertyGroupSpace::size'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member PropertyPathId_t
    #      QQStyleKitPropertyGroupSpace::size
    self.uglySide.call(
        'ritual_set_28QQStyleKitPropertyGroupSpace4size', value,
    )

  @start.SET
  def _setStart(self, value: int) -> None:
    """
    Writes Qt's data member 'PropertyPathId_t
    QQStyleKitPropertyGroupSpace::start'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('start', value, int)
    #  writes the data member PropertyPathId_t
    #      QQStyleKitPropertyGroupSpace::start
    self.uglySide.call(
        'ritual_set_28QQStyleKitPropertyGroupSpace5start', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQStyleKitPropertyGroupSpace:
    """
    Gives a new QQStyleKitPropertyGroupSpace made by Qt's copy constructor: a
    C++ QQStyleKitPropertyGroupSpace of its own, which Python owns, holding
    what this one holds.
    """
    return QQStyleKitPropertyGroupSpace(self)

  def __deepcopy__(self, memo: dict) -> QQStyleKitPropertyGroupSpace:
    """As '__copy__': C++ copies a QQStyleKitPropertyGroupSpace whole."""
    return QQStyleKitPropertyGroupSpace(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQStyleKitPropertyGroupSpace::QQStyleKitPropertyGroupSpace()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitpropertygroupspace.html
    """
    #  QQStyleKitPropertyGroupSpace::QQStyleKitPropertyGroupSpace()
    self._noteCreation(
        QQStyleKitPropertyGroupSpace, lambda: Rituals.callFrom(
            'QtLabsStyleKit', 'ritual_ZN28QQStyleKitPropertyGroupSpaceC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQStyleKitPropertyGroupSpace) -> None:
    """
    Notes what was given, for Qt's
    'QQStyleKitPropertyGroupSpace::QQStyleKitPropertyGroupSpace(const
    QQStyleKitPropertyGroupSpace &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitpropertygroupspace.html

    Parameters
    ----------

    other : QQStyleKitPropertyGroupSpace
      Passed on as a value: Qt reads the C++ QQStyleKitPropertyGroupSpace,
      which stays Python's own.
    """
    #  QQStyleKitPropertyGroupSpace::QQStyleKitPropertyGroupSpace(const
    #      QQStyleKitPropertyGroupSpace &other)
    self._noteCreation(
        QQStyleKitPropertyGroupSpace, lambda: Rituals.callFrom(
            'QtLabsStyleKit',
            'ritual_ZN28QQStyleKitPropertyGroupSpaceC1ERKS_',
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
