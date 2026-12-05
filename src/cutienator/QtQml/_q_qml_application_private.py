"""
QQmlApplicationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlApplicationPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlApplication


class QQmlApplicationPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQmlApplicationPrivate: a plain Python object
  standing in front of one C++ QQmlApplicationPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQmlApplicationPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlApplicationPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlApplicationPrivate that Python can read are attributes, 2 in all:
  'argsInit', 'args'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlApplication *QQmlApplicationPrivate::q_func() const':
    takes in Python what 'QQmlApplication *QQmlApplicationPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQmlApplicationPrivate is created at the first use, not by
    'QQmlApplicationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlApplicationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlApplicationPrivate'

  #  A C++ QQmlApplicationPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlApplicationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlApplicationPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  argsInit = Field()
  args = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @argsInit.GET
  def _getArgsInit(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlApplicationPrivate::argsInit'.
    """
    #  reads the data member bool QQmlApplicationPrivate::argsInit
    return self.uglySide.call('ritual_get_22QQmlApplicationPrivate8argsInit')

  @args.GET
  def _getArgs(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlApplicationPrivate::args' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlApplicationPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QQmlApplicationPrivate::args
    address = self.uglySide.call('ritual_get_22QQmlApplicationPrivate4args')
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @argsInit.SET
  def _setArgsInit(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlApplicationPrivate::argsInit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('argsInit', value, bool)
    #  writes the data member bool QQmlApplicationPrivate::argsInit
    self.uglySide.call('ritual_set_22QQmlApplicationPrivate8argsInit', value)

  @args.SET
  def _setArgs(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlApplicationPrivate::args'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('args', value, QStringList)
    #  writes the data member QStringList QQmlApplicationPrivate::args
    self.uglySide.call(
        'ritual_set_22QQmlApplicationPrivate4args', self._valueOf(value),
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
    'QQmlApplicationPrivate::QQmlApplicationPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlapplicationprivate.html#QQmlApplicationPrivate
    """
    #  QQmlApplicationPrivate::QQmlApplicationPrivate()
    self._noteCreation(QQmlApplicationPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlApplicationPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlApplication]:
    """
    Calls Qt's 'QQmlApplication *QQmlApplicationPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlapplicationprivate.html#q_func

    Returns
    -------

    Optional[QQmlApplication]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlApplication *QQmlApplicationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQmlApplicationPrivate6q_funcEv',
    )
    from . import QQmlApplication
    return QQmlApplication._cuteAt(address)
