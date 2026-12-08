"""
QSGBatchRenderer::Pt binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Pt to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QMatrix4x4
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']


class Pt(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::Pt: a plain Python object standing
  in front of one C++ QSGBatchRenderer::Pt.

  C++ hands a QSGBatchRenderer::Pt around as a copy, so every C++
  QSGBatchRenderer::Pt behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::Pt that has a ritual and that
  Python can call so far, 2 names in all: 'map', 'set'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::Pt that Python can read are attributes, 2 in all: 'x',
  'y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::Pt::~Pt()': the destructor: Python removes its
    C++ QSGBatchRenderer::Pt by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Pt is created at the first use, not by
    'QSGBatchRenderer::Pt(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::Pt back gives a copy the ritual
    made for Python, in a new cute QSGBatchRenderer::Pt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::Pt'

  #  Qt's '~QSGBatchRenderer::Pt()'. Naming it makes this a value class:
  #  Python owns every C++ QSGBatchRenderer::Pt behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer2PtD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Pt, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  x = Field()
  y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float QSGBatchRenderer::Pt::x'.
    """
    #  reads the data member float QSGBatchRenderer::Pt::x
    return self.uglySide.call('ritual_get_16QSGBatchRenderer2Pt1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float QSGBatchRenderer::Pt::y'.
    """
    #  reads the data member float QSGBatchRenderer::Pt::y
    return self.uglySide.call('ritual_get_16QSGBatchRenderer2Pt1y')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGBatchRenderer::Pt::x'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float QSGBatchRenderer::Pt::x
    self.uglySide.call('ritual_set_16QSGBatchRenderer2Pt1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGBatchRenderer::Pt::y'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float QSGBatchRenderer::Pt::y
    self.uglySide.call('ritual_set_16QSGBatchRenderer2Pt1y', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Pt:
    """
    Gives a new QSGBatchRenderer::Pt made by Qt's copy constructor: a C++
    QSGBatchRenderer::Pt of its own, which Python owns, holding what this one
    holds.
    """
    return Pt(self)

  def __deepcopy__(self, memo: dict) -> Pt:
    """As '__copy__': C++ copies a QSGBatchRenderer::Pt whole."""
    return Pt(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Pt::Pt()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-pt.html#Pt
    """
    #  QSGBatchRenderer::Pt::Pt()
    self._noteCreation(Pt, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer2PtC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Pt) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Pt::Pt(const
    QSGBatchRenderer::Pt &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-pt.html#Pt

    Parameters
    ----------

    other : Pt
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::Pt, which
      stays Python's own.
    """
    #  QSGBatchRenderer::Pt::Pt(const QSGBatchRenderer::Pt &other)
    self._noteCreation(Pt, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer2PtC1ERKS0_',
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

  @overload(QMatrix4x4)
  def map(self, mat: QMatrix4x4) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Pt::map(const QMatrix4x4 &mat)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-pt.html#map

    Parameters
    ----------

    mat : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QSGBatchRenderer::Pt::map(const QMatrix4x4 &mat)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer2Pt3mapERK10QMatrix4x4',
        self._valueOf(mat),
    )

  @overload(float, float)
  def set(self, nx: float, ny: float) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Pt::set(float nx, float ny)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-pt.html#set

    Parameters
    ----------

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.
    """
    #  void QSGBatchRenderer::Pt::set(float nx, float ny)
    self.uglySide.call('ritual_ZN16QSGBatchRenderer2Pt3setEff', nx, ny)
