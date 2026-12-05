"""
QQmlPropertyBindingJSForBoundFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertybinding_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlPropertyBindingJSForBoundFunction to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlPropertyBindingJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple


class QQmlPropertyBindingJSForBoundFunction(QQmlPropertyBindingJS):
  """
  The cute side of Qt's QQmlPropertyBindingJSForBoundFunction: a plain Python
  object standing in front of one C++ QQmlPropertyBindingJSForBoundFunction.

  It is built on the cute 'QQmlPropertyBindingJS', as Qt's
  QQmlPropertyBindingJSForBoundFunction is built on Qt's
  QQmlPropertyBindingJS, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlPropertyBindingJSForBoundFunction that has a
  ritual and that Python can call so far, 1 name in all: 'evaluate'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlPropertyBindingJSForBoundFunction that Python can read are attributes,
  1 in all: 'm_boundFunction'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlPropertyBindingJSForBoundFunction is created at the first
    use, not by 'QQmlPropertyBindingJSForBoundFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlPropertyBindingJSForBoundFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyBindingJSForBoundFunction'

  #  A C++ QQmlPropertyBindingJSForBoundFunction Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlPropertyBindingJSForBoundFunction'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyBindingJSForBoundFunction, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_boundFunction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_boundFunction.GET
  def _getM_boundFunction(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQmlPropertyBindingJSForBoundFunction::m_boundFunction' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPropertyBindingJSForBoundFunction. It keeps this object alive
    while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQmlPropertyBindingJSForBoundFunction::m_boundFunction
    address = self.uglySide.call(
        'ritual_get_37QQmlPropertyBindingJSForBoundFunction15m_boundFunctio'
        'n',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_boundFunction.SET
  def _setM_boundFunction(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQmlPropertyBindingJSForBoundFunction::m_boundFunction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('m_boundFunction', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQmlPropertyBindingJSForBoundFunction::m_boundFunction
    self.uglySide.call(
        'ritual_set_37QQmlPropertyBindingJSForBoundFunction15m_boundFunctio'
        'n',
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
    Notes what was given, for Qt's 'QQmlPropertyBindingJSForBoundFunction::
    QQmlPropertyBindingJSForBoundFunction()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertybindingjsforboundfunction.html
    """
    #  QQmlPropertyBindingJSForBoundFunction::
    #      QQmlPropertyBindingJSForBoundFunction()
    self._noteCreation(
        QQmlPropertyBindingJSForBoundFunction, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN37QQmlPropertyBindingJSForBoundFunctionC1Ev',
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

  def evaluate(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'QV4::ReturnedValue
    QQmlPropertyBindingJSForBoundFunction::evaluate(bool *isUndefined)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertybindingjsforboundfunction.html

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'isUndefined'.
    """
    #  QV4::ReturnedValue
    #      QQmlPropertyBindingJSForBoundFunction::evaluate(bool *isUndefined)
    isUndefined = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN37QQmlPropertyBindingJSForBoundFunction8evaluateEPb',
        ctypes.addressof(isUndefined),
    )
    return given, isUndefined.value
