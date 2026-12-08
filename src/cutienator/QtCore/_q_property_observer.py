"""
QPropertyObserver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from . import QPropertyObserverBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyObserver(QPropertyObserverBase):
  """
  The cute side of Qt's QPropertyObserver: a plain Python object standing in
  front of one C++ QPropertyObserver.

  It is built on the cute 'QPropertyObserverBase', as Qt's QPropertyObserver
  is built on Qt's QPropertyObserverBase, and has everything that class has.

  What exists
  -----------

  No function of Qt's QPropertyObserver yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyObserver::QPropertyObserver(QPropertyObserver &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QPropertyObserver &QPropertyObserver::operator=(QPropertyObserver
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QPropertyObserver::~QPropertyObserver()': the destructor: Python
    never removes a C++ QPropertyObserver.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 3 not a gap; 2 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QPropertyObserver is created at the first use, not by
    'QPropertyObserver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPropertyObserver.
  - Each name of Qt's QPropertyObserver that has no cute function yet,
    'setSource', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyObserver'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QPropertyObserver::QPropertyObserver()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserver.html#QPropertyObserver
    """
    #  QPropertyObserver::QPropertyObserver()
    self._noteCreation(QPropertyObserver, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QPropertyObserverC1Ev',
    ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, changeHandler: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyObserver::QPropertyObserver(ChangeHandler changeHandler)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserver.html#QPropertyObserver

    Parameters
    ----------

    changeHandler : Optional[int]
      The address of a 'void (*)(QPropertyObserver *, QUntypedPropertyData
      *)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.
    """
    #  QPropertyObserver::QPropertyObserver(ChangeHandler changeHandler)
    self._noteCreation(QPropertyObserver, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QPropertyObserverC1EPFvPS_P20QUntypedPropertyDataE',
        changeHandler,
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

  @staticmethod
  def setSource(*__, **_) -> Never:
    """
    Qt's 'QPropertyObserver::setSource': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QPropertyObserver.setSource' has no cute function yet. Qt's "
        "'QPropertyObserver::setSource': a template: a pattern and no "
        "single function.")
