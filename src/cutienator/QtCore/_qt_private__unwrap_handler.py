"""
QtPrivate::UnwrapHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qfuture_impl.h, Qt 6.12.0. Changes made here are lost, save
#  'unwrapImpl', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class UnwrapHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::UnwrapHandler: a plain Python object
  standing in front of one C++ QtPrivate::UnwrapHandler.

  C++ hands a QtPrivate::UnwrapHandler around as a copy, so every C++
  QtPrivate::UnwrapHandler behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::UnwrapHandler yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::UnwrapHandler::~UnwrapHandler()': the destructor: Python
    removes its C++ QtPrivate::UnwrapHandler by it, and has no other use for
    it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtPrivate::UnwrapHandler is created at the first use, not by
    'QtPrivate::UnwrapHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::UnwrapHandler back gives a copy the ritual
    made for Python, in a new cute QtPrivate::UnwrapHandler.
  - Each name of Qt's QtPrivate::UnwrapHandler that has no cute function yet,
    'unwrapImpl', holds a function that raises 'NotImplementedError', and its
    docstring says why: it takes a QFuture of a QFuture, which no function
    of Qt gives and Python cannot make. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::UnwrapHandler'

  #  Qt's '~QtPrivate::UnwrapHandler()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::UnwrapHandler behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate13UnwrapHandlerD1Ev'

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

  def __copy__(self) -> UnwrapHandler:
    """
    Gives a new QtPrivate::UnwrapHandler made by Qt's copy constructor: a C++
    QtPrivate::UnwrapHandler of its own, which Python owns, holding what this
    one holds.
    """
    return UnwrapHandler(self)

  def __deepcopy__(self, memo: dict) -> UnwrapHandler:
    """As '__copy__': C++ copies a QtPrivate::UnwrapHandler whole."""
    return UnwrapHandler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::UnwrapHandler::UnwrapHandler()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-unwraphandler.html#UnwrapHandler
    """
    #  QtPrivate::UnwrapHandler::UnwrapHandler()
    self._noteCreation(UnwrapHandler, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate13UnwrapHandlerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: UnwrapHandler) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::UnwrapHandler::UnwrapHandler(const QtPrivate::UnwrapHandler
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-unwraphandler.html#UnwrapHandler

    Parameters
    ----------

    other : UnwrapHandler
      Passed on as a value: Qt reads the C++ QtPrivate::UnwrapHandler, which
      stays Python's own.
    """
    #  QtPrivate::UnwrapHandler::UnwrapHandler(const QtPrivate::UnwrapHandler
    #      &other)
    self._noteCreation(UnwrapHandler, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate13UnwrapHandlerC1ERKS0_',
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

  @staticmethod
  def unwrapImpl(*__, **_) -> Never:
    """
    Qt's 'template<class T> static auto
    QtPrivate::UnwrapHandler::unwrapImpl(T *outer)' (qfuture_impl.h): the
    work of 'QFuture<T>::unwrap', a function template taking the address
    of a QFuture of a QFuture, as QFuture<QFuture<int>>, and giving the
    QFuture of the inner results. Written by hand on 2026-12-07: it stays
    out. The type comes from the value passed, and no value can be
    passed: no function of Qt gives a QFuture of a QFuture (no header of
    Qt 6.12.0 names one), and a QFuture Python makes is a QFuture<void>;
    see 'QFuture.unwrap'. A ritual for one such type would have nothing
    to take.
    """
    raise NotImplementedError(
        "'QtPrivate.UnwrapHandler.unwrapImpl' has no cute function. Qt's "
        "'unwrapImpl' takes a QFuture of a QFuture, as "
        "QFuture<QFuture<int>>, which no function of Qt gives and Python "
        "cannot make; see 'QFuture.unwrap'.")
