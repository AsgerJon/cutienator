"""
QSSGRenderMesh binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermesh_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderMesh to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QSet
from ..QtQuick3DUtils import QSSGRenderDrawMode, QSSGRenderWinding


class QSSGRenderMesh(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderMesh: a plain Python object standing in
  front of one C++ QSSGRenderMesh.

  What exists
  -----------

  No function of Qt's QSSGRenderMesh yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSSGRenderMesh that Python
  can read are attributes, 4 in all: 'subsets', 'drawMode', 'winding',
  'lightmapSizeHint'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 3 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderMesh is created at the first use, not by
    'QSSGRenderMesh(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderMesh.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderMesh'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderMesh, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  subsets = Field()
  drawMode = Field()
  winding = Field()
  lightmapSizeHint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subsets.GET
  def _getSubsets(self) -> QList[QSSGRenderSubset]:
    """
    Reads Qt's data member 'QVector<QSSGRenderSubset>
    QSSGRenderMesh::subsets' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderMesh. It
    keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderSubset>
    #      QSSGRenderMesh::subsets
    address = self.uglySide.call('ritual_get_14QSSGRenderMesh7subsets')
    from . import QSSGRenderSubset
    return QList[QSSGRenderSubset]._cuteInside(address, self)

  @drawMode.GET
  def _getDrawMode(self) -> QSSGRenderDrawMode:
    """
    Reads Qt's data member 'QSSGRenderDrawMode QSSGRenderMesh::drawMode'.
    """
    #  reads the data member QSSGRenderDrawMode QSSGRenderMesh::drawMode
    return QSSGRenderDrawMode(self.uglySide.call(
        'ritual_get_14QSSGRenderMesh8drawMode',
    ))

  @winding.GET
  def _getWinding(self) -> QSSGRenderWinding:
    """
    Reads Qt's data member 'QSSGRenderWinding QSSGRenderMesh::winding'.
    """
    #  reads the data member QSSGRenderWinding QSSGRenderMesh::winding
    return QSSGRenderWinding(self.uglySide.call(
        'ritual_get_14QSSGRenderMesh7winding',
    ))

  @lightmapSizeHint.GET
  def _getLightmapSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSSGRenderMesh::lightmapSizeHint' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderMesh. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QSSGRenderMesh::lightmapSizeHint
    address = self.uglySide.call(
        'ritual_get_14QSSGRenderMesh16lightmapSizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subsets.SET
  def _setSubsets(self, value: QList[QSSGRenderSubset]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderSubset>
    QSSGRenderMesh::subsets'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRenderSubset
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderSubset](value)
    if not isinstance(value, QList[QSSGRenderSubset]):
      raise TypeException('subsets', value, QList[QSSGRenderSubset])
    #  writes the data member QVector<QSSGRenderSubset>
    #      QSSGRenderMesh::subsets
    self.uglySide.call(
        'ritual_set_14QSSGRenderMesh7subsets', self._valueOf(value),
    )

  @drawMode.SET
  def _setDrawMode(self, value: QSSGRenderDrawMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderDrawMode QSSGRenderMesh::drawMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDrawMode):
      raise TypeException('drawMode', value, QSSGRenderDrawMode)
    #  writes the data member QSSGRenderDrawMode QSSGRenderMesh::drawMode
    self.uglySide.call('ritual_set_14QSSGRenderMesh8drawMode', value.value)

  @winding.SET
  def _setWinding(self, value: QSSGRenderWinding) -> None:
    """
    Writes Qt's data member 'QSSGRenderWinding QSSGRenderMesh::winding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderWinding):
      raise TypeException('winding', value, QSSGRenderWinding)
    #  writes the data member QSSGRenderWinding QSSGRenderMesh::winding
    self.uglySide.call('ritual_set_14QSSGRenderMesh7winding', value.value)

  @lightmapSizeHint.SET
  def _setLightmapSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSSGRenderMesh::lightmapSizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('lightmapSizeHint', value, QSize)
    #  writes the data member QSize QSSGRenderMesh::lightmapSizeHint
    self.uglySide.call(
        'ritual_set_14QSSGRenderMesh16lightmapSizeHint',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderDrawMode, QSSGRenderWinding)
  def __init__(
      self,
      inDrawMode: QSSGRenderDrawMode,
      inWinding: QSSGRenderWinding,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderMesh::QSSGRenderMesh(QSSGRenderDrawMode inDrawMode,
    QSSGRenderWinding inWinding)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendermesh.html#QSSGRenderMesh

    Parameters
    ----------

    inDrawMode : QSSGRenderDrawMode
      Passed on as its number.

    inWinding : QSSGRenderWinding
      Passed on as its number.
    """
    #  QSSGRenderMesh::QSSGRenderMesh(QSSGRenderDrawMode inDrawMode,
    #      QSSGRenderWinding inWinding)
    self._noteCreation(QSSGRenderMesh, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN14QSSGRenderMeshC1E18QSSGRenderDrawMode17QSSGRenderWindin'
        'g',
        inDrawMode.value, inWinding.value,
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


#  Qt's 'QSet<QSSGRenderMesh *>': the set of QSSGRenderMesh, which
#  'QSet[QSSGRenderMesh]' gives. It is made here, so that there is one as
#  soon as there can be a QSSGRenderMesh.
QSet.createSpecialization(
    QSSGRenderMesh, 'address',
    make='ritual_qset_make_QSSGRenderMesh_ptr',
    add='ritual_qset_add_QSSGRenderMesh_ptr',
    size='ritual_qset_size_QSSGRenderMesh_ptr',
    at='ritual_qset_at_QSSGRenderMesh_ptr',
    drop='ritual_qset_drop_QSSGRenderMesh_ptr',
)
