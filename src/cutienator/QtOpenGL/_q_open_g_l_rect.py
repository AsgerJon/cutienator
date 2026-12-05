"""
QOpenGLRect binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopengl2pexvertexarray_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLRect to be private: it declares the class in a header it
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
  from ..QtCore import QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']


class QOpenGLRect(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLRect: a plain Python object standing in front
  of one C++ QOpenGLRect.

  C++ hands a QOpenGLRect around as a copy, so every C++ QOpenGLRect behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QOpenGLRect yet. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QOpenGLRect that Python can read
  are attributes, 4 in all: 'left', 'top', 'right', 'bottom'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRectF QOpenGLRect::operator QRectF() const': an operator Python
    has no name for.
  - Qt's 'QOpenGLRect::~QOpenGLRect()': the destructor: Python removes its
    C++ QOpenGLRect by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLRect is created at the first use, not by
    'QOpenGLRect(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLRect back gives a copy the ritual made for
    Python, in a new cute QOpenGLRect.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLRect'

  #  What C++ makes a QOpenGLRect of, unasked, where a QOpenGLRect is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QOpenGLRect is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QRectF',)

  #  Qt's '~QOpenGLRect()'. Naming it makes this a value class: Python owns
  #  every C++ QOpenGLRect behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QOpenGLRectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLRect, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  left = Field()
  top = Field()
  right = Field()
  bottom = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.GET
  def _getLeft(self) -> float:
    """
    Reads Qt's data member 'GLfloat QOpenGLRect::left'.
    """
    #  reads the data member GLfloat QOpenGLRect::left
    return self.uglySide.call('ritual_get_11QOpenGLRect4left')

  @top.GET
  def _getTop(self) -> float:
    """
    Reads Qt's data member 'GLfloat QOpenGLRect::top'.
    """
    #  reads the data member GLfloat QOpenGLRect::top
    return self.uglySide.call('ritual_get_11QOpenGLRect3top')

  @right.GET
  def _getRight(self) -> float:
    """
    Reads Qt's data member 'GLfloat QOpenGLRect::right'.
    """
    #  reads the data member GLfloat QOpenGLRect::right
    return self.uglySide.call('ritual_get_11QOpenGLRect5right')

  @bottom.GET
  def _getBottom(self) -> float:
    """
    Reads Qt's data member 'GLfloat QOpenGLRect::bottom'.
    """
    #  reads the data member GLfloat QOpenGLRect::bottom
    return self.uglySide.call('ritual_get_11QOpenGLRect6bottom')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.SET
  def _setLeft(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat QOpenGLRect::left'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('left', value, int, float)
    #  writes the data member GLfloat QOpenGLRect::left
    self.uglySide.call('ritual_set_11QOpenGLRect4left', value)

  @top.SET
  def _setTop(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat QOpenGLRect::top'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('top', value, int, float)
    #  writes the data member GLfloat QOpenGLRect::top
    self.uglySide.call('ritual_set_11QOpenGLRect3top', value)

  @right.SET
  def _setRight(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat QOpenGLRect::right'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('right', value, int, float)
    #  writes the data member GLfloat QOpenGLRect::right
    self.uglySide.call('ritual_set_11QOpenGLRect5right', value)

  @bottom.SET
  def _setBottom(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat QOpenGLRect::bottom'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottom', value, int, float)
    #  writes the data member GLfloat QOpenGLRect::bottom
    self.uglySide.call('ritual_set_11QOpenGLRect6bottom', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLRect:
    """
    Gives a new QOpenGLRect made by Qt's copy constructor: a C++ QOpenGLRect
    of its own, which Python owns, holding what this one holds.
    """
    return QOpenGLRect(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLRect:
    """As '__copy__': C++ copies a QOpenGLRect whole."""
    return QOpenGLRect(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRectF)
  def __init__(self, r: QRectF) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLRect::QOpenGLRect(const QRectF
    &r)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglrect.html#QOpenGLRect

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  QOpenGLRect::QOpenGLRect(const QRectF &r)
    self._noteCreation(QOpenGLRect, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN11QOpenGLRectC1ERK6QRectF', self._valueOf(r),
    ))

  @overload(float, float, float, float)
  def __init__(self, l: float, t: float, r: float, b: float) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLRect::QOpenGLRect(GLfloat l,
    GLfloat t, GLfloat r, GLfloat b)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglrect.html#QOpenGLRect

    Parameters
    ----------

    l : float
      Passed on as it is.

    t : float
      Passed on as it is.

    r : float
      Passed on as it is.

    b : float
      Passed on as it is.
    """
    #  QOpenGLRect::QOpenGLRect(GLfloat l, GLfloat t, GLfloat r, GLfloat b)
    self._noteCreation(QOpenGLRect, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN11QOpenGLRectC1Effff', l, t, r, b,
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLRect) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLRect::QOpenGLRect(const
    QOpenGLRect &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopenglrect.html#QOpenGLRect

    Parameters
    ----------

    other : QOpenGLRect
      Passed on as a value: Qt reads the C++ QOpenGLRect, which stays
      Python's own.
    """
    #  QOpenGLRect::QOpenGLRect(const QOpenGLRect &other)
    self._noteCreation(QOpenGLRect, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN11QOpenGLRectC1ERKS_', self._valueOf(other),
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
