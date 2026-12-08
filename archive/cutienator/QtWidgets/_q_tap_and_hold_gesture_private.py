"""
QTapAndHoldGesturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgesture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTapAndHoldGesturePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QGesturePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTapAndHoldGesture


class QTapAndHoldGesturePrivate(QGesturePrivate):
  """
  The cute side of Qt's QTapAndHoldGesturePrivate: a plain Python object
  standing in front of one C++ QTapAndHoldGesturePrivate.

  It is built on the cute 'QGesturePrivate', as Qt's
  QTapAndHoldGesturePrivate is built on Qt's QGesturePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QTapAndHoldGesturePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QTapAndHoldGesturePrivate that Python can read are attributes, 1 in all:
  'position'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func()
    const': takes in Python what 'QTapAndHoldGesture
    *QTapAndHoldGesturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QTapAndHoldGesturePrivate is created at the first use, not by
    'QTapAndHoldGesturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTapAndHoldGesturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTapAndHoldGesturePrivate'

  #  A C++ QTapAndHoldGesturePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTapAndHoldGesturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTapAndHoldGesturePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  position = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QTapAndHoldGesturePrivate::position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTapAndHoldGesturePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QTapAndHoldGesturePrivate::position
    address = self.uglySide.call(
        'ritual_get_25QTapAndHoldGesturePrivate8position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QTapAndHoldGesturePrivate::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('position', value, QPointF)
    #  writes the data member QPointF QTapAndHoldGesturePrivate::position
    self.uglySide.call(
        'ritual_set_25QTapAndHoldGesturePrivate8position',
        self._valueOf(value, 'QPointF'),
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
    'QTapAndHoldGesturePrivate::QTapAndHoldGesturePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtapandholdgestureprivate.html
    """
    #  QTapAndHoldGesturePrivate::QTapAndHoldGesturePrivate()
    self._noteCreation(QTapAndHoldGesturePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN25QTapAndHoldGesturePrivateC1Ev',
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

  def q_func(self) -> Optional[QTapAndHoldGesture]:
    """
    Calls Qt's 'QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtapandholdgestureprivate.html#q_func

    Returns
    -------

    Optional[QTapAndHoldGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTapAndHoldGesture *QTapAndHoldGesturePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QTapAndHoldGesturePrivate6q_funcEv',
    )
    from . import QTapAndHoldGesture
    return QTapAndHoldGesture._cuteAt(address)
