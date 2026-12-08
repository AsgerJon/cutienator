"""
QPathVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPathVertex to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']


class QPathVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPathVertex: a plain Python object standing in front
  of one C++ QPathVertex.

  C++ hands a QPathVertex around as a copy, so every C++ QPathVertex behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPathVertex yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QPathVertex that Python can read
  are attributes, 3 in all: 'edge', 'x', 'y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPointF QPathVertex::operator QPointF() const': an operator Python
    has no name for.
  - Qt's 'QPathVertex::~QPathVertex()': the destructor: Python removes its
    C++ QPathVertex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPathVertex is created at the first use, not by
    'QPathVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPathVertex back gives a copy the ritual made for
    Python, in a new cute QPathVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPathVertex'

  #  What C++ makes a QPathVertex of, unasked, where a QPathVertex is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QPathVertex is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QPointF',)

  #  Qt's '~QPathVertex()'. Naming it makes this a value class: Python owns
  #  every C++ QPathVertex behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QPathVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPathVertex, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  edge = Field()
  x = Field()
  y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @edge.GET
  def _getEdge(self) -> int:
    """
    Reads Qt's data member 'int QPathVertex::edge'.
    """
    #  reads the data member int QPathVertex::edge
    return self.uglySide.call('ritual_get_11QPathVertex4edge')

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QPathVertex::x'.
    """
    #  reads the data member qreal QPathVertex::x
    return self.uglySide.call('ritual_get_11QPathVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QPathVertex::y'.
    """
    #  reads the data member qreal QPathVertex::y
    return self.uglySide.call('ritual_get_11QPathVertex1y')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @edge.SET
  def _setEdge(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPathVertex::edge'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('edge', value, int)
    #  writes the data member int QPathVertex::edge
    self.uglySide.call('ritual_set_11QPathVertex4edge', value)

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPathVertex::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QPathVertex::x
    self.uglySide.call('ritual_set_11QPathVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPathVertex::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QPathVertex::y
    self.uglySide.call('ritual_set_11QPathVertex1y', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPathVertex:
    """
    Gives a new QPathVertex made by Qt's copy constructor: a C++ QPathVertex
    of its own, which Python owns, holding what this one holds.
    """
    return QPathVertex(self)

  def __deepcopy__(self, memo: dict) -> QPathVertex:
    """As '__copy__': C++ copies a QPathVertex whole."""
    return QPathVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QPointF)
  @overload(QPointF, int)
  def __init__(self, p: Optional[QPointF] = None, e: int = -1) -> None:
    """
    Notes what was given, for Qt's 'QPathVertex::QPathVertex(const QPointF
    &p, int e)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpathvertex.html#QPathVertex

    Parameters
    ----------

    p : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    e : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QPathVertex::QPathVertex(const QPointF &p, int e)
    if p is None:
      from ..QtCore import QPointF
      p = QPointF()
    self._noteCreation(QPathVertex, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPathVertexC1ERK7QPointFi',
        self._valueOf(p, 'QPointF'), e,
    ))

  @overload(THIS)
  def __init__(self, other: QPathVertex) -> None:
    """
    Notes what was given, for Qt's 'QPathVertex::QPathVertex(const
    QPathVertex &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpathvertex.html#QPathVertex

    Parameters
    ----------

    other : QPathVertex
      Passed on as a value: Qt reads the C++ QPathVertex, which stays
      Python's own.
    """
    #  QPathVertex::QPathVertex(const QPathVertex &other)
    self._noteCreation(QPathVertex, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPathVertexC1ERKS_', self._valueOf(other),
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
