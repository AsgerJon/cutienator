"""
QPolylineSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtriangulator_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPolylineSet to be private: it declares the class in a header it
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


class QPolylineSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPolylineSet: a plain Python object standing in front
  of one C++ QPolylineSet.

  C++ hands a QPolylineSet around as a copy, so every C++ QPolylineSet behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPolylineSet yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QPolylineSet that Python can
  read are attributes, 2 in all: 'vertices', 'indices'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPolylineSet::~QPolylineSet()': the destructor: Python removes its
    C++ QPolylineSet by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPolylineSet is created at the first use, not by
    'QPolylineSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPolylineSet back gives a copy the ritual made for
    Python, in a new cute QPolylineSet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPolylineSet'

  #  Qt's '~QPolylineSet()'. Naming it makes this a value class: Python owns
  #  every C++ QPolylineSet behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QPolylineSetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPolylineSet, each read and written by rituals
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
    Reads Qt's data member 'QList<qreal> QPolylineSet::vertices' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPolylineSet. It keeps this object alive while it is held.
    """
    #  reads the data member QList<qreal> QPolylineSet::vertices
    address = self.uglySide.call('ritual_get_12QPolylineSet8vertices')
    return QList[float]._cuteInside(address, self)

  @indices.GET
  def _getIndices(self) -> QVertexIndexVector:
    """
    Reads Qt's data member 'QVertexIndexVector QPolylineSet::indices' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPolylineSet. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVertexIndexVector QPolylineSet::indices
    address = self.uglySide.call('ritual_get_12QPolylineSet7indices')
    from . import QVertexIndexVector
    return QVertexIndexVector._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertices.SET
  def _setVertices(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QPolylineSet::vertices'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('vertices', value, QList[float])
    #  writes the data member QList<qreal> QPolylineSet::vertices
    self.uglySide.call(
        'ritual_set_12QPolylineSet8vertices', self._valueOf(value),
    )

  @indices.SET
  def _setIndices(self, value: QVertexIndexVector) -> None:
    """
    Writes Qt's data member 'QVertexIndexVector QPolylineSet::indices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVertexIndexVector
    if not isinstance(value, QVertexIndexVector):
      raise TypeException('indices', value, QVertexIndexVector)
    #  writes the data member QVertexIndexVector QPolylineSet::indices
    self.uglySide.call(
        'ritual_set_12QPolylineSet7indices', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPolylineSet:
    """
    Gives a new QPolylineSet made by Qt's copy constructor: a C++
    QPolylineSet of its own, which Python owns, holding what this one holds.
    """
    return QPolylineSet(self)

  def __deepcopy__(self, memo: dict) -> QPolylineSet:
    """As '__copy__': C++ copies a QPolylineSet whole."""
    return QPolylineSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPolylineSet::QPolylineSet()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpolylineset.html#QPolylineSet
    """
    #  QPolylineSet::QPolylineSet()
    self._noteCreation(QPolylineSet, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPolylineSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPolylineSet) -> None:
    """
    Notes what was given, for Qt's 'QPolylineSet::QPolylineSet(const
    QPolylineSet &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpolylineset.html#QPolylineSet

    Parameters
    ----------

    other : QPolylineSet
      Passed on as a value: Qt reads the C++ QPolylineSet, which stays
      Python's own.
    """
    #  QPolylineSet::QPolylineSet(const QPolylineSet &other)
    self._noteCreation(QPolylineSet, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPolylineSetC1ERKS_', self._valueOf(other),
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
