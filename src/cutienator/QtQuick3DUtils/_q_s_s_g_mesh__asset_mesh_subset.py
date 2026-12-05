"""
QSSGMesh::AssetMeshSubset binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMesh::AssetMeshSubset to be private: it declares the class in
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
from ..QtCore import QList
from . import QSSGMesh


class AssetMeshSubset(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMesh::AssetMeshSubset: a plain Python object
  standing in front of one C++ QSSGMesh::AssetMeshSubset.

  C++ hands a QSSGMesh::AssetMeshSubset around as a copy, so every C++
  QSSGMesh::AssetMeshSubset behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGMesh::AssetMeshSubset yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGMesh::AssetMeshSubset that Python can read are attributes, 7 in all:
  'name', 'count', 'offset', 'boundsPositionEntryIndex', 'lightmapWidth',
  'lightmapHeight', 'lods'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMesh::AssetMeshSubset::~AssetMeshSubset()': the destructor:
    Python removes its C++ QSSGMesh::AssetMeshSubset by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QSSGMesh::AssetMeshSubset is created at the first use, not by
    'QSSGMesh::AssetMeshSubset(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMesh::AssetMeshSubset back gives a copy the
    ritual made for Python, in a new cute QSSGMesh::AssetMeshSubset.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMesh::AssetMeshSubset'

  #  Qt's '~QSSGMesh::AssetMeshSubset()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGMesh::AssetMeshSubset behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QSSGMesh15AssetMeshSubsetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMesh::AssetMeshSubset, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  count = Field()
  offset = Field()
  boundsPositionEntryIndex = Field()
  lightmapWidth = Field()
  lightmapHeight = Field()
  lods = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSSGMesh::AssetMeshSubset::name'.
    """
    #  reads the data member QString QSSGMesh::AssetMeshSubset::name
    return self.uglySide.call('ritual_get_8QSSGMesh15AssetMeshSubset4name')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGMesh::AssetMeshSubset::count'.
    """
    #  reads the data member quint32 QSSGMesh::AssetMeshSubset::count
    return self.uglySide.call('ritual_get_8QSSGMesh15AssetMeshSubset5count')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGMesh::AssetMeshSubset::offset'.
    """
    #  reads the data member quint32 QSSGMesh::AssetMeshSubset::offset
    return self.uglySide.call('ritual_get_8QSSGMesh15AssetMeshSubset6offset')

  @boundsPositionEntryIndex.GET
  def _getBoundsPositionEntryIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGMesh::AssetMeshSubset::boundsPositionEntryIndex'.
    """
    #  reads the data member quint32
    #      QSSGMesh::AssetMeshSubset::boundsPositionEntryIndex
    return self.uglySide.call(
        'ritual_get_8QSSGMesh15AssetMeshSubset24boundsPositionEntryIndex',
    )

  @lightmapWidth.GET
  def _getLightmapWidth(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGMesh::AssetMeshSubset::lightmapWidth'.
    """
    #  reads the data member quint32 QSSGMesh::AssetMeshSubset::lightmapWidth
    return self.uglySide.call(
        'ritual_get_8QSSGMesh15AssetMeshSubset13lightmapWidth',
    )

  @lightmapHeight.GET
  def _getLightmapHeight(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGMesh::AssetMeshSubset::lightmapHeight'.
    """
    #  reads the data member quint32
    #      QSSGMesh::AssetMeshSubset::lightmapHeight
    return self.uglySide.call(
        'ritual_get_8QSSGMesh15AssetMeshSubset14lightmapHeight',
    )

  @lods.GET
  def _getLods(self) -> QList[QSSGMesh.Mesh.Lod]:
    """
    Reads Qt's data member 'QVector<QSSGMesh::Mesh::Lod>
    QSSGMesh::AssetMeshSubset::lods' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGMesh::AssetMeshSubset. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<Mesh::Lod>
    #      QSSGMesh::AssetMeshSubset::lods
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh15AssetMeshSubset4lods',
    )
    return QList[QSSGMesh.Mesh.Lod]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGMesh::AssetMeshSubset::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSSGMesh::AssetMeshSubset::name
    self.uglySide.call('ritual_set_8QSSGMesh15AssetMeshSubset4name', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGMesh::AssetMeshSubset::count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member quint32 QSSGMesh::AssetMeshSubset::count
    self.uglySide.call('ritual_set_8QSSGMesh15AssetMeshSubset5count', value)

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGMesh::AssetMeshSubset::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint32 QSSGMesh::AssetMeshSubset::offset
    self.uglySide.call('ritual_set_8QSSGMesh15AssetMeshSubset6offset', value)

  @boundsPositionEntryIndex.SET
  def _setBoundsPositionEntryIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGMesh::AssetMeshSubset::boundsPositionEntryIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('boundsPositionEntryIndex', value, int)
    #  writes the data member quint32
    #      QSSGMesh::AssetMeshSubset::boundsPositionEntryIndex
    self.uglySide.call(
        'ritual_set_8QSSGMesh15AssetMeshSubset24boundsPositionEntryIndex',
        value,
    )

  @lightmapWidth.SET
  def _setLightmapWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGMesh::AssetMeshSubset::lightmapWidth'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightmapWidth', value, int)
    #  writes the data member quint32
    #      QSSGMesh::AssetMeshSubset::lightmapWidth
    self.uglySide.call(
        'ritual_set_8QSSGMesh15AssetMeshSubset13lightmapWidth', value,
    )

  @lightmapHeight.SET
  def _setLightmapHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGMesh::AssetMeshSubset::lightmapHeight'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightmapHeight', value, int)
    #  writes the data member quint32
    #      QSSGMesh::AssetMeshSubset::lightmapHeight
    self.uglySide.call(
        'ritual_set_8QSSGMesh15AssetMeshSubset14lightmapHeight', value,
    )

  @lods.SET
  def _setLods(self, value: QList[QSSGMesh.Mesh.Lod]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGMesh::Mesh::Lod>
    QSSGMesh::AssetMeshSubset::lods'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGMesh.Mesh.Lod](value)
    if not isinstance(value, QList[QSSGMesh.Mesh.Lod]):
      raise TypeException('lods', value, QList[QSSGMesh.Mesh.Lod])
    #  writes the data member QVector<Mesh::Lod>
    #      QSSGMesh::AssetMeshSubset::lods
    self.uglySide.call(
        'ritual_set_8QSSGMesh15AssetMeshSubset4lods', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AssetMeshSubset:
    """
    Gives a new QSSGMesh::AssetMeshSubset made by Qt's copy constructor: a
    C++ QSSGMesh::AssetMeshSubset of its own, which Python owns, holding what
    this one holds.
    """
    return AssetMeshSubset(self)

  def __deepcopy__(self, memo: dict) -> AssetMeshSubset:
    """As '__copy__': C++ copies a QSSGMesh::AssetMeshSubset whole."""
    return AssetMeshSubset(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::AssetMeshSubset::AssetMeshSubset()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-assetmeshsubset.html#AssetMeshSubset
    """
    #  QSSGMesh::AssetMeshSubset::AssetMeshSubset()
    self._noteCreation(AssetMeshSubset, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh15AssetMeshSubsetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AssetMeshSubset) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::AssetMeshSubset::AssetMeshSubset(const
    QSSGMesh::AssetMeshSubset &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-assetmeshsubset.html#AssetMeshSubset

    Parameters
    ----------

    other : AssetMeshSubset
      Passed on as a value: Qt reads the C++ QSSGMesh::AssetMeshSubset, which
      stays Python's own.
    """
    #  QSSGMesh::AssetMeshSubset::AssetMeshSubset(const
    #      QSSGMesh::AssetMeshSubset &other)
    self._noteCreation(AssetMeshSubset, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh15AssetMeshSubsetC1ERKS0_',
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


#  Qt's 'QList<QSSGMesh::AssetMeshSubset>': the list of
#  QSSGMesh::AssetMeshSubset, which 'QList[AssetMeshSubset]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QSSGMesh::AssetMeshSubset.
QList.createSpecialization(
    AssetMeshSubset, 'value',
    make='ritual_list_make_QSSGMesh__AssetMeshSubset',
    add='ritual_list_add_QSSGMesh__AssetMeshSubset',
    size='ritual_list_size_QSSGMesh__AssetMeshSubset',
    at='ritual_list_at_QSSGMesh__AssetMeshSubset',
    drop='ritual_list_drop_QSSGMesh__AssetMeshSubset',
)
