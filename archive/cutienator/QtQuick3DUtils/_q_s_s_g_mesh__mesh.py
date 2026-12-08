"""
QSSGMesh::Mesh binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMesh::Mesh to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderComponentType, QSSGRenderDrawMode, QSSGRenderWinding
from . import QSSGMesh

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QIODevice, QString
  from ..QtGui import QMatrix4x4
  from . import QSSGRenderVertexBufferEntry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']
  QMatrix4x4 = WAIT['QMatrix4x4']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Mesh(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMesh::Mesh: a plain Python object standing in
  front of one C++ QSSGMesh::Mesh.

  C++ hands a QSSGMesh::Mesh around as a copy, so every C++ QSSGMesh::Mesh
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGMesh::Mesh that has a ritual and that Python can
  call so far, 13 names in all: 'vertexBuffer', 'indexBuffer',
  'targetBuffer', 'subsets', 'loadMesh', 'fromAssetData', 'fromRuntimeData',
  'isValid', 'drawMode', 'winding', 'save', 'hasLightmapUVChannel',
  'createLightmapUVChannel'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSSGMesh::Mesh that Python can read
  are attributes, 6 in all: 'm_drawMode', 'm_winding', 'm_vertexBuffer',
  'm_indexBuffer', 'm_targetBuffer', 'm_subsets'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMap<quint32, Mesh> QSSGMesh::Mesh::loadAll(QIODevice *device)':
    gives a type Python has no way to take yet.
  - Qt's 'QSSGMesh::Mesh::~Mesh()': the destructor: Python removes its C++
    QSSGMesh::Mesh by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGMesh::Mesh is created at the first use, not by
    'QSSGMesh::Mesh(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMesh::Mesh back gives a copy the ritual made for
    Python, in a new cute QSSGMesh::Mesh.
  - Each name of Qt's QSSGMesh::Mesh that has no cute function yet,
    'loadAll', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QSSGMesh::Mesh, each a class in here as in
  #  C++.

  class IndexBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::IndexBuffer: a plain Python object
    standing in front of one C++ QSSGMesh::Mesh::IndexBuffer.

    C++ hands a QSSGMesh::Mesh::IndexBuffer around as a copy, so every C++
    QSSGMesh::Mesh::IndexBuffer behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::Mesh::IndexBuffer yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMesh::Mesh::IndexBuffer that Python can read are attributes, 2 in
    all: 'componentType', 'data'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::IndexBuffer::~IndexBuffer()': the destructor:
      Python removes its C++ QSSGMesh::Mesh::IndexBuffer by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::IndexBuffer is created at the first use, not by
      'QSSGMesh::Mesh::IndexBuffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::IndexBuffer back gives a copy the
      ritual made for Python, in a new cute QSSGMesh::Mesh::IndexBuffer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::IndexBuffer'

    #  Qt's '~QSSGMesh::Mesh::IndexBuffer()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGMesh::Mesh::IndexBuffer behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh11IndexBufferD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::IndexBuffer, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    componentType = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @componentType.GET
    def _getComponentType(self) -> QSSGRenderComponentType:
      """
      Reads Qt's data member 'QSSGMesh::Mesh::ComponentType
      QSSGMesh::Mesh::IndexBuffer::componentType'.
      """
      #  reads the data member ComponentType
      #      QSSGMesh::Mesh::IndexBuffer::componentType
      return QSSGRenderComponentType(self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh11IndexBuffer13componentType',
      ))

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QSSGMesh::Mesh::IndexBuffer::data'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGMesh::Mesh::IndexBuffer. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QSSGMesh::Mesh::IndexBuffer::data
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh11IndexBuffer4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @componentType.SET
    def _setComponentType(self, value: QSSGRenderComponentType) -> None:
      """
      Writes Qt's data member 'QSSGMesh::Mesh::ComponentType
      QSSGMesh::Mesh::IndexBuffer::componentType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderComponentType):
        raise TypeException('componentType', value, QSSGRenderComponentType)
      #  writes the data member ComponentType
      #      QSSGMesh::Mesh::IndexBuffer::componentType
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh11IndexBuffer13componentType',
          value.value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QSSGMesh::Mesh::IndexBuffer::data'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray QSSGMesh::Mesh::IndexBuffer::data
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh11IndexBuffer4data',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IndexBuffer:
      """
      Gives a new QSSGMesh::Mesh::IndexBuffer made by Qt's copy constructor:
      a C++ QSSGMesh::Mesh::IndexBuffer of its own, which Python owns,
      holding what this one holds.
      """
      return Mesh.IndexBuffer(self)

    def __deepcopy__(self, memo: dict) -> IndexBuffer:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::IndexBuffer whole."""
      return Mesh.IndexBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::IndexBuffer::IndexBuffer()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-indexbuffer.html#IndexBuffer
      """
      #  QSSGMesh::Mesh::IndexBuffer::IndexBuffer()
      self._noteCreation(Mesh.IndexBuffer, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh11IndexBufferC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.IndexBuffer) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::IndexBuffer::IndexBuffer(const
      QSSGMesh::Mesh::IndexBuffer &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-indexbuffer.html#IndexBuffer

      Parameters
      ----------

      other : Mesh.IndexBuffer
        Passed on as a value: Qt reads the C++ QSSGMesh::Mesh::IndexBuffer,
        which stays Python's own.
      """
      #  QSSGMesh::Mesh::IndexBuffer::IndexBuffer(const
      #      QSSGMesh::Mesh::IndexBuffer &other)
      self._noteCreation(Mesh.IndexBuffer, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh11IndexBufferC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Lod(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::Lod: a plain Python object standing
    in front of one C++ QSSGMesh::Mesh::Lod.

    C++ hands a QSSGMesh::Mesh::Lod around as a copy, so every C++
    QSSGMesh::Mesh::Lod behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::Mesh::Lod yet. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QSSGMesh::Mesh::Lod
    that Python can read are attributes, 3 in all: 'count', 'offset',
    'distance'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::Lod::~Lod()': the destructor: Python removes its
      C++ QSSGMesh::Mesh::Lod by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::Lod is created at the first use, not by
      'QSSGMesh::Mesh::Lod(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::Lod back gives a copy the ritual
      made for Python, in a new cute QSSGMesh::Mesh::Lod.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::Lod'

    #  Qt's '~QSSGMesh::Mesh::Lod()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGMesh::Mesh::Lod behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh3LodD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::Lod, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    count = Field()
    offset = Field()
    distance = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGMesh::Mesh::Lod::count'.
      """
      #  reads the data member quint32 QSSGMesh::Mesh::Lod::count
      return self.uglySide.call('ritual_get_8QSSGMesh4Mesh3Lod5count')

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGMesh::Mesh::Lod::offset'.
      """
      #  reads the data member quint32 QSSGMesh::Mesh::Lod::offset
      return self.uglySide.call('ritual_get_8QSSGMesh4Mesh3Lod6offset')

    @distance.GET
    def _getDistance(self) -> float:
      """
      Reads Qt's data member 'float QSSGMesh::Mesh::Lod::distance'.
      """
      #  reads the data member float QSSGMesh::Mesh::Lod::distance
      return self.uglySide.call('ritual_get_8QSSGMesh4Mesh3Lod8distance')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGMesh::Mesh::Lod::count'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member quint32 QSSGMesh::Mesh::Lod::count
      self.uglySide.call('ritual_set_8QSSGMesh4Mesh3Lod5count', value)

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGMesh::Mesh::Lod::offset'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32 QSSGMesh::Mesh::Lod::offset
      self.uglySide.call('ritual_set_8QSSGMesh4Mesh3Lod6offset', value)

    @distance.SET
    def _setDistance(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGMesh::Mesh::Lod::distance'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('distance', value, int, float)
      #  writes the data member float QSSGMesh::Mesh::Lod::distance
      self.uglySide.call('ritual_set_8QSSGMesh4Mesh3Lod8distance', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Lod:
      """
      Gives a new QSSGMesh::Mesh::Lod made by Qt's copy constructor: a C++
      QSSGMesh::Mesh::Lod of its own, which Python owns, holding what this
      one holds.
      """
      return Mesh.Lod(self)

    def __deepcopy__(self, memo: dict) -> Lod:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::Lod whole."""
      return Mesh.Lod(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGMesh::Mesh::Lod::Lod()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh-lod.html#Lod
      """
      #  QSSGMesh::Mesh::Lod::Lod()
      self._noteCreation(Mesh.Lod, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh3LodC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.Lod) -> None:
      """
      Notes what was given, for Qt's 'QSSGMesh::Mesh::Lod::Lod(const
      QSSGMesh::Mesh::Lod &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh-lod.html#Lod

      Parameters
      ----------

      other : Mesh.Lod
        Passed on as a value: Qt reads the C++ QSSGMesh::Mesh::Lod, which
        stays Python's own.
      """
      #  QSSGMesh::Mesh::Lod::Lod(const QSSGMesh::Mesh::Lod &other)
      self._noteCreation(Mesh.Lod, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh3LodC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QSSGMesh::Mesh::Lod>': the list of QSSGMesh::Mesh::Lod,
  #  which 'QList[Lod]' gives. It is made here, so that there is one as soon
  #  as there can be a QSSGMesh::Mesh::Lod.
  QList.createSpecialization(
      Lod, 'value',
      make='ritual_list_make_QSSGMesh__Mesh__Lod',
      add='ritual_list_add_QSSGMesh__Mesh__Lod',
      size='ritual_list_size_QSSGMesh__Mesh__Lod',
      at='ritual_list_at_QSSGMesh__Mesh__Lod',
      drop='ritual_list_drop_QSSGMesh__Mesh__Lod',
  )

  class Subset(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::Subset: a plain Python object
    standing in front of one C++ QSSGMesh::Mesh::Subset.

    C++ hands a QSSGMesh::Mesh::Subset around as a copy, so every C++
    QSSGMesh::Mesh::Subset behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::Mesh::Subset yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMesh::Mesh::Subset that Python can read are attributes, 4 in all:
    'name', 'count', 'offset', 'lightmapSizeHint'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::Subset::~Subset()': the destructor: Python
      removes its C++ QSSGMesh::Mesh::Subset by it, and has no other use for
      it.
    - Qt's 'reads the data member SubsetBounds
      QSSGMesh::Mesh::Subset::bounds': names 'QSSGMesh::Mesh::SubsetBounds',
      which stands beside this class inside 'QSSGMesh::Mesh' and cannot be
      named from here.
    - Qt's 'reads the data member QVector<Lod> QSSGMesh::Mesh::Subset::lods':
      a list of 'QSSGMesh::Mesh::Lod': names 'QSSGMesh::Mesh::Lod', which
      stands beside this class inside 'QSSGMesh::Mesh' and cannot be named
      from here.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::Subset is created at the first use, not by
      'QSSGMesh::Mesh::Subset(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::Subset back gives a copy the ritual
      made for Python, in a new cute QSSGMesh::Mesh::Subset.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::Subset'

    #  Qt's '~QSSGMesh::Mesh::Subset()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGMesh::Mesh::Subset behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh6SubsetD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::Subset, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    count = Field()
    offset = Field()
    lightmapSizeHint = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QSSGMesh::Mesh::Subset::name'.
      """
      #  reads the data member QString QSSGMesh::Mesh::Subset::name
      return self.uglySide.call('ritual_get_8QSSGMesh4Mesh6Subset4name')

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGMesh::Mesh::Subset::count'.
      """
      #  reads the data member quint32 QSSGMesh::Mesh::Subset::count
      return self.uglySide.call('ritual_get_8QSSGMesh4Mesh6Subset5count')

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGMesh::Mesh::Subset::offset'.
      """
      #  reads the data member quint32 QSSGMesh::Mesh::Subset::offset
      return self.uglySide.call('ritual_get_8QSSGMesh4Mesh6Subset6offset')

    @lightmapSizeHint.GET
    def _getLightmapSizeHint(self) -> QSize:
      """
      Reads Qt's data member 'QSize QSSGMesh::Mesh::Subset::lightmapSizeHint'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGMesh::Mesh::Subset. It keeps this object
      alive while it is held.
      """
      #  reads the data member QSize QSSGMesh::Mesh::Subset::lightmapSizeHint
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh6Subset16lightmapSizeHint',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QSSGMesh::Mesh::Subset::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QSSGMesh::Mesh::Subset::name
      self.uglySide.call('ritual_set_8QSSGMesh4Mesh6Subset4name', value)

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGMesh::Mesh::Subset::count'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member quint32 QSSGMesh::Mesh::Subset::count
      self.uglySide.call('ritual_set_8QSSGMesh4Mesh6Subset5count', value)

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGMesh::Mesh::Subset::offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32 QSSGMesh::Mesh::Subset::offset
      self.uglySide.call('ritual_set_8QSSGMesh4Mesh6Subset6offset', value)

    @lightmapSizeHint.SET
    def _setLightmapSizeHint(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGMesh::Mesh::Subset::lightmapSizeHint'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('lightmapSizeHint', value, QSize)
      #  writes the data member QSize
      #      QSSGMesh::Mesh::Subset::lightmapSizeHint
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh6Subset16lightmapSizeHint',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Subset:
      """
      Gives a new QSSGMesh::Mesh::Subset made by Qt's copy constructor: a C++
      QSSGMesh::Mesh::Subset of its own, which Python owns, holding what this
      one holds.
      """
      return Mesh.Subset(self)

    def __deepcopy__(self, memo: dict) -> Subset:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::Subset whole."""
      return Mesh.Subset(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGMesh::Mesh::Subset::Subset()',
      which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh-subset.html#Subset
      """
      #  QSSGMesh::Mesh::Subset::Subset()
      self._noteCreation(Mesh.Subset, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh6SubsetC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.Subset) -> None:
      """
      Notes what was given, for Qt's 'QSSGMesh::Mesh::Subset::Subset(const
      QSSGMesh::Mesh::Subset &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh-subset.html#Subset

      Parameters
      ----------

      other : Mesh.Subset
        Passed on as a value: Qt reads the C++ QSSGMesh::Mesh::Subset, which
        stays Python's own.
      """
      #  QSSGMesh::Mesh::Subset::Subset(const QSSGMesh::Mesh::Subset &other)
      self._noteCreation(Mesh.Subset, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh6SubsetC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QSSGMesh::Mesh::Subset>': the list of
  #  QSSGMesh::Mesh::Subset, which 'QList[Subset]' gives. It is made here, so
  #  that there is one as soon as there can be a QSSGMesh::Mesh::Subset.
  QList.createSpecialization(
      Subset, 'value',
      make='ritual_list_make_QSSGMesh__Mesh__Subset',
      add='ritual_list_add_QSSGMesh__Mesh__Subset',
      size='ritual_list_size_QSSGMesh__Mesh__Subset',
      at='ritual_list_at_QSSGMesh__Mesh__Subset',
      drop='ritual_list_drop_QSSGMesh__Mesh__Subset',
  )

  class SubsetBounds(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::SubsetBounds: a plain Python object
    standing in front of one C++ QSSGMesh::Mesh::SubsetBounds.

    C++ hands a QSSGMesh::Mesh::SubsetBounds around as a copy, so every C++
    QSSGMesh::Mesh::SubsetBounds behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::Mesh::SubsetBounds yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMesh::Mesh::SubsetBounds that Python can read are attributes, 2 in
    all: 'min', 'max'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::SubsetBounds::~SubsetBounds()': the destructor:
      Python removes its C++ QSSGMesh::Mesh::SubsetBounds by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::SubsetBounds is created at the first use, not
      by 'QSSGMesh::Mesh::SubsetBounds(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::SubsetBounds back gives a copy the
      ritual made for Python, in a new cute QSSGMesh::Mesh::SubsetBounds.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::SubsetBounds'

    #  Qt's '~QSSGMesh::Mesh::SubsetBounds()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGMesh::Mesh::SubsetBounds behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh12SubsetBoundsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::SubsetBounds, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    min = Field()
    max = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @min.GET
    def _getMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D QSSGMesh::Mesh::SubsetBounds::min' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGMesh::Mesh::SubsetBounds. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D QSSGMesh::Mesh::SubsetBounds::min
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh12SubsetBounds3min',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @max.GET
    def _getMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D QSSGMesh::Mesh::SubsetBounds::max' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGMesh::Mesh::SubsetBounds. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D QSSGMesh::Mesh::SubsetBounds::max
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh12SubsetBounds3max',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @min.SET
    def _setMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D QSSGMesh::Mesh::SubsetBounds::min'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('min', value, QVector3D)
      #  writes the data member QVector3D QSSGMesh::Mesh::SubsetBounds::min
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh12SubsetBounds3min',
          self._valueOf(value),
      )

    @max.SET
    def _setMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D QSSGMesh::Mesh::SubsetBounds::max'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('max', value, QVector3D)
      #  writes the data member QVector3D QSSGMesh::Mesh::SubsetBounds::max
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh12SubsetBounds3max',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SubsetBounds:
      """
      Gives a new QSSGMesh::Mesh::SubsetBounds made by Qt's copy constructor:
      a C++ QSSGMesh::Mesh::SubsetBounds of its own, which Python owns,
      holding what this one holds.
      """
      return Mesh.SubsetBounds(self)

    def __deepcopy__(self, memo: dict) -> SubsetBounds:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::SubsetBounds whole."""
      return Mesh.SubsetBounds(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::SubsetBounds::SubsetBounds()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-subsetbounds.html#SubsetBounds
      """
      #  QSSGMesh::Mesh::SubsetBounds::SubsetBounds()
      self._noteCreation(Mesh.SubsetBounds, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh12SubsetBoundsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.SubsetBounds) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::SubsetBounds::SubsetBounds(const
      QSSGMesh::Mesh::SubsetBounds &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-subsetbounds.html#SubsetBounds

      Parameters
      ----------

      other : Mesh.SubsetBounds
        Passed on as a value: Qt reads the C++ QSSGMesh::Mesh::SubsetBounds,
        which stays Python's own.
      """
      #  QSSGMesh::Mesh::SubsetBounds::SubsetBounds(const
      #      QSSGMesh::Mesh::SubsetBounds &other)
      self._noteCreation(Mesh.SubsetBounds, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh12SubsetBoundsC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class TargetBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::TargetBuffer: a plain Python object
    standing in front of one C++ QSSGMesh::Mesh::TargetBuffer.

    C++ hands a QSSGMesh::Mesh::TargetBuffer around as a copy, so every C++
    QSSGMesh::Mesh::TargetBuffer behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::Mesh::TargetBuffer yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMesh::Mesh::TargetBuffer that Python can read are attributes, 2 in
    all: 'numTargets', 'data'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::TargetBuffer::~TargetBuffer()': the destructor:
      Python removes its C++ QSSGMesh::Mesh::TargetBuffer by it, and has no
      other use for it.
    - Qt's 'reads the data member QVector<VertexBufferEntry>
      QSSGMesh::Mesh::TargetBuffer::entries': a list of
      'QSSGMesh::Mesh::VertexBufferEntry': names
      'QSSGMesh::Mesh::VertexBufferEntry', which stands beside this class
      inside 'QSSGMesh::Mesh' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::TargetBuffer is created at the first use, not
      by 'QSSGMesh::Mesh::TargetBuffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::TargetBuffer back gives a copy the
      ritual made for Python, in a new cute QSSGMesh::Mesh::TargetBuffer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::TargetBuffer'

    #  Qt's '~QSSGMesh::Mesh::TargetBuffer()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGMesh::Mesh::TargetBuffer behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh12TargetBufferD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::TargetBuffer, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    numTargets = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @numTargets.GET
    def _getNumTargets(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::Mesh::TargetBuffer::numTargets'.
      """
      #  reads the data member quint32
      #      QSSGMesh::Mesh::TargetBuffer::numTargets
      return self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh12TargetBuffer10numTargets',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QSSGMesh::Mesh::TargetBuffer::data'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGMesh::Mesh::TargetBuffer. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QSSGMesh::Mesh::TargetBuffer::data
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh12TargetBuffer4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @numTargets.SET
    def _setNumTargets(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::Mesh::TargetBuffer::numTargets'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('numTargets', value, int)
      #  writes the data member quint32
      #      QSSGMesh::Mesh::TargetBuffer::numTargets
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh12TargetBuffer10numTargets', value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGMesh::Mesh::TargetBuffer::data'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray QSSGMesh::Mesh::TargetBuffer::data
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh12TargetBuffer4data',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TargetBuffer:
      """
      Gives a new QSSGMesh::Mesh::TargetBuffer made by Qt's copy constructor:
      a C++ QSSGMesh::Mesh::TargetBuffer of its own, which Python owns,
      holding what this one holds.
      """
      return Mesh.TargetBuffer(self)

    def __deepcopy__(self, memo: dict) -> TargetBuffer:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::TargetBuffer whole."""
      return Mesh.TargetBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::TargetBuffer::TargetBuffer()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-targetbuffer.html#TargetBuffer
      """
      #  QSSGMesh::Mesh::TargetBuffer::TargetBuffer()
      self._noteCreation(Mesh.TargetBuffer, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh12TargetBufferC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.TargetBuffer) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::TargetBuffer::TargetBuffer(const
      QSSGMesh::Mesh::TargetBuffer &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-targetbuffer.html#TargetBuffer

      Parameters
      ----------

      other : Mesh.TargetBuffer
        Passed on as a value: Qt reads the C++ QSSGMesh::Mesh::TargetBuffer,
        which stays Python's own.
      """
      #  QSSGMesh::Mesh::TargetBuffer::TargetBuffer(const
      #      QSSGMesh::Mesh::TargetBuffer &other)
      self._noteCreation(Mesh.TargetBuffer, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh12TargetBufferC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class VertexBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::VertexBuffer: a plain Python object
    standing in front of one C++ QSSGMesh::Mesh::VertexBuffer.

    C++ hands a QSSGMesh::Mesh::VertexBuffer around as a copy, so every C++
    QSSGMesh::Mesh::VertexBuffer behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::Mesh::VertexBuffer yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMesh::Mesh::VertexBuffer that Python can read are attributes, 2 in
    all: 'stride', 'data'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::VertexBuffer::~VertexBuffer()': the destructor:
      Python removes its C++ QSSGMesh::Mesh::VertexBuffer by it, and has no
      other use for it.
    - Qt's 'reads the data member QVector<VertexBufferEntry>
      QSSGMesh::Mesh::VertexBuffer::entries': a list of
      'QSSGMesh::Mesh::VertexBufferEntry': names
      'QSSGMesh::Mesh::VertexBufferEntry', which stands beside this class
      inside 'QSSGMesh::Mesh' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::VertexBuffer is created at the first use, not
      by 'QSSGMesh::Mesh::VertexBuffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::VertexBuffer back gives a copy the
      ritual made for Python, in a new cute QSSGMesh::Mesh::VertexBuffer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::VertexBuffer'

    #  Qt's '~QSSGMesh::Mesh::VertexBuffer()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGMesh::Mesh::VertexBuffer behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh12VertexBufferD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::VertexBuffer, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    stride = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stride.GET
    def _getStride(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGMesh::Mesh::VertexBuffer::stride'.
      """
      #  reads the data member quint32 QSSGMesh::Mesh::VertexBuffer::stride
      return self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh12VertexBuffer6stride',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QSSGMesh::Mesh::VertexBuffer::data'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGMesh::Mesh::VertexBuffer. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QSSGMesh::Mesh::VertexBuffer::data
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh12VertexBuffer4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stride.SET
    def _setStride(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGMesh::Mesh::VertexBuffer::stride'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stride', value, int)
      #  writes the data member quint32 QSSGMesh::Mesh::VertexBuffer::stride
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh12VertexBuffer6stride', value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGMesh::Mesh::VertexBuffer::data'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray QSSGMesh::Mesh::VertexBuffer::data
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh12VertexBuffer4data',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VertexBuffer:
      """
      Gives a new QSSGMesh::Mesh::VertexBuffer made by Qt's copy constructor:
      a C++ QSSGMesh::Mesh::VertexBuffer of its own, which Python owns,
      holding what this one holds.
      """
      return Mesh.VertexBuffer(self)

    def __deepcopy__(self, memo: dict) -> VertexBuffer:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::VertexBuffer whole."""
      return Mesh.VertexBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::VertexBuffer::VertexBuffer()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-vertexbuffer.html#VertexBuffer
      """
      #  QSSGMesh::Mesh::VertexBuffer::VertexBuffer()
      self._noteCreation(Mesh.VertexBuffer, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh12VertexBufferC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.VertexBuffer) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::VertexBuffer::VertexBuffer(const
      QSSGMesh::Mesh::VertexBuffer &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-vertexbuffer.html#VertexBuffer

      Parameters
      ----------

      other : Mesh.VertexBuffer
        Passed on as a value: Qt reads the C++ QSSGMesh::Mesh::VertexBuffer,
        which stays Python's own.
      """
      #  QSSGMesh::Mesh::VertexBuffer::VertexBuffer(const
      #      QSSGMesh::Mesh::VertexBuffer &other)
      self._noteCreation(Mesh.VertexBuffer, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh12VertexBufferC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class VertexBufferEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::Mesh::VertexBufferEntry: a plain Python
    object standing in front of one C++ QSSGMesh::Mesh::VertexBufferEntry.

    C++ hands a QSSGMesh::Mesh::VertexBufferEntry around as a copy, so every
    C++ QSSGMesh::Mesh::VertexBufferEntry behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QSSGMesh::Mesh::VertexBufferEntry that has a
    ritual and that Python can call so far, 1 name in all:
    'toRenderVertexBufferEntry'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QSSGMesh::Mesh::VertexBufferEntry
    that Python can read are attributes, 4 in all: 'componentType',
    'componentCount', 'offset', 'name'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::Mesh::VertexBufferEntry::~VertexBufferEntry()': the
      destructor: Python removes its C++ QSSGMesh::Mesh::VertexBufferEntry by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGMesh::Mesh::VertexBufferEntry is created at the first use,
      not by 'QSSGMesh::Mesh::VertexBufferEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::Mesh::VertexBufferEntry back gives a copy
      the ritual made for Python, in a new cute
      QSSGMesh::Mesh::VertexBufferEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::Mesh::VertexBufferEntry'

    #  Qt's '~QSSGMesh::Mesh::VertexBufferEntry()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGMesh::Mesh::VertexBufferEntry
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh4Mesh17VertexBufferEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::Mesh::VertexBufferEntry, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    componentType = Field()
    componentCount = Field()
    offset = Field()
    name = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @componentType.GET
    def _getComponentType(self) -> QSSGRenderComponentType:
      """
      Reads Qt's data member 'QSSGMesh::Mesh::ComponentType
      QSSGMesh::Mesh::VertexBufferEntry::componentType'.
      """
      #  reads the data member ComponentType
      #      QSSGMesh::Mesh::VertexBufferEntry::componentType
      return QSSGRenderComponentType(self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh17VertexBufferEntry13componentType',
      ))

    @componentCount.GET
    def _getComponentCount(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::Mesh::VertexBufferEntry::componentCount'.
      """
      #  reads the data member quint32
      #      QSSGMesh::Mesh::VertexBufferEntry::componentCount
      return self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh17VertexBufferEntry14componentCount',
      )

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::Mesh::VertexBufferEntry::offset'.
      """
      #  reads the data member quint32
      #      QSSGMesh::Mesh::VertexBufferEntry::offset
      return self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh17VertexBufferEntry6offset',
      )

    @name.GET
    def _getName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGMesh::Mesh::VertexBufferEntry::name' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGMesh::Mesh::VertexBufferEntry. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QSSGMesh::Mesh::VertexBufferEntry::name
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh4Mesh17VertexBufferEntry4name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    def toRenderVertexBufferEntry(self) -> QSSGRenderVertexBufferEntry:
      """
      Calls Qt's 'QSSGRenderVertexBufferEntry
      QSSGMesh::Mesh::VertexBufferEntry::toRenderVertexBufferEntry() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-vertexbufferentry.html

      Returns
      -------

      QSSGRenderVertexBufferEntry
        A new cute QSSGRenderVertexBufferEntry around the copy Qt gave back.
        Python owns it.
      """
      #  QSSGRenderVertexBufferEntry
      #      QSSGMesh::Mesh::VertexBufferEntry::toRenderVertexBufferEntry()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK8QSSGMesh4Mesh17VertexBufferEntry25toRenderVertexBuffe'
          'rEntryEv',
      )
      from . import QSSGRenderVertexBufferEntry
      return QSSGRenderVertexBufferEntry._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @componentType.SET
    def _setComponentType(self, value: QSSGRenderComponentType) -> None:
      """
      Writes Qt's data member 'QSSGMesh::Mesh::ComponentType
      QSSGMesh::Mesh::VertexBufferEntry::componentType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderComponentType):
        raise TypeException('componentType', value, QSSGRenderComponentType)
      #  writes the data member ComponentType
      #      QSSGMesh::Mesh::VertexBufferEntry::componentType
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh17VertexBufferEntry13componentType',
          value.value,
      )

    @componentCount.SET
    def _setComponentCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::Mesh::VertexBufferEntry::componentCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('componentCount', value, int)
      #  writes the data member quint32
      #      QSSGMesh::Mesh::VertexBufferEntry::componentCount
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh17VertexBufferEntry14componentCount',
          value,
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::Mesh::VertexBufferEntry::offset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32
      #      QSSGMesh::Mesh::VertexBufferEntry::offset
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh17VertexBufferEntry6offset', value,
      )

    @name.SET
    def _setName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGMesh::Mesh::VertexBufferEntry::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('name', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGMesh::Mesh::VertexBufferEntry::name
      self.uglySide.call(
          'ritual_set_8QSSGMesh4Mesh17VertexBufferEntry4name',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VertexBufferEntry:
      """
      Gives a new QSSGMesh::Mesh::VertexBufferEntry made by Qt's copy
      constructor: a C++ QSSGMesh::Mesh::VertexBufferEntry of its own, which
      Python owns, holding what this one holds.
      """
      return Mesh.VertexBufferEntry(self)

    def __deepcopy__(self, memo: dict) -> VertexBufferEntry:
      """As '__copy__': C++ copies a QSSGMesh::Mesh::VertexBufferEntry whole."""
      return Mesh.VertexBufferEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::VertexBufferEntry::VertexBufferEntry()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-vertexbufferentry.html
      """
      #  QSSGMesh::Mesh::VertexBufferEntry::VertexBufferEntry()
      self._noteCreation(Mesh.VertexBufferEntry, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh17VertexBufferEntryC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Mesh.VertexBufferEntry) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::Mesh::VertexBufferEntry::VertexBufferEntry(const
      QSSGMesh::Mesh::VertexBufferEntry &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-mesh-vertexbufferentry.html

      Parameters
      ----------

      other : Mesh.VertexBufferEntry
        Passed on as a value: Qt reads the C++
        QSSGMesh::Mesh::VertexBufferEntry, which stays Python's own.
      """
      #  QSSGMesh::Mesh::VertexBufferEntry::VertexBufferEntry(const
      #      QSSGMesh::Mesh::VertexBufferEntry &other)
      self._noteCreation(Mesh.VertexBufferEntry, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN8QSSGMesh4Mesh17VertexBufferEntryC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QSSGMesh::Mesh::VertexBufferEntry>': the list of
  #  QSSGMesh::Mesh::VertexBufferEntry, which 'QList[VertexBufferEntry]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QSSGMesh::Mesh::VertexBufferEntry.
  QList.createSpecialization(
      VertexBufferEntry, 'value',
      make='ritual_list_make_QSSGMesh__Mesh__VertexBufferEntry',
      add='ritual_list_add_QSSGMesh__Mesh__VertexBufferEntry',
      size='ritual_list_size_QSSGMesh__Mesh__VertexBufferEntry',
      at='ritual_list_at_QSSGMesh__Mesh__VertexBufferEntry',
      drop='ritual_list_drop_QSSGMesh__Mesh__VertexBufferEntry',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, int)
  @overload(NoneType, int)
  def loadMesh(device: Optional[QIODevice], id: int = 0) -> Mesh:
    """
    Calls Qt's 'Mesh QSSGMesh::Mesh::loadMesh(QIODevice *device, quint32
    id)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#loadMesh

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  Mesh QSSGMesh::Mesh::loadMesh(QIODevice *device, quint32 id)
    address = Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4Mesh8loadMeshEP9QIODevicej',
        CuteMixin._addressOf(device), id,
    )
    return Mesh._cuteOwning(address)

  @staticmethod
  @overload(
      QList[WAIT['QSSGMesh.AssetVertexEntry']], QByteArray,
      QSSGRenderComponentType, QList[WAIT['QSSGMesh.AssetMeshSubset']],
  )
  @overload(
      QList[WAIT['QSSGMesh.AssetVertexEntry']], QByteArray,
      QSSGRenderComponentType, QList[WAIT['QSSGMesh.AssetMeshSubset']], int,
  )
  @overload(
      QList[WAIT['QSSGMesh.AssetVertexEntry']], QByteArray,
      QSSGRenderComponentType, QList[WAIT['QSSGMesh.AssetMeshSubset']], int,
      int,
  )
  def fromAssetData(
      vbufEntries: QList[QSSGMesh.AssetVertexEntry],
      indexBufferData: QByteArray,
      indexComponentType: QSSGRenderComponentType,
      subsets: QList[QSSGMesh.AssetMeshSubset],
      numTargets: int = 0,
      numTargetComps: int = 0,
  ) -> Mesh:
    """
    Calls Qt's 'Mesh QSSGMesh::Mesh::fromAssetData(const
    QVector<AssetVertexEntry> &vbufEntries, const QByteArray
    &indexBufferData, ComponentType indexComponentType, const
    QVector<AssetMeshSubset> &subsets, quint32 numTargets, quint32
    numTargetComps)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#fromAssetData

    Parameters
    ----------

    vbufEntries : QList[QSSGMesh.AssetVertexEntry]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    indexBufferData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    indexComponentType : QSSGRenderComponentType
      Passed on as its number.

    subsets : QList[QSSGMesh.AssetMeshSubset]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    numTargets : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    numTargetComps : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  Mesh QSSGMesh::Mesh::fromAssetData(const QVector<AssetVertexEntry>
    #      &vbufEntries, const QByteArray &indexBufferData, ComponentType
    #      indexComponentType, const QVector<AssetMeshSubset> &subsets,
    #      quint32 numTargets, quint32 numTargetComps)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh4Mesh13fromAssetDataERK5QListINS_16AssetVertexEn'
        'tryEERK10QByteArray23QSSGRenderComponentTypeRKS1_INS_15AssetMeshSu'
        'bsetEEjj',
        CuteMixin._valueOf(vbufEntries), CuteMixin._valueOf(indexBufferData),
        indexComponentType.value, CuteMixin._valueOf(subsets), numTargets,
        numTargetComps,
    )
    return Mesh._cuteOwning(address)

  @staticmethod
  @overload(WAIT['QSSGMesh.RuntimeMeshData'], QString)
  @overload(WAIT['QSSGMesh.RuntimeMeshData'], NoneType)
  def fromRuntimeData(
      data: QSSGMesh.RuntimeMeshData,
      error: Optional[QString],
  ) -> Mesh:
    """
    Calls Qt's 'Mesh QSSGMesh::Mesh::fromRuntimeData(const RuntimeMeshData
    &data, QString *error)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#fromRuntimeData

    Parameters
    ----------

    data : QSSGMesh.RuntimeMeshData
      Passed on as a value: Qt reads the C++ QSSGMesh::RuntimeMeshData, which
      stays Python's own.

    error : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Mesh
      A new cute QSSGMesh::Mesh around the copy Qt gave back. Python owns it.
    """
    #  Mesh QSSGMesh::Mesh::fromRuntimeData(const RuntimeMeshData &data,
    #      QString *error)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh4Mesh15fromRuntimeDataERKNS_15RuntimeMeshDataEP7'
        'QString',
        CuteMixin._valueOf(data), CuteMixin._addressOf(error),
    )
    return Mesh._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMesh::Mesh'

  #  Qt's '~QSSGMesh::Mesh()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGMesh::Mesh behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN8QSSGMesh4MeshD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMesh::Mesh, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_drawMode = Field()
  m_winding = Field()
  m_vertexBuffer = Field()
  m_indexBuffer = Field()
  m_targetBuffer = Field()
  m_subsets = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_drawMode.GET
  def _getM_drawMode(self) -> QSSGRenderDrawMode:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::DrawMode
    QSSGMesh::Mesh::m_drawMode'.
    """
    #  reads the data member DrawMode QSSGMesh::Mesh::m_drawMode
    return QSSGRenderDrawMode(self.uglySide.call(
        'ritual_get_8QSSGMesh4Mesh10m_drawMode',
    ))

  @m_winding.GET
  def _getM_winding(self) -> QSSGRenderWinding:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::Winding
    QSSGMesh::Mesh::m_winding'.
    """
    #  reads the data member Winding QSSGMesh::Mesh::m_winding
    return QSSGRenderWinding(self.uglySide.call(
        'ritual_get_8QSSGMesh4Mesh9m_winding',
    ))

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> VertexBuffer:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::VertexBuffer
    QSSGMesh::Mesh::m_vertexBuffer' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGMesh::Mesh.
    It keeps this object alive while it is held.
    """
    #  reads the data member VertexBuffer QSSGMesh::Mesh::m_vertexBuffer
    address = self.uglySide.call('ritual_get_8QSSGMesh4Mesh14m_vertexBuffer')
    return QSSGMesh.Mesh.VertexBuffer._cuteInside(address, self)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> IndexBuffer:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::IndexBuffer
    QSSGMesh::Mesh::m_indexBuffer' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGMesh::Mesh.
    It keeps this object alive while it is held.
    """
    #  reads the data member IndexBuffer QSSGMesh::Mesh::m_indexBuffer
    address = self.uglySide.call('ritual_get_8QSSGMesh4Mesh13m_indexBuffer')
    return QSSGMesh.Mesh.IndexBuffer._cuteInside(address, self)

  @m_targetBuffer.GET
  def _getM_targetBuffer(self) -> TargetBuffer:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::TargetBuffer
    QSSGMesh::Mesh::m_targetBuffer' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGMesh::Mesh.
    It keeps this object alive while it is held.
    """
    #  reads the data member TargetBuffer QSSGMesh::Mesh::m_targetBuffer
    address = self.uglySide.call('ritual_get_8QSSGMesh4Mesh14m_targetBuffer')
    return QSSGMesh.Mesh.TargetBuffer._cuteInside(address, self)

  @m_subsets.GET
  def _getM_subsets(self) -> QList[Subset]:
    """
    Reads Qt's data member 'QVector<QSSGMesh::Mesh::Subset>
    QSSGMesh::Mesh::m_subsets' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGMesh::Mesh. It
    keeps this object alive while it is held.
    """
    #  reads the data member QVector<Subset> QSSGMesh::Mesh::m_subsets
    address = self.uglySide.call('ritual_get_8QSSGMesh4Mesh9m_subsets')
    return QList[QSSGMesh.Mesh.Subset]._cuteInside(address, self)

  def vertexBuffer(self) -> VertexBuffer:
    """
    Calls Qt's 'VertexBuffer QSSGMesh::Mesh::vertexBuffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#vertexBuffer

    Returns
    -------

    VertexBuffer
      A new cute QSSGMesh::Mesh::VertexBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  VertexBuffer QSSGMesh::Mesh::vertexBuffer() const
    address = self.uglySide.call('ritual_ZNK8QSSGMesh4Mesh12vertexBufferEv')
    return QSSGMesh.Mesh.VertexBuffer._cuteOwning(address)

  def indexBuffer(self) -> IndexBuffer:
    """
    Calls Qt's 'IndexBuffer QSSGMesh::Mesh::indexBuffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#indexBuffer

    Returns
    -------

    IndexBuffer
      A new cute QSSGMesh::Mesh::IndexBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  IndexBuffer QSSGMesh::Mesh::indexBuffer() const
    address = self.uglySide.call('ritual_ZNK8QSSGMesh4Mesh11indexBufferEv')
    return QSSGMesh.Mesh.IndexBuffer._cuteOwning(address)

  def targetBuffer(self) -> TargetBuffer:
    """
    Calls Qt's 'TargetBuffer QSSGMesh::Mesh::targetBuffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#targetBuffer

    Returns
    -------

    TargetBuffer
      A new cute QSSGMesh::Mesh::TargetBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  TargetBuffer QSSGMesh::Mesh::targetBuffer() const
    address = self.uglySide.call('ritual_ZNK8QSSGMesh4Mesh12targetBufferEv')
    return QSSGMesh.Mesh.TargetBuffer._cuteOwning(address)

  def subsets(self) -> QList[Subset]:
    """
    Calls Qt's 'QVector<Subset> QSSGMesh::Mesh::subsets() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#subsets

    Returns
    -------

    QList[Subset]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<Subset> QSSGMesh::Mesh::subsets() const
    address = self.uglySide.call('ritual_ZNK8QSSGMesh4Mesh7subsetsEv')
    return QList[QSSGMesh.Mesh.Subset]._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSSGMesh::Mesh::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#isValid
    """
    #  bool QSSGMesh::Mesh::isValid() const
    return self.uglySide.call('ritual_ZNK8QSSGMesh4Mesh7isValidEv')

  def drawMode(self) -> QSSGRenderDrawMode:
    """
    Calls Qt's 'DrawMode QSSGMesh::Mesh::drawMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#drawMode

    Returns
    -------

    QSSGRenderDrawMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderDrawMode(number)' gives.
    """
    #  DrawMode QSSGMesh::Mesh::drawMode() const
    return QSSGRenderDrawMode(self.uglySide.call(
        'ritual_ZNK8QSSGMesh4Mesh8drawModeEv',
    ))

  def winding(self) -> QSSGRenderWinding:
    """
    Calls Qt's 'Winding QSSGMesh::Mesh::winding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#winding

    Returns
    -------

    QSSGRenderWinding
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderWinding(number)' gives.
    """
    #  Winding QSSGMesh::Mesh::winding() const
    return QSSGRenderWinding(self.uglySide.call(
        'ritual_ZNK8QSSGMesh4Mesh7windingEv',
    ))

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, int)
  @overload(NoneType, int)
  def save(self, device: Optional[QIODevice], id: int = 0) -> int:
    """
    Calls Qt's 'quint32 QSSGMesh::Mesh::save(QIODevice *device, quint32 id)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#save

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  quint32 QSSGMesh::Mesh::save(QIODevice *device, quint32 id) const
    return self.uglySide.call(
        'ritual_ZNK8QSSGMesh4Mesh4saveEP9QIODevicej',
        self._addressOf(device), id,
    )

  def hasLightmapUVChannel(self) -> bool:
    """
    Calls Qt's 'bool QSSGMesh::Mesh::hasLightmapUVChannel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-mesh.html#hasLightmapUVChannel
    """
    #  bool QSSGMesh::Mesh::hasLightmapUVChannel() const
    return self.uglySide.call(
        'ritual_ZNK8QSSGMesh4Mesh20hasLightmapUVChannelEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_drawMode.SET
  def _setM_drawMode(self, value: QSSGRenderDrawMode) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::DrawMode
    QSSGMesh::Mesh::m_drawMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDrawMode):
      raise TypeException('m_drawMode', value, QSSGRenderDrawMode)
    #  writes the data member DrawMode QSSGMesh::Mesh::m_drawMode
    self.uglySide.call('ritual_set_8QSSGMesh4Mesh10m_drawMode', value.value)

  @m_winding.SET
  def _setM_winding(self, value: QSSGRenderWinding) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::Winding
    QSSGMesh::Mesh::m_winding'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderWinding):
      raise TypeException('m_winding', value, QSSGRenderWinding)
    #  writes the data member Winding QSSGMesh::Mesh::m_winding
    self.uglySide.call('ritual_set_8QSSGMesh4Mesh9m_winding', value.value)

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: VertexBuffer) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::VertexBuffer
    QSSGMesh::Mesh::m_vertexBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMesh.Mesh.VertexBuffer):
      raise TypeException(
          'm_vertexBuffer', value, QSSGMesh.Mesh.VertexBuffer)
    #  writes the data member VertexBuffer QSSGMesh::Mesh::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_8QSSGMesh4Mesh14m_vertexBuffer', self._valueOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: IndexBuffer) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::IndexBuffer
    QSSGMesh::Mesh::m_indexBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMesh.Mesh.IndexBuffer):
      raise TypeException('m_indexBuffer', value, QSSGMesh.Mesh.IndexBuffer)
    #  writes the data member IndexBuffer QSSGMesh::Mesh::m_indexBuffer
    self.uglySide.call(
        'ritual_set_8QSSGMesh4Mesh13m_indexBuffer', self._valueOf(value),
    )

  @m_targetBuffer.SET
  def _setM_targetBuffer(self, value: TargetBuffer) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::TargetBuffer
    QSSGMesh::Mesh::m_targetBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMesh.Mesh.TargetBuffer):
      raise TypeException(
          'm_targetBuffer', value, QSSGMesh.Mesh.TargetBuffer)
    #  writes the data member TargetBuffer QSSGMesh::Mesh::m_targetBuffer
    self.uglySide.call(
        'ritual_set_8QSSGMesh4Mesh14m_targetBuffer', self._valueOf(value),
    )

  @m_subsets.SET
  def _setM_subsets(self, value: QList[Subset]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGMesh::Mesh::Subset>
    QSSGMesh::Mesh::m_subsets'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGMesh.Mesh.Subset](value)
    if not isinstance(value, QList[QSSGMesh.Mesh.Subset]):
      raise TypeException('m_subsets', value, QList[QSSGMesh.Mesh.Subset])
    #  writes the data member QVector<Subset> QSSGMesh::Mesh::m_subsets
    self.uglySide.call(
        'ritual_set_8QSSGMesh4Mesh9m_subsets', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Mesh:
    """
    Gives a new QSSGMesh::Mesh made by Qt's copy constructor: a C++
    QSSGMesh::Mesh of its own, which Python owns, holding what this one
    holds.
    """
    return Mesh(self)

  def __deepcopy__(self, memo: dict) -> Mesh:
    """As '__copy__': C++ copies a QSSGMesh::Mesh whole."""
    return Mesh(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGMesh::Mesh::Mesh()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#Mesh
    """
    #  QSSGMesh::Mesh::Mesh()
    self._noteCreation(Mesh, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4MeshC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Mesh) -> None:
    """
    Notes what was given, for Qt's 'QSSGMesh::Mesh::Mesh(const QSSGMesh::Mesh
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgmesh-mesh.html#Mesh

    Parameters
    ----------

    other : Mesh
      Passed on as a value: Qt reads the C++ QSSGMesh::Mesh, which stays
      Python's own.
    """
    #  QSSGMesh::Mesh::Mesh(const QSSGMesh::Mesh &other)
    self._noteCreation(Mesh, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh4MeshC1ERKS0_',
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

  @overload(float, QMatrix4x4)
  def createLightmapUVChannel(
      self,
      texelsPerUnit: float,
      scale: QMatrix4x4,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGMesh::Mesh::createLightmapUVChannel(float
    texelsPerUnit, const QMatrix4x4 &scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-mesh.html#createLightmapUVChannel

    Parameters
    ----------

    texelsPerUnit : float
      Passed on as it is.

    scale : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  bool QSSGMesh::Mesh::createLightmapUVChannel(float texelsPerUnit,
    #      const QMatrix4x4 &scale)
    return self.uglySide.call(
        'ritual_ZN8QSSGMesh4Mesh23createLightmapUVChannelEfRK10QMatrix4x4',
        texelsPerUnit, self._valueOf(scale),
    )

  @staticmethod
  def loadAll(*__, **_) -> Never:
    """
    Qt's 'QMap<quint32, Mesh> QSSGMesh::Mesh::loadAll(QIODevice *device)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGMesh.Mesh.loadAll' has no cute function yet. Qt's "
        "'QMap<quint32, Mesh> QSSGMesh::Mesh::loadAll(QIODevice *device)': "
        "gives a type Python has no way to take yet.")


#  Qt's 'QList<QSSGMesh::Mesh>': the list of QSSGMesh::Mesh, which
#  'QList[Mesh]' gives. It is made here, so that there is one as soon as
#  there can be a QSSGMesh::Mesh.
QList.createSpecialization(
    Mesh, 'value',
    make='ritual_list_make_QSSGMesh__Mesh',
    add='ritual_list_add_QSSGMesh__Mesh',
    size='ritual_list_size_QSSGMesh__Mesh',
    at='ritual_list_at_QSSGMesh__Mesh',
    drop='ritual_list_drop_QSSGMesh__Mesh',
)
