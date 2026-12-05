"""
QCVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCVertex to be private: it declares the class in a header it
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
from ..QtCore import QList


class QCVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCVertex: a plain Python object standing in front of
  one C++ QCVertex.

  C++ hands a QCVertex around as a copy, so every C++ QCVertex behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCVertex yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QCVertex that Python can read are
  attributes, 4 in all: 'x', 'y', 'u', 'v'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCVertex::~QCVertex()': the destructor: Python removes its C++
    QCVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCVertex is created at the first use, not by 'QCVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCVertex back gives a copy the ritual made for
    Python, in a new cute QCVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCVertex'

  #  Qt's '~QCVertex()'. Naming it makes this a value class: Python owns
  #  every C++ QCVertex behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QCVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCVertex, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()
  u = Field()
  v = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float QCVertex::x'.
    """
    #  reads the data member float QCVertex::x
    return self.uglySide.call('ritual_get_8QCVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float QCVertex::y'.
    """
    #  reads the data member float QCVertex::y
    return self.uglySide.call('ritual_get_8QCVertex1y')

  @u.GET
  def _getU(self) -> float:
    """
    Reads Qt's data member 'float QCVertex::u'.
    """
    #  reads the data member float QCVertex::u
    return self.uglySide.call('ritual_get_8QCVertex1u')

  @v.GET
  def _getV(self) -> float:
    """
    Reads Qt's data member 'float QCVertex::v'.
    """
    #  reads the data member float QCVertex::v
    return self.uglySide.call('ritual_get_8QCVertex1v')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCVertex::x'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float QCVertex::x
    self.uglySide.call('ritual_set_8QCVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCVertex::y'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float QCVertex::y
    self.uglySide.call('ritual_set_8QCVertex1y', value)

  @u.SET
  def _setU(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCVertex::u'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('u', value, int, float)
    #  writes the data member float QCVertex::u
    self.uglySide.call('ritual_set_8QCVertex1u', value)

  @v.SET
  def _setV(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCVertex::v'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('v', value, int, float)
    #  writes the data member float QCVertex::v
    self.uglySide.call('ritual_set_8QCVertex1v', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCVertex:
    """
    Gives a new QCVertex made by Qt's copy constructor: a C++ QCVertex of its
    own, which Python owns, holding what this one holds.
    """
    return QCVertex(self)

  def __deepcopy__(self, memo: dict) -> QCVertex:
    """As '__copy__': C++ copies a QCVertex whole."""
    return QCVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCVertex::QCVertex()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcvertex.html#QCVertex
    """
    #  QCVertex::QCVertex()
    self._noteCreation(QCVertex, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN8QCVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCVertex) -> None:
    """
    Notes what was given, for Qt's 'QCVertex::QCVertex(const QCVertex
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcvertex.html#QCVertex

    Parameters
    ----------

    other : QCVertex
      Passed on as a value: Qt reads the C++ QCVertex, which stays Python's
      own.
    """
    #  QCVertex::QCVertex(const QCVertex &other)
    self._noteCreation(QCVertex, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN8QCVertexC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QCVertex>': the list of QCVertex, which 'QList[QCVertex]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QCVertex.
QList.createSpecialization(
    QCVertex, 'value',
    make='ritual_list_make_QCVertex',
    add='ritual_list_add_QCVertex',
    size='ritual_list_size_QCVertex',
    at='ritual_list_at_QCVertex',
    drop='ritual_list_drop_QCVertex',
)
