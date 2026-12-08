"""
qfixed2d binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstroker_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means qfixed2d to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class qfixed2d(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qfixed2d: a plain Python object standing in front of
  one C++ qfixed2d.

  C++ hands a qfixed2d around as a copy, so every C++ qfixed2d behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's qfixed2d that has a ritual and that Python can call
  so far, 2 names in all: 'isFinite', '__eq__'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's qfixed2d that Python
  can read are attributes, 2 in all: 'x', 'y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qfixed2d::~qfixed2d()': the destructor: Python removes its C++
    qfixed2d by it, and has no other use for it.

  What to expect
  --------------

  - The C++ qfixed2d is created at the first use, not by 'qfixed2d(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qfixed2d back gives a copy the ritual made for
    Python, in a new cute qfixed2d.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qfixed2d'

  #  Qt's '~qfixed2d()'. Naming it makes this a value class: Python owns
  #  every C++ qfixed2d behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8qfixed2dD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qfixed2d, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qfixed qfixed2d::x'.
    """
    #  reads the data member qfixed qfixed2d::x
    return self.uglySide.call('ritual_get_8qfixed2d1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qfixed qfixed2d::y'.
    """
    #  reads the data member qfixed qfixed2d::y
    return self.uglySide.call('ritual_get_8qfixed2d1y')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qfixed qfixed2d::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qfixed qfixed2d::x
    self.uglySide.call('ritual_set_8qfixed2d1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qfixed qfixed2d::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qfixed qfixed2d::y
    self.uglySide.call('ritual_set_8qfixed2d1y', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> qfixed2d:
    """
    Gives a new qfixed2d made by Qt's copy constructor: a C++ qfixed2d of its
    own, which Python owns, holding what this one holds.
    """
    return qfixed2d(self)

  def __deepcopy__(self, memo: dict) -> qfixed2d:
    """As '__copy__': C++ copies a qfixed2d whole."""
    return qfixed2d(self)

  @overload(THIS)
  def __eq__(self, other: qfixed2d) -> bool:
    """
    Calls Qt's 'bool qfixed2d::operator==(const qfixed2d &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfixed2d.html#operator==

    Parameters
    ----------

    other : qfixed2d
      Passed on as a value: Qt reads the C++ qfixed2d, which stays Python's
      own.
    """
    #  bool qfixed2d::operator==(const qfixed2d &other) const
    return self.uglySide.call(
        'ritual_ZNK8qfixed2deqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'qfixed2d::qfixed2d()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixed2d.html#qfixed2d
    """
    #  qfixed2d::qfixed2d()
    self._noteCreation(qfixed2d, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8qfixed2dC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: qfixed2d) -> None:
    """
    Notes what was given, for Qt's 'qfixed2d::qfixed2d(const qfixed2d
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfixed2d.html#qfixed2d

    Parameters
    ----------

    other : qfixed2d
      Passed on as a value: Qt reads the C++ qfixed2d, which stays Python's
      own.
    """
    #  qfixed2d::qfixed2d(const qfixed2d &other)
    self._noteCreation(qfixed2d, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8qfixed2dC1ERKS_', self._valueOf(other),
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

  def isFinite(self) -> bool:
    """
    Calls Qt's 'bool qfixed2d::isFinite()'.

    Qt's own words: https://doc.qt.io/qt-6/qfixed2d.html#isFinite
    """
    #  bool qfixed2d::isFinite()
    return self.uglySide.call('ritual_ZN8qfixed2d8isFiniteEv')
