"""
QAnimationDriverPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAnimationDriverPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QObjectPrivate


class QAnimationDriverPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAnimationDriverPrivate: a plain Python object
  standing in front of one C++ QAnimationDriverPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAnimationDriverPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QAnimationDriverPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QAnimationDriverPrivate that Python can read are attributes, 2 in all:
  'timer', 'running'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAnimationDriverPrivate::~QAnimationDriverPrivate()': the
    destructor: Python never removes a C++ QAnimationDriverPrivate.

  What to expect
  --------------

  - The C++ QAnimationDriverPrivate is created at the first use, not by
    'QAnimationDriverPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAnimationDriverPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAnimationDriverPrivate'

  #  A C++ QAnimationDriverPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAnimationDriverPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAnimationDriverPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  timer = Field()
  running = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timer.GET
  def _getTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QAnimationDriverPrivate::timer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAnimationDriverPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QElapsedTimer QAnimationDriverPrivate::timer
    address = self.uglySide.call(
        'ritual_get_23QAnimationDriverPrivate5timer',
    )
    from . import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @running.GET
  def _getRunning(self) -> bool:
    """
    Reads Qt's data member 'bool QAnimationDriverPrivate::running'.
    """
    #  reads the data member bool QAnimationDriverPrivate::running
    return self.uglySide.call('ritual_get_23QAnimationDriverPrivate7running')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timer.SET
  def _setTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QAnimationDriverPrivate::timer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('timer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QAnimationDriverPrivate::timer
    self.uglySide.call(
        'ritual_set_23QAnimationDriverPrivate5timer', self._valueOf(value),
    )

  @running.SET
  def _setRunning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAnimationDriverPrivate::running'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('running', value, bool)
    #  writes the data member bool QAnimationDriverPrivate::running
    self.uglySide.call('ritual_set_23QAnimationDriverPrivate7running', value)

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
    'QAnimationDriverPrivate::QAnimationDriverPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationdriverprivate.html
    """
    #  QAnimationDriverPrivate::QAnimationDriverPrivate()
    self._noteCreation(QAnimationDriverPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QAnimationDriverPrivateC1Ev',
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
