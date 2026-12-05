"""
QTriangleSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtriangulator_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTriangleSet to be private: it declares the class in a header it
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


class QTriangleSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTriangleSet: a plain Python object standing in front
  of one C++ QTriangleSet.

  C++ hands a QTriangleSet around as a copy, so every C++ QTriangleSet behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTriangleSet yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTriangleSet that Python can
  read are attributes, 2 in all: 'vertices', 'indices'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTriangleSet::~QTriangleSet()': the destructor: Python removes its
    C++ QTriangleSet by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTriangleSet is created at the first use, not by
    'QTriangleSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTriangleSet back gives a copy the ritual made for
    Python, in a new cute QTriangleSet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTriangleSet'

  #  Qt's '~QTriangleSet()'. Naming it makes this a value class: Python owns
  #  every C++ QTriangleSet behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QTriangleSetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTriangleSet, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  vertices = Field()
  indices = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertices.GET
  def _getVertices(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QTriangleSet::vertices' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTriangleSet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<qreal> QTriangleSet::vertices
    address = self.uglySide.call('ritual_get_12QTriangleSet8vertices')
    return QList[float]._cuteInside(address, self)

  @indices.GET
  def _getIndices(self) -> QVertexIndexVector:
    """
    Reads Qt's data member 'QVertexIndexVector QTriangleSet::indices' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTriangleSet. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVertexIndexVector QTriangleSet::indices
    address = self.uglySide.call('ritual_get_12QTriangleSet7indices')
    from . import QVertexIndexVector
    return QVertexIndexVector._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertices.SET
  def _setVertices(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QTriangleSet::vertices'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('vertices', value, QList[float])
    #  writes the data member QList<qreal> QTriangleSet::vertices
    self.uglySide.call(
        'ritual_set_12QTriangleSet8vertices', self._valueOf(value),
    )

  @indices.SET
  def _setIndices(self, value: QVertexIndexVector) -> None:
    """
    Writes Qt's data member 'QVertexIndexVector QTriangleSet::indices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVertexIndexVector
    if not isinstance(value, QVertexIndexVector):
      raise TypeException('indices', value, QVertexIndexVector)
    #  writes the data member QVertexIndexVector QTriangleSet::indices
    self.uglySide.call(
        'ritual_set_12QTriangleSet7indices', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTriangleSet:
    """
    Gives a new QTriangleSet made by Qt's copy constructor: a C++
    QTriangleSet of its own, which Python owns, holding what this one holds.
    """
    return QTriangleSet(self)

  def __deepcopy__(self, memo: dict) -> QTriangleSet:
    """As '__copy__': C++ copies a QTriangleSet whole."""
    return QTriangleSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTriangleSet::QTriangleSet()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtriangleset.html#QTriangleSet
    """
    #  QTriangleSet::QTriangleSet()
    self._noteCreation(QTriangleSet, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTriangleSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTriangleSet) -> None:
    """
    Notes what was given, for Qt's 'QTriangleSet::QTriangleSet(const
    QTriangleSet &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtriangleset.html#QTriangleSet

    Parameters
    ----------

    other : QTriangleSet
      Passed on as a value: Qt reads the C++ QTriangleSet, which stays
      Python's own.
    """
    #  QTriangleSet::QTriangleSet(const QTriangleSet &other)
    self._noteCreation(QTriangleSet, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTriangleSetC1ERKS_', self._valueOf(other),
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
