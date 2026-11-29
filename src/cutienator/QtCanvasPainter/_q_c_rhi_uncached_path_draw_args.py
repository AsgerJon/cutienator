"""
QCRhiUncachedPathDrawArgs binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRhiUncachedPathDrawArgs to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCRhiUncachedPathDrawArgs(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRhiUncachedPathDrawArgs: a plain Python object
  standing in front of one C++ QCRhiUncachedPathDrawArgs.

  C++ hands a QCRhiUncachedPathDrawArgs around as a copy, so every C++
  QCRhiUncachedPathDrawArgs behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCRhiUncachedPathDrawArgs yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCRhiUncachedPathDrawArgs that Python can read are attributes, 1 in all:
  'pathsCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCRhiUncachedPathDrawArgs::~QCRhiUncachedPathDrawArgs()': the
    destructor: Python removes its C++ QCRhiUncachedPathDrawArgs by it, and
    has no other use for it.
  - Qt's 'reads the data member const QCPaths &
    QCRhiUncachedPathDrawArgs::paths': gives 'QVarLengthArray<QCPath>', which
    has no cute class yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QCRhiUncachedPathDrawArgs is created at the first use, not by
    'QCRhiUncachedPathDrawArgs(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCRhiUncachedPathDrawArgs back gives a copy the
    ritual made for Python, in a new cute QCRhiUncachedPathDrawArgs.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRhiUncachedPathDrawArgs'

  #  Qt's '~QCRhiUncachedPathDrawArgs()'. Naming it makes this a value class:
  #  Python owns every C++ QCRhiUncachedPathDrawArgs behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QCRhiUncachedPathDrawArgsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRhiUncachedPathDrawArgs, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  pathsCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathsCount.GET
  def _getPathsCount(self) -> int:
    """
    Reads Qt's data member 'int QCRhiUncachedPathDrawArgs::pathsCount'.
    """
    #  reads the data member int QCRhiUncachedPathDrawArgs::pathsCount
    return self.uglySide.call(
        'ritual_get_25QCRhiUncachedPathDrawArgs10pathsCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathsCount.SET
  def _setPathsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRhiUncachedPathDrawArgs::pathsCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathsCount', value, int)
    #  writes the data member int QCRhiUncachedPathDrawArgs::pathsCount
    self.uglySide.call(
        'ritual_set_25QCRhiUncachedPathDrawArgs10pathsCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCRhiUncachedPathDrawArgs:
    """
    Gives a new QCRhiUncachedPathDrawArgs made by Qt's copy constructor: a
    C++ QCRhiUncachedPathDrawArgs of its own, which Python owns, holding what
    this one holds.
    """
    return QCRhiUncachedPathDrawArgs(self)

  def __deepcopy__(self, memo: dict) -> QCRhiUncachedPathDrawArgs:
    """As '__copy__': C++ copies a QCRhiUncachedPathDrawArgs whole."""
    return QCRhiUncachedPathDrawArgs(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QCRhiUncachedPathDrawArgs) -> None:
    """
    Notes what was given, for Qt's
    'QCRhiUncachedPathDrawArgs::QCRhiUncachedPathDrawArgs(const
    QCRhiUncachedPathDrawArgs &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhiuncachedpathdrawargs.html

    Parameters
    ----------

    other : QCRhiUncachedPathDrawArgs
      Passed on as a value: Qt reads the C++ QCRhiUncachedPathDrawArgs, which
      stays Python's own.
    """
    #  QCRhiUncachedPathDrawArgs::QCRhiUncachedPathDrawArgs(const
    #      QCRhiUncachedPathDrawArgs &other)
    self._noteCreation(QCRhiUncachedPathDrawArgs, lambda: Rituals.call(
        'ritual_ZN25QCRhiUncachedPathDrawArgsC1ERKS_', self._valueOf(other),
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
