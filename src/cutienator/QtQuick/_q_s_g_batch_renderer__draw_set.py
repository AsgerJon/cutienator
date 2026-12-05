"""
QSGBatchRenderer::DrawSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::DrawSet to be private: it declares the class in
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


class DrawSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::DrawSet: a plain Python object
  standing in front of one C++ QSGBatchRenderer::DrawSet.

  C++ hands a QSGBatchRenderer::DrawSet around as a copy, so every C++
  QSGBatchRenderer::DrawSet behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::DrawSet yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::DrawSet that Python can read are attributes, 4 in all:
  'vertices', 'zorders', 'indices', 'indexCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::DrawSet::~DrawSet()': the destructor: Python
    removes its C++ QSGBatchRenderer::DrawSet by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::DrawSet is created at the first use, not by
    'QSGBatchRenderer::DrawSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::DrawSet back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::DrawSet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::DrawSet'

  #  Qt's '~QSGBatchRenderer::DrawSet()'. Naming it makes this a value class:
  #  Python owns every C++ QSGBatchRenderer::DrawSet behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer7DrawSetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::DrawSet, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  vertices = Field()
  zorders = Field()
  indices = Field()
  indexCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertices.GET
  def _getVertices(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::DrawSet::vertices'.
    """
    #  reads the data member int QSGBatchRenderer::DrawSet::vertices
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7DrawSet8vertices',
    )

  @zorders.GET
  def _getZorders(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::DrawSet::zorders'.
    """
    #  reads the data member int QSGBatchRenderer::DrawSet::zorders
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7DrawSet7zorders',
    )

  @indices.GET
  def _getIndices(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::DrawSet::indices'.
    """
    #  reads the data member int QSGBatchRenderer::DrawSet::indices
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7DrawSet7indices',
    )

  @indexCount.GET
  def _getIndexCount(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::DrawSet::indexCount'.
    """
    #  reads the data member int QSGBatchRenderer::DrawSet::indexCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7DrawSet10indexCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vertices.SET
  def _setVertices(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::DrawSet::vertices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vertices', value, int)
    #  writes the data member int QSGBatchRenderer::DrawSet::vertices
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7DrawSet8vertices', value,
    )

  @zorders.SET
  def _setZorders(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::DrawSet::zorders'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('zorders', value, int)
    #  writes the data member int QSGBatchRenderer::DrawSet::zorders
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7DrawSet7zorders', value,
    )

  @indices.SET
  def _setIndices(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::DrawSet::indices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indices', value, int)
    #  writes the data member int QSGBatchRenderer::DrawSet::indices
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7DrawSet7indices', value,
    )

  @indexCount.SET
  def _setIndexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::DrawSet::indexCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexCount', value, int)
    #  writes the data member int QSGBatchRenderer::DrawSet::indexCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7DrawSet10indexCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DrawSet:
    """
    Gives a new QSGBatchRenderer::DrawSet made by Qt's copy constructor: a
    C++ QSGBatchRenderer::DrawSet of its own, which Python owns, holding what
    this one holds.
    """
    return DrawSet(self)

  def __deepcopy__(self, memo: dict) -> DrawSet:
    """As '__copy__': C++ copies a QSGBatchRenderer::DrawSet whole."""
    return DrawSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int, int)
  def __init__(self, v: int, z: int, i: int) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::DrawSet::DrawSet(int v,
    int z, int i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-drawset.html#DrawSet

    Parameters
    ----------

    v : int
      Passed on as it is.

    z : int
      Passed on as it is.

    i : int
      Passed on as it is.
    """
    #  QSGBatchRenderer::DrawSet::DrawSet(int v, int z, int i)
    self._noteCreation(DrawSet, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer7DrawSetC1Eiii', v, z, i,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::DrawSet::DrawSet()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-drawset.html#DrawSet
    """
    #  QSGBatchRenderer::DrawSet::DrawSet()
    self._noteCreation(DrawSet, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer7DrawSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DrawSet) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::DrawSet::DrawSet(const
    QSGBatchRenderer::DrawSet &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-drawset.html#DrawSet

    Parameters
    ----------

    other : DrawSet
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::DrawSet, which
      stays Python's own.
    """
    #  QSGBatchRenderer::DrawSet::DrawSet(const QSGBatchRenderer::DrawSet
    #      &other)
    self._noteCreation(DrawSet, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer7DrawSetC1ERKS0_',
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
