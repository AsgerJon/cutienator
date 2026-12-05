"""
QCColor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpaint_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCColor to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCColor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCColor: a plain Python object standing in front of
  one C++ QCColor.

  C++ hands a QCColor around as a copy, so every C++ QCColor behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCColor yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCColor that Python can read are
  attributes, 4 in all: 'r', 'g', 'b', 'a'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCColor::~QCColor()': the destructor: Python removes its C++
    QCColor by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCColor is created at the first use, not by 'QCColor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCColor back gives a copy the ritual made for Python,
    in a new cute QCColor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCColor'

  #  Qt's '~QCColor()'. Naming it makes this a value class: Python owns every
  #  C++ QCColor behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QCColorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCColor, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  r = Field()
  g = Field()
  b = Field()
  a = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @r.GET
  def _getR(self) -> float:
    """
    Reads Qt's data member 'float QCColor::r'.
    """
    #  reads the data member float QCColor::r
    return self.uglySide.call('ritual_get_7QCColor1r')

  @g.GET
  def _getG(self) -> float:
    """
    Reads Qt's data member 'float QCColor::g'.
    """
    #  reads the data member float QCColor::g
    return self.uglySide.call('ritual_get_7QCColor1g')

  @b.GET
  def _getB(self) -> float:
    """
    Reads Qt's data member 'float QCColor::b'.
    """
    #  reads the data member float QCColor::b
    return self.uglySide.call('ritual_get_7QCColor1b')

  @a.GET
  def _getA(self) -> float:
    """
    Reads Qt's data member 'float QCColor::a'.
    """
    #  reads the data member float QCColor::a
    return self.uglySide.call('ritual_get_7QCColor1a')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @r.SET
  def _setR(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCColor::r'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('r', value, int, float)
    #  writes the data member float QCColor::r
    self.uglySide.call('ritual_set_7QCColor1r', value)

  @g.SET
  def _setG(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCColor::g'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('g', value, int, float)
    #  writes the data member float QCColor::g
    self.uglySide.call('ritual_set_7QCColor1g', value)

  @b.SET
  def _setB(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCColor::b'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('b', value, int, float)
    #  writes the data member float QCColor::b
    self.uglySide.call('ritual_set_7QCColor1b', value)

  @a.SET
  def _setA(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCColor::a'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('a', value, int, float)
    #  writes the data member float QCColor::a
    self.uglySide.call('ritual_set_7QCColor1a', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCColor:
    """
    Gives a new QCColor made by Qt's copy constructor: a C++ QCColor of its
    own, which Python owns, holding what this one holds.
    """
    return QCColor(self)

  def __deepcopy__(self, memo: dict) -> QCColor:
    """As '__copy__': C++ copies a QCColor whole."""
    return QCColor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCColor::QCColor()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qccolor.html#QCColor
    """
    #  QCColor::QCColor()
    self._noteCreation(QCColor, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCColorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCColor) -> None:
    """
    Notes what was given, for Qt's 'QCColor::QCColor(const QCColor &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qccolor.html#QCColor

    Parameters
    ----------

    other : QCColor
      Passed on as a value: Qt reads the C++ QCColor, which stays Python's
      own.
    """
    #  QCColor::QCColor(const QCColor &other)
    self._noteCreation(QCColor, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCColorC1ERKS_', self._valueOf(other),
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
