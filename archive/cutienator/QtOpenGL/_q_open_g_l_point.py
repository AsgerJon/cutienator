"""
QOpenGLPoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopengl2pexvertexarray_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLPoint to be private: it declares the class in a header it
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLPoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLPoint: a plain Python object standing in front
  of one C++ QOpenGLPoint.

  C++ hands a QOpenGLPoint around as a copy, so every C++ QOpenGLPoint behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QOpenGLPoint yet. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QOpenGLPoint that Python can
  read are attributes, 2 in all: 'x', 'y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPointF QOpenGLPoint::operator QPointF()': an operator Python has
    no name for.
  - Qt's 'QPointF QOpenGLPoint::operator QPointF() const': an operator Python
    has no name for.
  - Qt's 'QOpenGLPoint::~QOpenGLPoint()': the destructor: Python removes its
    C++ QOpenGLPoint by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLPoint is created at the first use, not by
    'QOpenGLPoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLPoint back gives a copy the ritual made for
    Python, in a new cute QOpenGLPoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLPoint'

  #  What C++ makes a QOpenGLPoint of, unasked, where a QOpenGLPoint is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QOpenGLPoint is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPointF',)

  #  Qt's '~QOpenGLPoint()'. Naming it makes this a value class: Python owns
  #  every C++ QOpenGLPoint behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QOpenGLPointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLPoint, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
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
    Reads Qt's data member 'GLfloat QOpenGLPoint::x'.
    """
    #  reads the data member GLfloat QOpenGLPoint::x
    return self.uglySide.call('ritual_get_12QOpenGLPoint1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'GLfloat QOpenGLPoint::y'.
    """
    #  reads the data member GLfloat QOpenGLPoint::y
    return self.uglySide.call('ritual_get_12QOpenGLPoint1y')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat QOpenGLPoint::x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member GLfloat QOpenGLPoint::x
    self.uglySide.call('ritual_set_12QOpenGLPoint1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat QOpenGLPoint::y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member GLfloat QOpenGLPoint::y
    self.uglySide.call('ritual_set_12QOpenGLPoint1y', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLPoint:
    """
    Gives a new QOpenGLPoint made by Qt's copy constructor: a C++
    QOpenGLPoint of its own, which Python owns, holding what this one holds.
    """
    return QOpenGLPoint(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLPoint:
    """As '__copy__': C++ copies a QOpenGLPoint whole."""
    return QOpenGLPoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float, float)
  def __init__(self, new_x: float, new_y: float) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLPoint::QOpenGLPoint(GLfloat new_x,
    GLfloat new_y)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglpoint.html#QOpenGLPoint

    Parameters
    ----------

    new_x : float
      Passed on as it is.

    new_y : float
      Passed on as it is.
    """
    #  QOpenGLPoint::QOpenGLPoint(GLfloat new_x, GLfloat new_y)
    self._noteCreation(QOpenGLPoint, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN12QOpenGLPointC1Eff', new_x, new_y,
    ))

  @overload(QPointF)
  def __init__(self, p: QPointF) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLPoint::QOpenGLPoint(const QPointF
    &p)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglpoint.html#QOpenGLPoint

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QOpenGLPoint::QOpenGLPoint(const QPointF &p)
    self._noteCreation(QOpenGLPoint, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN12QOpenGLPointC1ERK7QPointF',
        self._valueOf(p, 'QPointF'),
    ))

  @overload(NoneType)
  def __init__(self, p: Optional[QPointF]) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLPoint::QOpenGLPoint(const QPointF
    *p)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglpoint.html#QOpenGLPoint

    Parameters
    ----------

    p : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLPoint::QOpenGLPoint(const QPointF *p)
    self._noteCreation(QOpenGLPoint, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN12QOpenGLPointC1EPK7QPointF',
        self._addressOf(p, 'QPointF'),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLPoint) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLPoint::QOpenGLPoint(const
    QOpenGLPoint &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglpoint.html#QOpenGLPoint

    Parameters
    ----------

    other : QOpenGLPoint
      Passed on as a value: Qt reads the C++ QOpenGLPoint, which stays
      Python's own.
    """
    #  QOpenGLPoint::QOpenGLPoint(const QOpenGLPoint &other)
    self._noteCreation(QOpenGLPoint, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN12QOpenGLPointC1ERKS_', self._valueOf(other),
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
