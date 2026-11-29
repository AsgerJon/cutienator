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

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSSGRenderMesh(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderMesh: a plain Python object standing in
  front of one C++ QSSGRenderMesh.

  What exists
  -----------

  No function of Qt's QSSGRenderMesh yet. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QSSGRenderMesh that Python can read are attributes, 2 in
  all: 'subsets', 'lightmapSizeHint'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderMesh::QSSGRenderMesh(QSSGRenderDrawMode inDrawMode,
    QSSGRenderWinding inWinding)': names the enum 'QSSGRenderDrawMode', whose
    class cannot be named here.
  - Qt's 'reads the data member QSSGRenderDrawMode QSSGRenderMesh::drawMode':
    gives the enum 'QSSGRenderDrawMode', whose class cannot be named here.
  - Qt's 'reads the data member QSSGRenderWinding QSSGRenderMesh::winding':
    gives the enum 'QSSGRenderWinding', whose class cannot be named here.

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
  - Each name of Qt's QSSGRenderMesh that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSSGRenderMesh::QSSGRenderMesh(QSSGRenderDrawMode inDrawMode,
    QSSGRenderWinding inWinding)': names the enum 'QSSGRenderDrawMode', whose
    class cannot be named here.
    """
    raise NotImplementedError(
        "'QSSGRenderMesh.__init__' has no cute function yet. Qt's "
        "'QSSGRenderMesh::QSSGRenderMesh(QSSGRenderDrawMode inDrawMode, "
        "QSSGRenderWinding inWinding)': names the enum "
        "'QSSGRenderDrawMode', whose class cannot be named here.")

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
