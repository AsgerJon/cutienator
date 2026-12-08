"""
QPainterPathStrokerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainterpath_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPainterPathStrokerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QPainterPathStrokerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterPathStrokerPrivate: a plain Python object
  standing in front of one C++ QPainterPathStrokerPrivate.

  What exists
  -----------

  No function of Qt's QPainterPathStrokerPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QPainterPathStrokerPrivate that Python can read are attributes, 2 in all:
  'dashPattern', 'dashOffset'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QPainterPathStrokerPrivate is created at the first use, not by
    'QPainterPathStrokerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPainterPathStrokerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterPathStrokerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterPathStrokerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  dashPattern = Field()
  dashOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dashPattern.GET
  def _getDashPattern(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qfixed>
    QPainterPathStrokerPrivate::dashPattern' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QPainterPathStrokerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<qfixed>
    #      QPainterPathStrokerPrivate::dashPattern
    address = self.uglySide.call(
        'ritual_get_26QPainterPathStrokerPrivate11dashPattern',
    )
    return QList[float]._cuteInside(address, self)

  @dashOffset.GET
  def _getDashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QPainterPathStrokerPrivate::dashOffset'.
    """
    #  reads the data member qreal QPainterPathStrokerPrivate::dashOffset
    return self.uglySide.call(
        'ritual_get_26QPainterPathStrokerPrivate10dashOffset',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dashPattern.SET
  def _setDashPattern(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qfixed>
    QPainterPathStrokerPrivate::dashPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('dashPattern', value, QList[float])
    #  writes the data member QList<qfixed>
    #      QPainterPathStrokerPrivate::dashPattern
    self.uglySide.call(
        'ritual_set_26QPainterPathStrokerPrivate11dashPattern',
        self._valueOf(value),
    )

  @dashOffset.SET
  def _setDashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPainterPathStrokerPrivate::dashOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dashOffset', value, int, float)
    #  writes the data member qreal QPainterPathStrokerPrivate::dashOffset
    self.uglySide.call(
        'ritual_set_26QPainterPathStrokerPrivate10dashOffset', value,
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
    'QPainterPathStrokerPrivate::QPainterPathStrokerPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstrokerprivate.html
    """
    #  QPainterPathStrokerPrivate::QPainterPathStrokerPrivate()
    self._noteCreation(QPainterPathStrokerPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN26QPainterPathStrokerPrivateC1Ev',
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
