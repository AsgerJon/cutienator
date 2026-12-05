"""
QSSGMesh::RuntimeMeshData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMesh::RuntimeMeshData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderComponentType, QSSGRenderDrawMode, QSSGMesh


class RuntimeMeshData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMesh::RuntimeMeshData: a plain Python object
  standing in front of one C++ QSSGMesh::RuntimeMeshData.

  C++ hands a QSSGMesh::RuntimeMeshData around as a copy, so every C++
  QSSGMesh::RuntimeMeshData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGMesh::RuntimeMeshData that has a ritual and that
  Python can call so far, 3 names in all: 'clear', 'clearVertexAndIndex',
  'clearTarget'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSSGMesh::RuntimeMeshData that Python can read are
  attributes, 8 in all: 'm_vertexBuffer', 'm_indexBuffer', 'm_targetBuffer',
  'm_subsets', 'm_attributeCount', 'm_targetAttributeCount',
  'm_primitiveType', 'm_stride'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMesh::RuntimeMeshData::~RuntimeMeshData()': the destructor:
    Python removes its C++ QSSGMesh::RuntimeMeshData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QSSGMesh::RuntimeMeshData is created at the first use, not by
    'QSSGMesh::RuntimeMeshData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMesh::RuntimeMeshData back gives a copy the
    ritual made for Python, in a new cute QSSGMesh::RuntimeMeshData.
  """

  #  The classes Qt writes inside QSSGMesh::RuntimeMeshData, each a class in
  #  here as in C++.

  class Attribute(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::RuntimeMeshData::Attribute: a plain
    Python object standing in front of one C++
    QSSGMesh::RuntimeMeshData::Attribute.

    C++ hands a QSSGMesh::RuntimeMeshData::Attribute around as a copy, so
    every C++ QSSGMesh::RuntimeMeshData::Attribute behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGMesh::RuntimeMeshData::Attribute that has a
    ritual and that Python can call so far, 1 name in all: 'componentCount'.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QSSGMesh::RuntimeMeshData::Attribute that Python can read are
    attributes, 3 in all: 'semantic', 'componentType', 'offset'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::RuntimeMeshData::Attribute::~Attribute()': the
      destructor: Python removes its C++ QSSGMesh::RuntimeMeshData::Attribute
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGMesh::RuntimeMeshData::Attribute is created at the first
      use, not by 'QSSGMesh::RuntimeMeshData::Attribute(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::RuntimeMeshData::Attribute back gives a
      copy the ritual made for Python, in a new cute
      QSSGMesh::RuntimeMeshData::Attribute.
    """

    #  The enums Qt writes inside QSSGMesh::RuntimeMeshData::Attribute, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class Semantic(CuteNum):
      """
      The enum 'QSSGMesh::RuntimeMeshData::Attribute::Semantic' of Qt, with
      the 11 names Qt gives in it.
      """

      IndexSemantic = Kee[int](0)
      PositionSemantic = Kee[int](1)
      NormalSemantic = Kee[int](2)
      TexCoordSemantic = Kee[int](3)
      TangentSemantic = Kee[int](4)
      BinormalSemantic = Kee[int](5)
      JointSemantic = Kee[int](6)
      WeightSemantic = Kee[int](7)
      ColorSemantic = Kee[int](8)
      TexCoord1Semantic = Kee[int](9)
      TexCoord0Semantic = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::RuntimeMeshData::Attribute'

    #  Qt's '~QSSGMesh::RuntimeMeshData::Attribute()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QSSGMesh::RuntimeMeshData::Attribute behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh15RuntimeMeshData9AttributeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::RuntimeMeshData::Attribute, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    semantic = Field()
    componentType = Field()
    offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @semantic.GET
    def _getSemantic(self) -> Semantic:
      """
      Reads Qt's data member 'QSSGMesh::RuntimeMeshData::Attribute::Semantic
      QSSGMesh::RuntimeMeshData::Attribute::semantic'.
      """
      #  reads the data member Semantic
      #      QSSGMesh::RuntimeMeshData::Attribute::semantic
      return RuntimeMeshData.Attribute.Semantic(self.uglySide.call(
          'ritual_get_8QSSGMesh15RuntimeMeshData9Attribute8semantic',
      ))

    @componentType.GET
    def _getComponentType(self) -> QSSGRenderComponentType:
      """
      Reads Qt's data member 'QSSGMesh::Mesh::ComponentType
      QSSGMesh::RuntimeMeshData::Attribute::componentType'.
      """
      #  reads the data member Mesh::ComponentType
      #      QSSGMesh::RuntimeMeshData::Attribute::componentType
      return QSSGRenderComponentType(self.uglySide.call(
          'ritual_get_8QSSGMesh15RuntimeMeshData9Attribute13componentType',
      ))

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGMesh::RuntimeMeshData::Attribute::offset'.
      """
      #  reads the data member int
      #      QSSGMesh::RuntimeMeshData::Attribute::offset
      return self.uglySide.call(
          'ritual_get_8QSSGMesh15RuntimeMeshData9Attribute6offset',
      )

    def componentCount(self) -> int:
      """
      Calls Qt's 'int QSSGMesh::RuntimeMeshData::Attribute::componentCount()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata-attribute.html
      """
      #  int QSSGMesh::RuntimeMeshData::Attribute::componentCount() const
      return self.uglySide.call(
          'ritual_ZNK8QSSGMesh15RuntimeMeshData9Attribute14componentCountEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @semantic.SET
    def _setSemantic(self, value: Semantic) -> None:
      """
      Writes Qt's data member 'QSSGMesh::RuntimeMeshData::Attribute::Semantic
      QSSGMesh::RuntimeMeshData::Attribute::semantic'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, RuntimeMeshData.Attribute.Semantic):
        raise TypeException(
            'semantic', value, RuntimeMeshData.Attribute.Semantic)
      #  writes the data member Semantic
      #      QSSGMesh::RuntimeMeshData::Attribute::semantic
      self.uglySide.call(
          'ritual_set_8QSSGMesh15RuntimeMeshData9Attribute8semantic',
          value.value,
      )

    @componentType.SET
    def _setComponentType(self, value: QSSGRenderComponentType) -> None:
      """
      Writes Qt's data member 'QSSGMesh::Mesh::ComponentType
      QSSGMesh::RuntimeMeshData::Attribute::componentType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGRenderComponentType):
        raise TypeException('componentType', value, QSSGRenderComponentType)
      #  writes the data member Mesh::ComponentType
      #      QSSGMesh::RuntimeMeshData::Attribute::componentType
      self.uglySide.call(
          'ritual_set_8QSSGMesh15RuntimeMeshData9Attribute13componentType',
          value.value,
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGMesh::RuntimeMeshData::Attribute::offset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member int
      #      QSSGMesh::RuntimeMeshData::Attribute::offset
      self.uglySide.call(
          'ritual_set_8QSSGMesh15RuntimeMeshData9Attribute6offset', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Attribute:
      """
      Gives a new QSSGMesh::RuntimeMeshData::Attribute made by Qt's copy
      constructor: a C++ QSSGMesh::RuntimeMeshData::Attribute of its own,
      which Python owns, holding what this one holds.
      """
      return RuntimeMeshData.Attribute(self)

    def __deepcopy__(self, memo: dict) -> Attribute:
      """As '__copy__': C++ copies a QSSGMesh::RuntimeMeshData::Attribute whole."""
      return RuntimeMeshData.Attribute(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::RuntimeMeshData::Attribute::Attribute()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata-attribute.html
      """
      #  QSSGMesh::RuntimeMeshData::Attribute::Attribute()
      self._noteCreation(RuntimeMeshData.Attribute, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN8QSSGMesh15RuntimeMeshData9AttributeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RuntimeMeshData.Attribute) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::RuntimeMeshData::Attribute::Attribute(const
      QSSGMesh::RuntimeMeshData::Attribute &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata-attribute.html

      Parameters
      ----------

      other : RuntimeMeshData.Attribute
        Passed on as a value: Qt reads the C++
        QSSGMesh::RuntimeMeshData::Attribute, which stays Python's own.
      """
      #  QSSGMesh::RuntimeMeshData::Attribute::Attribute(const
      #      QSSGMesh::RuntimeMeshData::Attribute &other)
      self._noteCreation(RuntimeMeshData.Attribute, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN8QSSGMesh15RuntimeMeshData9AttributeC1ERKS1_',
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

  class TargetAttribute(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::RuntimeMeshData::TargetAttribute: a plain
    Python object standing in front of one C++
    QSSGMesh::RuntimeMeshData::TargetAttribute.

    C++ hands a QSSGMesh::RuntimeMeshData::TargetAttribute around as a copy,
    so every C++ QSSGMesh::RuntimeMeshData::TargetAttribute behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGMesh::RuntimeMeshData::TargetAttribute yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGMesh::RuntimeMeshData::TargetAttribute that Python can read are
    attributes, 2 in all: 'targetId', 'stride'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::RuntimeMeshData::TargetAttribute::~TargetAttribute()':
      the destructor: Python removes its C++
      QSSGMesh::RuntimeMeshData::TargetAttribute by it, and has no other use
      for it.
    - Qt's 'reads the data member Attribute
      QSSGMesh::RuntimeMeshData::TargetAttribute::attr': names
      'QSSGMesh::RuntimeMeshData::Attribute', which stands beside this class
      inside 'QSSGMesh::RuntimeMeshData' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGMesh::RuntimeMeshData::TargetAttribute is created at the
      first use, not by 'QSSGMesh::RuntimeMeshData::TargetAttribute(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::RuntimeMeshData::TargetAttribute back
      gives a copy the ritual made for Python, in a new cute
      QSSGMesh::RuntimeMeshData::TargetAttribute.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::RuntimeMeshData::TargetAttribute'

    #  Qt's '~QSSGMesh::RuntimeMeshData::TargetAttribute()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGMesh::RuntimeMeshData::TargetAttribute behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN8QSSGMesh15RuntimeMeshData15TargetAttributeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::RuntimeMeshData::TargetAttribute,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    targetId = Field()
    stride = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @targetId.GET
    def _getTargetId(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGMesh::RuntimeMeshData::TargetAttribute::targetId'.
      """
      #  reads the data member int
      #      QSSGMesh::RuntimeMeshData::TargetAttribute::targetId
      return self.uglySide.call(
          'ritual_get_8QSSGMesh15RuntimeMeshData15TargetAttribute8targetId',
      )

    @stride.GET
    def _getStride(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGMesh::RuntimeMeshData::TargetAttribute::stride'.
      """
      #  reads the data member int
      #      QSSGMesh::RuntimeMeshData::TargetAttribute::stride
      return self.uglySide.call(
          'ritual_get_8QSSGMesh15RuntimeMeshData15TargetAttribute6stride',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @targetId.SET
    def _setTargetId(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGMesh::RuntimeMeshData::TargetAttribute::targetId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('targetId', value, int)
      #  writes the data member int
      #      QSSGMesh::RuntimeMeshData::TargetAttribute::targetId
      self.uglySide.call(
          'ritual_set_8QSSGMesh15RuntimeMeshData15TargetAttribute8targetId',
          value,
      )

    @stride.SET
    def _setStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGMesh::RuntimeMeshData::TargetAttribute::stride'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stride', value, int)
      #  writes the data member int
      #      QSSGMesh::RuntimeMeshData::TargetAttribute::stride
      self.uglySide.call(
          'ritual_set_8QSSGMesh15RuntimeMeshData15TargetAttribute6stride',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TargetAttribute:
      """
      Gives a new QSSGMesh::RuntimeMeshData::TargetAttribute made by Qt's
      copy constructor: a C++ QSSGMesh::RuntimeMeshData::TargetAttribute of
      its own, which Python owns, holding what this one holds.
      """
      return RuntimeMeshData.TargetAttribute(self)

    def __deepcopy__(self, memo: dict) -> TargetAttribute:
      """As '__copy__': C++ copies a QSSGMesh::RuntimeMeshData::TargetAttribute whole."""
      return RuntimeMeshData.TargetAttribute(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::RuntimeMeshData::TargetAttribute::TargetAttribute()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata-targetattribute.html
      """
      #  QSSGMesh::RuntimeMeshData::TargetAttribute::TargetAttribute()
      self._noteCreation(
          RuntimeMeshData.TargetAttribute, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh15RuntimeMeshData15TargetAttributeC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: RuntimeMeshData.TargetAttribute) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::RuntimeMeshData::TargetAttribute::TargetAttribute(const
      QSSGMesh::RuntimeMeshData::TargetAttribute &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata-targetattribute.html

      Parameters
      ----------

      other : RuntimeMeshData.TargetAttribute
        Passed on as a value: Qt reads the C++
        QSSGMesh::RuntimeMeshData::TargetAttribute, which stays Python's own.
      """
      #  QSSGMesh::RuntimeMeshData::TargetAttribute::TargetAttribute(const
      #      QSSGMesh::RuntimeMeshData::TargetAttribute &other)
      self._noteCreation(
          RuntimeMeshData.TargetAttribute, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh15RuntimeMeshData15TargetAttributeC1ERKS1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMesh::RuntimeMeshData'

  #  Qt's '~QSSGMesh::RuntimeMeshData()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGMesh::RuntimeMeshData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QSSGMesh15RuntimeMeshDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMesh::RuntimeMeshData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_vertexBuffer = Field()
  m_indexBuffer = Field()
  m_targetBuffer = Field()
  m_subsets = Field()
  m_attributeCount = Field()
  m_targetAttributeCount = Field()
  m_primitiveType = Field()
  m_stride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGMesh::RuntimeMeshData::m_vertexBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGMesh::RuntimeMeshData. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGMesh::RuntimeMeshData::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData14m_vertexBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGMesh::RuntimeMeshData::m_indexBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGMesh::RuntimeMeshData. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGMesh::RuntimeMeshData::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData13m_indexBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_targetBuffer.GET
  def _getM_targetBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGMesh::RuntimeMeshData::m_targetBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGMesh::RuntimeMeshData. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGMesh::RuntimeMeshData::m_targetBuffer
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData14m_targetBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_subsets.GET
  def _getM_subsets(self) -> QList[QSSGMesh.Mesh.Subset]:
    """
    Reads Qt's data member 'QVector<QSSGMesh::Mesh::Subset>
    QSSGMesh::RuntimeMeshData::m_subsets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGMesh::RuntimeMeshData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<Mesh::Subset>
    #      QSSGMesh::RuntimeMeshData::m_subsets
    address = self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData9m_subsets',
    )
    return QList[QSSGMesh.Mesh.Subset]._cuteInside(address, self)

  @m_attributeCount.GET
  def _getM_attributeCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGMesh::RuntimeMeshData::m_attributeCount'.
    """
    #  reads the data member int QSSGMesh::RuntimeMeshData::m_attributeCount
    return self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData16m_attributeCount',
    )

  @m_targetAttributeCount.GET
  def _getM_targetAttributeCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGMesh::RuntimeMeshData::m_targetAttributeCount'.
    """
    #  reads the data member int
    #      QSSGMesh::RuntimeMeshData::m_targetAttributeCount
    return self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData22m_targetAttributeCount',
    )

  @m_primitiveType.GET
  def _getM_primitiveType(self) -> QSSGRenderDrawMode:
    """
    Reads Qt's data member 'QSSGMesh::Mesh::DrawMode
    QSSGMesh::RuntimeMeshData::m_primitiveType'.
    """
    #  reads the data member Mesh::DrawMode
    #      QSSGMesh::RuntimeMeshData::m_primitiveType
    return QSSGRenderDrawMode(self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData15m_primitiveType',
    ))

  @m_stride.GET
  def _getM_stride(self) -> int:
    """
    Reads Qt's data member 'int QSSGMesh::RuntimeMeshData::m_stride'.
    """
    #  reads the data member int QSSGMesh::RuntimeMeshData::m_stride
    return self.uglySide.call(
        'ritual_get_8QSSGMesh15RuntimeMeshData8m_stride',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGMesh::RuntimeMeshData::m_vertexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_vertexBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGMesh::RuntimeMeshData::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData14m_vertexBuffer',
        self._valueOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGMesh::RuntimeMeshData::m_indexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_indexBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGMesh::RuntimeMeshData::m_indexBuffer
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData13m_indexBuffer',
        self._valueOf(value),
    )

  @m_targetBuffer.SET
  def _setM_targetBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGMesh::RuntimeMeshData::m_targetBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_targetBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGMesh::RuntimeMeshData::m_targetBuffer
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData14m_targetBuffer',
        self._valueOf(value),
    )

  @m_subsets.SET
  def _setM_subsets(self, value: QList[QSSGMesh.Mesh.Subset]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGMesh::Mesh::Subset>
    QSSGMesh::RuntimeMeshData::m_subsets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGMesh.Mesh.Subset](value)
    if not isinstance(value, QList[QSSGMesh.Mesh.Subset]):
      raise TypeException('m_subsets', value, QList[QSSGMesh.Mesh.Subset])
    #  writes the data member QVector<Mesh::Subset>
    #      QSSGMesh::RuntimeMeshData::m_subsets
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData9m_subsets',
        self._valueOf(value),
    )

  @m_attributeCount.SET
  def _setM_attributeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGMesh::RuntimeMeshData::m_attributeCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attributeCount', value, int)
    #  writes the data member int QSSGMesh::RuntimeMeshData::m_attributeCount
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData16m_attributeCount', value,
    )

  @m_targetAttributeCount.SET
  def _setM_targetAttributeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGMesh::RuntimeMeshData::m_targetAttributeCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_targetAttributeCount', value, int)
    #  writes the data member int
    #      QSSGMesh::RuntimeMeshData::m_targetAttributeCount
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData22m_targetAttributeCount',
        value,
    )

  @m_primitiveType.SET
  def _setM_primitiveType(self, value: QSSGRenderDrawMode) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh::DrawMode
    QSSGMesh::RuntimeMeshData::m_primitiveType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderDrawMode):
      raise TypeException('m_primitiveType', value, QSSGRenderDrawMode)
    #  writes the data member Mesh::DrawMode
    #      QSSGMesh::RuntimeMeshData::m_primitiveType
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData15m_primitiveType',
        value.value,
    )

  @m_stride.SET
  def _setM_stride(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGMesh::RuntimeMeshData::m_stride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stride', value, int)
    #  writes the data member int QSSGMesh::RuntimeMeshData::m_stride
    self.uglySide.call(
        'ritual_set_8QSSGMesh15RuntimeMeshData8m_stride', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RuntimeMeshData:
    """
    Gives a new QSSGMesh::RuntimeMeshData made by Qt's copy constructor: a
    C++ QSSGMesh::RuntimeMeshData of its own, which Python owns, holding what
    this one holds.
    """
    return RuntimeMeshData(self)

  def __deepcopy__(self, memo: dict) -> RuntimeMeshData:
    """As '__copy__': C++ copies a QSSGMesh::RuntimeMeshData whole."""
    return RuntimeMeshData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::RuntimeMeshData::RuntimeMeshData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata.html#RuntimeMeshData
    """
    #  QSSGMesh::RuntimeMeshData::RuntimeMeshData()
    self._noteCreation(RuntimeMeshData, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh15RuntimeMeshDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RuntimeMeshData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::RuntimeMeshData::RuntimeMeshData(const
    QSSGMesh::RuntimeMeshData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata.html#RuntimeMeshData

    Parameters
    ----------

    other : RuntimeMeshData
      Passed on as a value: Qt reads the C++ QSSGMesh::RuntimeMeshData, which
      stays Python's own.
    """
    #  QSSGMesh::RuntimeMeshData::RuntimeMeshData(const
    #      QSSGMesh::RuntimeMeshData &other)
    self._noteCreation(RuntimeMeshData, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh15RuntimeMeshDataC1ERKS0_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QSSGMesh::RuntimeMeshData::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata.html#clear
    """
    #  void QSSGMesh::RuntimeMeshData::clear()
    self.uglySide.call('ritual_ZN8QSSGMesh15RuntimeMeshData5clearEv')

  def clearVertexAndIndex(self) -> None:
    """
    Calls Qt's 'void QSSGMesh::RuntimeMeshData::clearVertexAndIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata.html#clearVertexAndIndex
    """
    #  void QSSGMesh::RuntimeMeshData::clearVertexAndIndex()
    self.uglySide.call(
        'ritual_ZN8QSSGMesh15RuntimeMeshData19clearVertexAndIndexEv',
    )

  def clearTarget(self) -> None:
    """
    Calls Qt's 'void QSSGMesh::RuntimeMeshData::clearTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-runtimemeshdata.html#clearTarget
    """
    #  void QSSGMesh::RuntimeMeshData::clearTarget()
    self.uglySide.call('ritual_ZN8QSSGMesh15RuntimeMeshData11clearTargetEv')
