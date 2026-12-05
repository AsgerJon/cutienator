"""
QSSGMesh::MeshVertexStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMesh::MeshVertexStream to be private: it declares the class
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class MeshVertexStream(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMesh::MeshVertexStream: a plain Python object
  standing in front of one C++ QSSGMesh::MeshVertexStream.

  C++ hands a QSSGMesh::MeshVertexStream around as a copy, so every C++
  QSSGMesh::MeshVertexStream behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGMesh::MeshVertexStream yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGMesh::MeshVertexStream that Python can read are attributes, 3 in all:
  'data', 'elementSize', 'stride'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMesh::MeshVertexStream::~MeshVertexStream()': the destructor:
    Python removes its C++ QSSGMesh::MeshVertexStream by it, and has no other
    use for it.
  - Qt's 'writes the data member const void *
    QSSGMesh::MeshVertexStream::data': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGMesh::MeshVertexStream is created at the first use, not by
    'QSSGMesh::MeshVertexStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMesh::MeshVertexStream back gives a copy the
    ritual made for Python, in a new cute QSSGMesh::MeshVertexStream.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMesh::MeshVertexStream'

  #  Qt's '~QSSGMesh::MeshVertexStream()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGMesh::MeshVertexStream behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QSSGMesh16MeshVertexStreamD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMesh::MeshVertexStream, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  data = Field()
  elementSize = Field()
  stride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QSSGMesh::MeshVertexStream::data'.
    """
    #  reads the data member const void * QSSGMesh::MeshVertexStream::data
    return self.uglySide.call('ritual_get_8QSSGMesh16MeshVertexStream4data')

  @elementSize.GET
  def _getElementSize(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGMesh::MeshVertexStream::elementSize'.
    """
    #  reads the data member size_t QSSGMesh::MeshVertexStream::elementSize
    return self.uglySide.call(
        'ritual_get_8QSSGMesh16MeshVertexStream11elementSize',
    )

  @stride.GET
  def _getStride(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGMesh::MeshVertexStream::stride'.
    """
    #  reads the data member size_t QSSGMesh::MeshVertexStream::stride
    return self.uglySide.call(
        'ritual_get_8QSSGMesh16MeshVertexStream6stride',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elementSize.SET
  def _setElementSize(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGMesh::MeshVertexStream::elementSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('elementSize', value, int)
    #  writes the data member size_t QSSGMesh::MeshVertexStream::elementSize
    self.uglySide.call(
        'ritual_set_8QSSGMesh16MeshVertexStream11elementSize', value,
    )

  @stride.SET
  def _setStride(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGMesh::MeshVertexStream::stride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stride', value, int)
    #  writes the data member size_t QSSGMesh::MeshVertexStream::stride
    self.uglySide.call(
        'ritual_set_8QSSGMesh16MeshVertexStream6stride', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MeshVertexStream:
    """
    Gives a new QSSGMesh::MeshVertexStream made by Qt's copy constructor: a
    C++ QSSGMesh::MeshVertexStream of its own, which Python owns, holding
    what this one holds.
    """
    return MeshVertexStream(self)

  def __deepcopy__(self, memo: dict) -> MeshVertexStream:
    """As '__copy__': C++ copies a QSSGMesh::MeshVertexStream whole."""
    return MeshVertexStream(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::MeshVertexStream::MeshVertexStream()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshvertexstream.html#MeshVertexStream
    """
    #  QSSGMesh::MeshVertexStream::MeshVertexStream()
    self._noteCreation(MeshVertexStream, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh16MeshVertexStreamC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MeshVertexStream) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::MeshVertexStream::MeshVertexStream(const
    QSSGMesh::MeshVertexStream &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshvertexstream.html#MeshVertexStream

    Parameters
    ----------

    other : MeshVertexStream
      Passed on as a value: Qt reads the C++ QSSGMesh::MeshVertexStream,
      which stays Python's own.
    """
    #  QSSGMesh::MeshVertexStream::MeshVertexStream(const
    #      QSSGMesh::MeshVertexStream &other)
    self._noteCreation(MeshVertexStream, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh16MeshVertexStreamC1ERKS0_',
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
