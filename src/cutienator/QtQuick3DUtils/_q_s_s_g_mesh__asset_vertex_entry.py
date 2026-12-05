"""
QSSGMesh::AssetVertexEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMesh::AssetVertexEntry to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderComponentType


class AssetVertexEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMesh::AssetVertexEntry: a plain Python object
  standing in front of one C++ QSSGMesh::AssetVertexEntry.

  C++ hands a QSSGMesh::AssetVertexEntry around as a copy, so every C++
  QSSGMesh::AssetVertexEntry behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGMesh::AssetVertexEntry yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGMesh::AssetVertexEntry that Python can read are attributes, 5 in all:
  'name', 'data', 'componentType', 'componentCount', 'morphTargetId'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMesh::AssetVertexEntry::~AssetVertexEntry()': the destructor:
    Python removes its C++ QSSGMesh::AssetVertexEntry by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QSSGMesh::AssetVertexEntry is created at the first use, not by
    'QSSGMesh::AssetVertexEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMesh::AssetVertexEntry back gives a copy the
    ritual made for Python, in a new cute QSSGMesh::AssetVertexEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMesh::AssetVertexEntry'

  #  Qt's '~QSSGMesh::AssetVertexEntry()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGMesh::AssetVertexEntry behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QSSGMesh16AssetVertexEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMesh::AssetVertexEntry, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  data = Field()
  componentType = Field()
  componentCount = Field()
  morphTargetId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGMesh::AssetVertexEntry::name' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMesh::AssetVertexEntry. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGMesh::AssetVertexEntry::name
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh16AssetVertexEntry4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGMesh::AssetVertexEntry::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMesh::AssetVertexEntry. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGMesh::AssetVertexEntry::data
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh16AssetVertexEntry4data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @componentType.GET
  def _getComponentType(self) -> QSSGRenderComponentType:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::ComponentType
    QSSGMesh::AssetVertexEntry::componentType'.
    """
    #  reads the data member Mesh::ComponentType
    #      QSSGMesh::AssetVertexEntry::componentType
    return QSSGRenderComponentType(self.uglySide.call(
        'ritual_get_8QSSGMesh16AssetVertexEntry13componentType',
    ))

  @componentCount.GET
  def _getComponentCount(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGMesh::AssetVertexEntry::componentCount'.
    """
    #  reads the data member quint32
    #      QSSGMesh::AssetVertexEntry::componentCount
    return self.uglySide.call(
        'ritual_get_8QSSGMesh16AssetVertexEntry14componentCount',
    )

  @morphTargetId.GET
  def _getMorphTargetId(self) -> int:
    """
    Reads Qt's data member 'qint32
    QSSGMesh::AssetVertexEntry::morphTargetId'.
    """
    #  reads the data member qint32 QSSGMesh::AssetVertexEntry::morphTargetId
    return self.uglySide.call(
        'ritual_get_8QSSGMesh16AssetVertexEntry13morphTargetId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGMesh::AssetVertexEntry::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGMesh::AssetVertexEntry::name
    self.uglySide.call(
        'ritual_set_8QSSGMesh16AssetVertexEntry4name', self._valueOf(value),
    )

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGMesh::AssetVertexEntry::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QSSGMesh::AssetVertexEntry::data
    self.uglySide.call(
        'ritual_set_8QSSGMesh16AssetVertexEntry4data', self._valueOf(value),
    )

  @componentType.SET
  def _setComponentType(self, value: QSSGRenderComponentType) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::ComponentType
    QSSGMesh::AssetVertexEntry::componentType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderComponentType):
      raise TypeException('componentType', value, QSSGRenderComponentType)
    #  writes the data member Mesh::ComponentType
    #      QSSGMesh::AssetVertexEntry::componentType
    self.uglySide.call(
        'ritual_set_8QSSGMesh16AssetVertexEntry13componentType', value.value,
    )

  @componentCount.SET
  def _setComponentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGMesh::AssetVertexEntry::componentCount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentCount', value, int)
    #  writes the data member quint32
    #      QSSGMesh::AssetVertexEntry::componentCount
    self.uglySide.call(
        'ritual_set_8QSSGMesh16AssetVertexEntry14componentCount', value,
    )

  @morphTargetId.SET
  def _setMorphTargetId(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QSSGMesh::AssetVertexEntry::morphTargetId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('morphTargetId', value, int)
    #  writes the data member qint32
    #      QSSGMesh::AssetVertexEntry::morphTargetId
    self.uglySide.call(
        'ritual_set_8QSSGMesh16AssetVertexEntry13morphTargetId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AssetVertexEntry:
    """
    Gives a new QSSGMesh::AssetVertexEntry made by Qt's copy constructor: a
    C++ QSSGMesh::AssetVertexEntry of its own, which Python owns, holding
    what this one holds.
    """
    return AssetVertexEntry(self)

  def __deepcopy__(self, memo: dict) -> AssetVertexEntry:
    """As '__copy__': C++ copies a QSSGMesh::AssetVertexEntry whole."""
    return AssetVertexEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::AssetVertexEntry::AssetVertexEntry()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-assetvertexentry.html#AssetVertexEntry
    """
    #  QSSGMesh::AssetVertexEntry::AssetVertexEntry()
    self._noteCreation(AssetVertexEntry, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh16AssetVertexEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AssetVertexEntry) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::AssetVertexEntry::AssetVertexEntry(const
    QSSGMesh::AssetVertexEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-assetvertexentry.html#AssetVertexEntry

    Parameters
    ----------

    other : AssetVertexEntry
      Passed on as a value: Qt reads the C++ QSSGMesh::AssetVertexEntry,
      which stays Python's own.
    """
    #  QSSGMesh::AssetVertexEntry::AssetVertexEntry(const
    #      QSSGMesh::AssetVertexEntry &other)
    self._noteCreation(AssetVertexEntry, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh16AssetVertexEntryC1ERKS0_',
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


#  Qt's 'QList<QSSGMesh::AssetVertexEntry>': the list of
#  QSSGMesh::AssetVertexEntry, which 'QList[AssetVertexEntry]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QSSGMesh::AssetVertexEntry.
QList.createSpecialization(
    AssetVertexEntry, 'value',
    make='ritual_list_make_QSSGMesh__AssetVertexEntry',
    add='ritual_list_add_QSSGMesh__AssetVertexEntry',
    size='ritual_list_size_QSSGMesh__AssetVertexEntry',
    at='ritual_list_at_QSSGMesh__AssetVertexEntry',
    drop='ritual_list_drop_QSSGMesh__AssetVertexEntry',
)
