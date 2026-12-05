"""
QColumnViewGripPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcolumnviewgrip_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QColumnViewGripPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QColumnViewGrip


class QColumnViewGripPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QColumnViewGripPrivate: a plain Python object
  standing in front of one C++ QColumnViewGripPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QColumnViewGripPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QColumnViewGripPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QColumnViewGripPrivate that Python can read are attributes, 1 in all:
  'originalXLocation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QColumnViewGrip *QColumnViewGripPrivate::q_func() const':
    takes in Python what 'QColumnViewGrip *QColumnViewGripPrivate::q_func()'
    takes.
  - Qt's 'QColumnViewGripPrivate::~QColumnViewGripPrivate()': the destructor:
    Python never removes a C++ QColumnViewGripPrivate.

  What to expect
  --------------

  - The C++ QColumnViewGripPrivate is created at the first use, not by
    'QColumnViewGripPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QColumnViewGripPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColumnViewGripPrivate'

  #  A C++ QColumnViewGripPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QColumnViewGripPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColumnViewGripPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  originalXLocation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @originalXLocation.GET
  def _getOriginalXLocation(self) -> int:
    """
    Reads Qt's data member 'int QColumnViewGripPrivate::originalXLocation'.
    """
    #  reads the data member int QColumnViewGripPrivate::originalXLocation
    return self.uglySide.call(
        'ritual_get_22QColumnViewGripPrivate17originalXLocation',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @originalXLocation.SET
  def _setOriginalXLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QColumnViewGripPrivate::originalXLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('originalXLocation', value, int)
    #  writes the data member int QColumnViewGripPrivate::originalXLocation
    self.uglySide.call(
        'ritual_set_22QColumnViewGripPrivate17originalXLocation', value,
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
    'QColumnViewGripPrivate::QColumnViewGripPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolumnviewgripprivate.html#QColumnViewGripPrivate
    """
    #  QColumnViewGripPrivate::QColumnViewGripPrivate()
    self._noteCreation(QColumnViewGripPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QColumnViewGripPrivateC1Ev',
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

  def q_func(self) -> Optional[QColumnViewGrip]:
    """
    Calls Qt's 'QColumnViewGrip *QColumnViewGripPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolumnviewgripprivate.html#q_func

    Returns
    -------

    Optional[QColumnViewGrip]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QColumnViewGrip *QColumnViewGripPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QColumnViewGripPrivate6q_funcEv',
    )
    from . import QColumnViewGrip
    return QColumnViewGrip._cuteAt(address)
