"""
QSGGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost, save
#  'Attribute.__doc__', 'Attribute.createWithAttributeType', written by hand
#  on 2026-12-12, and 'Attribute.attributeType', 'AttributeSet.attributes',
#  'AttributeSet.__init__', 'attributes', 'defaultAttributes_Point2D',
#  'defaultAttributes_TexturedPoint2D', 'defaultAttributes_ColoredPoint2D',
#  'updateRectGeometry', 'updateTexturedRectGeometry',
#  'updateColoredRectGeometry', '__init__', 'allocate', 'setVertexCount',
#  'setIndexCount', 'vertexData', 'vertexDataAsPoint2D',
#  'vertexDataAsTexturedPoint2D', 'vertexDataAsColoredPoint2D', 'indexData',
#  'indexDataAsUShort', 'indexDataAsUInt', written by hand on 2026-12-22, and
#  '__ugly_class__', 'Point2D.__ugly_class__',
#  'TexturedPoint2D.__ugly_class__', 'ColoredPoint2D.__ugly_class__',
#  '_endLoan', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import array
import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteArray, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals, SceneUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple

  from ..QtCore import QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']


class QSGGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGGeometry: a plain Python object standing in front
  of one C++ QSGGeometry.

  What exists
  -----------

  Every function of Qt's QSGGeometry that has a ritual and that Python can
  call so far, 33 names in all: 'defaultAttributes_Point2D',
  'defaultAttributes_TexturedPoint2D', 'defaultAttributes_ColoredPoint2D',
  'setDrawingMode', 'drawingMode', 'allocate', 'vertexCount',
  'setVertexCount', 'vertexData', 'vertexDataAsPoint2D',
  'vertexDataAsTexturedPoint2D', 'vertexDataAsColoredPoint2D', 'indexType',
  'indexCount', 'setIndexCount', 'indexData', 'sizeOfIndex',
  'indexDataAsUInt', 'indexDataAsUShort', 'attributeCount', 'attributes',
  'sizeOfVertex', 'updateRectGeometry', 'updateTexturedRectGeometry',
  'updateColoredRectGeometry', 'setIndexDataPattern', 'indexDataPattern',
  'setVertexDataPattern', 'vertexDataPattern', 'markIndexDataDirty',
  'markVertexDataDirty', 'lineWidth', 'setLineWidth'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGGeometry::~QSGGeometry()': the destructor: Python removes its
    C++ QSGGeometry by it, and has no other use for it.
  - Qt's 'const void *QSGGeometry::vertexData() const': takes in Python what
    'void *QSGGeometry::vertexData()' takes.
  - Qt's 'const Point2D *QSGGeometry::vertexDataAsPoint2D() const': takes in
    Python what 'Point2D *QSGGeometry::vertexDataAsPoint2D()' takes.
  - Qt's 'const TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D()
    const': takes in Python what 'TexturedPoint2D
    *QSGGeometry::vertexDataAsTexturedPoint2D()' takes.
  - Qt's 'const ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D()
    const': takes in Python what 'ColoredPoint2D
    *QSGGeometry::vertexDataAsColoredPoint2D()' takes.
  - Qt's 'const void *QSGGeometry::indexData() const': takes in Python what
    'void *QSGGeometry::indexData()' takes.
  - Qt's 'const uint *QSGGeometry::indexDataAsUInt() const' and 'const
    quint16 *QSGGeometry::indexDataAsUShort() const': take in Python what the
    functions of their names without 'const' take.

  What has no ritual
  ------------------

  6 of the 46 functions Qt declares: 4 forbidden; 2 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QSGGeometry is created by 'QSGGeometry(...)' at once.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - Python removes the C++ QSGGeometry of a cute one a program made when the
    cute object goes, unless it was handed to Qt, as to 'setGeometry' of a
    node.

  Written by hand on 2026-12-22 (the ledger's P205):

  - Qt keeps no more than a reference to the AttributeSet a geometry is made
    with. A geometry made here holds a copy of it and of its attributes, so
    'QSGGeometry(QSGGeometry.defaultAttributes_Point2D(), 3)' is right, and
    a change of the AttributeSet afterwards changes no geometry.
  - 'vertexDataAsPoint2D', 'vertexDataAsTexturedPoint2D' and
    'vertexDataAsColoredPoint2D' give the vertices as a 'CuteArray', to go
    through as in C++: 'geometry.vertexDataAsPoint2D()[1].set(3.0, 4.0)'.
    Each looks at the attributes first, as Qt asserts them.
  - 'vertexData', 'indexData', 'indexDataAsUShort' and 'indexDataAsUInt'
    give the memory itself as a 'memoryview', to read and write:
    'geometry.indexDataAsUShort()[0] = 2'. It holds the geometry.
  - 'allocate' takes the memory away from what was read of it before: a
    vertex and a 'memoryview' kept from there raise an error when they are
    used. Memory a program made something else of, as an array of numpy,
    cannot be taken away, so 'allocate' is then refused with 'BufferError',
    as Python refuses to resize a bytearray.
  - Counts are looked at before Qt has them: 'setVertexCount' and
    'setIndexCount' take as many as there is memory for, as Qt asks of its
    caller.

  Written by hand on 2026-12-22 (the ledger's P215):

  - Qt removes a geometry together with its node, where 'OwnsGeometry' of
    that says so. Every use of it, and of a vertex or a 'memoryview' read of
    it, raises an error from then on. Where something made of a 'memoryview',
    as an array of numpy, still uses the memory then, a node Python made
    leaves the geometry to Python, which removes it as the last of that goes.
  - Python can take back a geometry a program made, and no other. Of one Qt
    made, and of the one inside a QSGSimpleRectNode or a
    QSGSimpleTextureNode, 'vertexData' and its like give a copy of the
    bytes, to read alone. Its vertices are written in place all the same.
  - The geometry of a node Qt made for an item of its own may get other
    memory whenever Qt draws. A vertex of it looks for that before each use.
  """

  #  The enums Qt writes inside QSGGeometry, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class AttributeType(CuteNum):
    """
    The enum 'QSGGeometry::AttributeType' of Qt, with the 6 names Qt gives in
    it.
    """

    UnknownAttribute = Kee[int](0)
    PositionAttribute = Kee[int](1)
    ColorAttribute = Kee[int](2)
    TexCoordAttribute = Kee[int](3)
    TexCoord1Attribute = Kee[int](4)
    TexCoord2Attribute = Kee[int](5)

  class DataPattern(CuteNum):
    """
    The enum 'QSGGeometry::DataPattern' of Qt, with the 4 names Qt gives in
    it.
    """

    AlwaysUploadPattern = Kee[int](0)
    StreamPattern = Kee[int](1)
    DynamicPattern = Kee[int](2)
    StaticPattern = Kee[int](3)

  class DrawingMode(CuteNum):
    """
    The enum 'QSGGeometry::DrawingMode' of Qt, with the 7 names Qt gives in
    it.
    """

    DrawPoints = Kee[int](0)
    DrawLines = Kee[int](1)
    DrawLineLoop = Kee[int](2)
    DrawLineStrip = Kee[int](3)
    DrawTriangles = Kee[int](4)
    DrawTriangleStrip = Kee[int](5)
    DrawTriangleFan = Kee[int](6)

  class Type(CuteNum):
    """
    The enum 'QSGGeometry::Type' of Qt, with the 11 names Qt gives in it.
    """

    ByteType = Kee[int](5120)
    UnsignedByteType = Kee[int](5121)
    ShortType = Kee[int](5122)
    UnsignedShortType = Kee[int](5123)
    IntType = Kee[int](5124)
    UnsignedIntType = Kee[int](5125)
    FloatType = Kee[int](5126)
    Bytes2Type = Kee[int](5127)
    Bytes3Type = Kee[int](5128)
    Bytes4Type = Kee[int](5129)
    DoubleType = Kee[int](5130)

  #  The classes Qt writes inside QSGGeometry, each a class in here as in
  #  C++.

  class Attribute(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGeometry::Attribute: a plain Python object
    standing in front of one C++ QSGGeometry::Attribute.

    C++ hands a QSGGeometry::Attribute around as a copy, so every C++
    QSGGeometry::Attribute behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGGeometry::Attribute that has a ritual and that
    Python can call so far, 2 names in all: 'create',
    'createWithAttributeType'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSGGeometry::Attribute that Python can read are attributes, 6 in all:
    'position', 'tupleSize', 'type', 'isVertexCoordinate', 'attributeType',
    'reserved'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGeometry::Attribute::~Attribute()': the destructor: Python
      removes its C++ QSGGeometry::Attribute by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSGGeometry::Attribute is created at the first use, not by
      'QSGGeometry::Attribute(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGeometry::Attribute back gives a copy the ritual
      made for Python, in a new cute QSGGeometry::Attribute.
    - 'createWithAttributeType' is written by hand (2026-12-12): its
      signature takes any object for the 'QSGGeometry.AttributeType', which
      stands beside this class inside 'QSGGeometry' and cannot be named in
      its body. The function casts it as worktoy's dispatch casts for every
      enum, a member, its name or its number, and refuses anything else
      with 'TypeException' before C++.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(int, int, int)
    @overload(int, int, int, bool)
    def create(
        pos: int,
        tupleSize: int,
        primitiveType: int,
        isPosition: bool = False,
    ) -> QSGGeometry.Attribute:
      """
      Calls Qt's 'Attribute QSGGeometry::Attribute::create(int pos, int
      tupleSize, int primitiveType, bool isPosition)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-attribute.html#create

      Parameters
      ----------

      pos : int
        Passed on as it is.

      tupleSize : int
        Passed on as it is.

      primitiveType : int
        Passed on as it is.

      isPosition : bool
        Passed on as it is. May be left out, as in Qt: it is then False.

      Returns
      -------

      QSGGeometry.Attribute
        A new cute QSGGeometry::Attribute around the copy Qt gave back.
        Python owns it.
      """
      #  Attribute QSGGeometry::Attribute::create(int pos, int tupleSize, int
      #      primitiveType, bool isPosition)
      address = Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry9Attribute6createEiiib',
          pos, tupleSize, primitiveType, isPosition,
      )
      return QSGGeometry.Attribute._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGeometry::Attribute'

    #  Qt's '~QSGGeometry::Attribute()'. Naming it makes this a value class:
    #  Python owns every C++ QSGGeometry::Attribute behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QSGGeometry9AttributeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGeometry::Attribute, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    position = Field()
    tupleSize = Field()
    type = Field()
    isVertexCoordinate = Field()
    attributeType = Field()
    reserved = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> int:
      """
      Reads Qt's data member 'int QSGGeometry::Attribute::position'.
      """
      #  reads the data member int QSGGeometry::Attribute::position
      return self.uglySide.call(
          'ritual_get_11QSGGeometry9Attribute8position',
      )

    @tupleSize.GET
    def _getTupleSize(self) -> int:
      """
      Reads Qt's data member 'int QSGGeometry::Attribute::tupleSize'.
      """
      #  reads the data member int QSGGeometry::Attribute::tupleSize
      return self.uglySide.call(
          'ritual_get_11QSGGeometry9Attribute9tupleSize',
      )

    @type.GET
    def _getType(self) -> int:
      """
      Reads Qt's data member 'int QSGGeometry::Attribute::type'.
      """
      #  reads the data member int QSGGeometry::Attribute::type
      return self.uglySide.call('ritual_get_11QSGGeometry9Attribute4type')

    @isVertexCoordinate.GET
    def _getIsVertexCoordinate(self) -> int:
      """
      Reads Qt's data member 'uint
      QSGGeometry::Attribute::isVertexCoordinate'.
      """
      #  reads the data member uint
      #      QSGGeometry::Attribute::isVertexCoordinate
      return self.uglySide.call(
          'ritual_get_11QSGGeometry9Attribute18isVertexCoordinate',
      )

    @attributeType.GET
    def _getAttributeType(self) -> QSGGeometry.AttributeType:
      """
      Reads Qt's data member 'AttributeType
      QSGGeometry::Attribute::attributeType'.
      """
      #  reads the data member AttributeType
      #      QSGGeometry::Attribute::attributeType
      return QSGGeometry.AttributeType(self.uglySide.call(
          'ritual_get_11QSGGeometry9Attribute13attributeType',
      ))

    @reserved.GET
    def _getReserved(self) -> int:
      """
      Reads Qt's data member 'uint QSGGeometry::Attribute::reserved'.
      """
      #  reads the data member uint QSGGeometry::Attribute::reserved
      return self.uglySide.call(
          'ritual_get_11QSGGeometry9Attribute8reserved',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSGGeometry::Attribute::position'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('position', value, int)
      #  writes the data member int QSGGeometry::Attribute::position
      self.uglySide.call(
          'ritual_set_11QSGGeometry9Attribute8position', value,
      )

    @tupleSize.SET
    def _setTupleSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSGGeometry::Attribute::tupleSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('tupleSize', value, int)
      #  writes the data member int QSGGeometry::Attribute::tupleSize
      self.uglySide.call(
          'ritual_set_11QSGGeometry9Attribute9tupleSize', value,
      )

    @type.SET
    def _setType(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSGGeometry::Attribute::type'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('type', value, int)
      #  writes the data member int QSGGeometry::Attribute::type
      self.uglySide.call('ritual_set_11QSGGeometry9Attribute4type', value)

    @isVertexCoordinate.SET
    def _setIsVertexCoordinate(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QSGGeometry::Attribute::isVertexCoordinate'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isVertexCoordinate', value, int)
      #  writes the data member uint
      #      QSGGeometry::Attribute::isVertexCoordinate
      self.uglySide.call(
          'ritual_set_11QSGGeometry9Attribute18isVertexCoordinate', value,
      )

    @attributeType.SET
    def _setAttributeType(self, value: QSGGeometry.AttributeType) -> None:
      """
      Writes Qt's data member 'AttributeType
      QSGGeometry::Attribute::attributeType'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGeometry.AttributeType):
        raise TypeException(
            'attributeType', value, QSGGeometry.AttributeType)
      #  writes the data member AttributeType
      #      QSGGeometry::Attribute::attributeType
      self.uglySide.call(
          'ritual_set_11QSGGeometry9Attribute13attributeType', value.value,
      )

    @reserved.SET
    def _setReserved(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QSGGeometry::Attribute::reserved'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reserved', value, int)
      #  writes the data member uint QSGGeometry::Attribute::reserved
      self.uglySide.call(
          'ritual_set_11QSGGeometry9Attribute8reserved', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Attribute:
      """
      Gives a new QSGGeometry::Attribute made by Qt's copy constructor: a C++
      QSGGeometry::Attribute of its own, which Python owns, holding what this
      one holds.
      """
      return QSGGeometry.Attribute(self)

    def __deepcopy__(self, memo: dict) -> Attribute:
      """As '__copy__': C++ copies a QSGGeometry::Attribute whole."""
      return QSGGeometry.Attribute(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSGGeometry::Attribute::Attribute()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-attribute.html#Attribute
      """
      #  QSGGeometry::Attribute::Attribute()
      self._noteCreation(QSGGeometry.Attribute, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry9AttributeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.Attribute) -> None:
      """
      Calls Qt's 'QSGGeometry::Attribute::Attribute(const
      QSGGeometry::Attribute &other)' at once, as C++ does: Qt reads what it
      is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-attribute.html#Attribute

      Parameters
      ----------

      other : QSGGeometry.Attribute
        Passed on as a value: Qt reads the C++ QSGGeometry::Attribute, which
        stays Python's own.
      """
      #  QSGGeometry::Attribute::Attribute(const QSGGeometry::Attribute
      #      &other)
      self._noteCreation(QSGGeometry.Attribute, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry9AttributeC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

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

    @staticmethod
    @overload(int, int, int, object)
    def createWithAttributeType(
        pos: int,
        tupleSize: int,
        primitiveType: int,
        attributeType: QSGGeometry.AttributeType,
    ) -> QSGGeometry.Attribute:
      """
      Calls Qt's 'Attribute QSGGeometry::Attribute::createWithAttributeType(
      int pos, int tupleSize, int primitiveType, AttributeType
      attributeType)'. Written by hand on 2026-12-12: the enum
      'QSGGeometry.AttributeType' stands beside this class inside
      'QSGGeometry', where the body of this class cannot name it, so the
      signature takes any object in its place and the function casts it
      here, before C++, as worktoy's dispatch casts for every enum: a
      member as it is, its name, or its number.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-attribute.html

      Parameters
      ----------

      pos : int
        Passed on as it is.

      tupleSize : int
        Passed on as it is.

      primitiveType : int
        Passed on as it is.

      attributeType : QSGGeometry.AttributeType
        A member, or its name or number; see '_memberOf'. Passed on as its
        number.

      Returns
      -------

      QSGGeometry.Attribute
        A new cute QSGGeometry::Attribute around the copy Qt gave back.
        Python owns it.

      Raises
      ------

      TypeException
        'attributeType' is no member of 'QSGGeometry.AttributeType', nor
        the name or the number of one.
      """
      member = CuteMixin._memberOf(
          QSGGeometry.AttributeType, attributeType, 'attributeType')
      #  Attribute QSGGeometry::Attribute::createWithAttributeType(int pos,
      #      int tupleSize, int primitiveType, AttributeType attributeType)
      address = Rituals.callFrom(
          'QtQuick',
          'ritual_ZN11QSGGeometry9Attribute23createWithAttributeTypeEiiiNS_'
          '13AttributeTypeE',
          pos, tupleSize, primitiveType, member.value,
      )
      return QSGGeometry.Attribute._cuteOwning(address)

  class AttributeSet(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGeometry::AttributeSet: a plain Python object
    standing in front of one C++ QSGGeometry::AttributeSet.

    C++ hands a QSGGeometry::AttributeSet around as a copy, so every C++
    QSGGeometry::AttributeSet behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGGeometry::AttributeSet yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGGeometry::AttributeSet that Python can read are attributes, 3 in all:
    'count', 'stride', 'attributes'; see the section 'NAMESPACE'.

    A geometry with vertices of a form of its own is made so:

      floats = QSGGeometry.Type.FloatType.value
      form = QSGGeometry.AttributeSet()
      form.attributes = [
          QSGGeometry.Attribute.create(0, 2, floats, True),
          QSGGeometry.Attribute.create(1, 4, floats)]
      form.stride = 24
      geometry = QSGGeometry(form, 3)

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGeometry::AttributeSet::~AttributeSet()': the destructor:
      Python removes its C++ QSGGeometry::AttributeSet by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGGeometry::AttributeSet is created by
      'QSGGeometry::AttributeSet(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGeometry::AttributeSet back gives a copy the
      ritual made for Python, in a new cute QSGGeometry::AttributeSet.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGeometry::AttributeSet'

    #  Qt's '~QSGGeometry::AttributeSet()'. Naming it makes this a value
    #  class: Python owns every C++ QSGGeometry::AttributeSet behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QSGGeometry12AttributeSetD1Ev'

    #  Fallback Variables

    #  Private Variables
    #  The memory the attributes a program wrote stand in, which this set and
    #  each copy of it hold; None for a set of Qt, whose attributes stay. And
    #  how many attributes stand where the C++ object says, whatever its
    #  'count' says.
    __attributes_held__: Optional[Any] = None
    __attributes_there__: int = 0

    #  Public Variables
    #  The data members of Qt's QSGGeometry::AttributeSet, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    count = Field()
    stride = Field()
    attributes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int QSGGeometry::AttributeSet::count'.
      """
      #  reads the data member int QSGGeometry::AttributeSet::count
      return self.uglySide.call(
          'ritual_get_11QSGGeometry12AttributeSet5count',
      )

    @stride.GET
    def _getStride(self) -> int:
      """
      Reads Qt's data member 'int QSGGeometry::AttributeSet::stride'.
      """
      #  reads the data member int QSGGeometry::AttributeSet::stride
      return self.uglySide.call(
          'ritual_get_11QSGGeometry12AttributeSet6stride',
      )

    @attributes.GET
    def _getAttributes(self) -> Tuple[QSGGeometry.Attribute, ...]:
      """
      Reads Qt's data member 'const Attribute *
      QSGGeometry::AttributeSet::attributes' as what it stands for in C++:
      the first 'count' of the attributes there, each a copy, as C++ lets
      nobody change them through this member.
      """
      #  reads the data member const Attribute *
      #      QSGGeometry::AttributeSet::attributes
      address = self.uglySide.call(
          'ritual_get_11QSGGeometry12AttributeSet10attributes',
      )
      return QSGGeometry._cuteAttributesAt(
          address, min(self.count, self.__attributes_there__))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSGGeometry::AttributeSet::count'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int QSGGeometry::AttributeSet::count
      self.uglySide.call(
          'ritual_set_11QSGGeometry12AttributeSet5count', value,
      )

    @stride.SET
    def _setStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSGGeometry::AttributeSet::stride'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stride', value, int)
      #  writes the data member int QSGGeometry::AttributeSet::stride
      self.uglySide.call(
          'ritual_set_11QSGGeometry12AttributeSet6stride', value,
      )

    @attributes.SET
    def _setAttributes(self, value: List[QSGGeometry.Attribute]) -> None:
      """
      Writes Qt's data member 'const Attribute *
      QSGGeometry::AttributeSet::attributes', and 'count' with it. Where C++
      takes the address of an array the program keeps, a list or a tuple of
      attributes is taken here: they are copied into one array, which lives
      as long as this set and its copies. Anything else is refused with
      'TypeException', and nothing is changed.
      """
      if not isinstance(value, (list, tuple)):
        raise TypeException('attributes', value, list, tuple)
      for each in value:
        if not isinstance(each, QSGGeometry.Attribute):
          raise TypeException('attributes', each, QSGGeometry.Attribute)
      size = QSGGeometry._cuteAttributeSize()
      held = (ctypes.c_uint32 * (
          len(value) * size // ctypes.sizeof(ctypes.c_uint32)))()
      start = ctypes.addressof(held)
      for place, each in enumerate(value):
        ctypes.memmove(
            start + place * size,
            self._valueOf(each, 'QSGGeometry::Attribute'), size)
      #  writes the data member const Attribute *
      #      QSGGeometry::AttributeSet::attributes
      self.uglySide.call(
          'ritual_set_11QSGGeometry12AttributeSet10attributes',
          start if value else None,
      )
      self.__attributes_held__ = held
      self.__attributes_there__ = len(value)
      self.count = len(value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AttributeSet:
      """
      Gives a new QSGGeometry::AttributeSet made by Qt's copy constructor: a
      C++ QSGGeometry::AttributeSet of its own, which Python owns, holding
      what this one holds.
      """
      return QSGGeometry.AttributeSet(self)

    def __deepcopy__(self, memo: dict) -> AttributeSet:
      """As '__copy__': C++ copies a QSGGeometry::AttributeSet whole."""
      return QSGGeometry.AttributeSet(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGGeometry::AttributeSet::AttributeSet()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-attributeset.html#AttributeSet
      """
      #  QSGGeometry::AttributeSet::AttributeSet()
      self._noteCreation(QSGGeometry.AttributeSet, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry12AttributeSetC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.AttributeSet) -> None:
      """
      Calls Qt's 'QSGGeometry::AttributeSet::AttributeSet(const
      QSGGeometry::AttributeSet &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-attributeset.html#AttributeSet

      Parameters
      ----------

      other : QSGGeometry.AttributeSet
        Passed on as a value: Qt reads the C++ QSGGeometry::AttributeSet,
        which stays Python's own.
      """
      #  QSGGeometry::AttributeSet::AttributeSet(const
      #      QSGGeometry::AttributeSet &other)
      self._noteCreation(QSGGeometry.AttributeSet, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry12AttributeSetC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()
      #  The copy names the same attributes, so it holds them as well.
      self.__attributes_held__ = other.__attributes_held__
      self.__attributes_there__ = other.__attributes_there__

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

  class ColoredPoint2D(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGeometry::ColoredPoint2D: a plain Python object
    standing in front of one C++ QSGGeometry::ColoredPoint2D.

    C++ hands a QSGGeometry::ColoredPoint2D around as a copy, so every C++
    QSGGeometry::ColoredPoint2D behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSGGeometry::ColoredPoint2D that has a ritual and
    that Python can call so far, 1 name in all: 'set'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGGeometry::ColoredPoint2D that Python can read are attributes, 6 in
    all: 'x', 'y', 'r', 'g', 'b', 'a'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGeometry::ColoredPoint2D::~ColoredPoint2D()': the destructor:
      Python removes its C++ QSGGeometry::ColoredPoint2D by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGGeometry::ColoredPoint2D is created by
      'QSGGeometry::ColoredPoint2D(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGeometry::ColoredPoint2D back gives a copy the
      ritual made for Python, in a new cute QSGGeometry::ColoredPoint2D.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGeometry::ColoredPoint2D'

    #  Knows when Qt has given the vertices other memory; see
    #  '_cuteVertexAt'.
    __ugly_class__ = SceneUgly

    #  Qt's '~QSGGeometry::ColoredPoint2D()'. Naming it makes this a value
    #  class: Python owns every C++ QSGGeometry::ColoredPoint2D behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QSGGeometry14ColoredPoint2DD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGeometry::ColoredPoint2D, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x = Field()
    y = Field()
    r = Field()
    g = Field()
    b = Field()
    a = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::ColoredPoint2D::x'.
      """
      #  reads the data member float QSGGeometry::ColoredPoint2D::x
      return self.uglySide.call('ritual_get_11QSGGeometry14ColoredPoint2D1x')

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::ColoredPoint2D::y'.
      """
      #  reads the data member float QSGGeometry::ColoredPoint2D::y
      return self.uglySide.call('ritual_get_11QSGGeometry14ColoredPoint2D1y')

    @r.GET
    def _getR(self) -> int:
      """
      Reads Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::r'.
      """
      #  reads the data member unsigned char QSGGeometry::ColoredPoint2D::r
      return self.uglySide.call('ritual_get_11QSGGeometry14ColoredPoint2D1r')

    @g.GET
    def _getG(self) -> int:
      """
      Reads Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::g'.
      """
      #  reads the data member unsigned char QSGGeometry::ColoredPoint2D::g
      return self.uglySide.call('ritual_get_11QSGGeometry14ColoredPoint2D1g')

    @b.GET
    def _getB(self) -> int:
      """
      Reads Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::b'.
      """
      #  reads the data member unsigned char QSGGeometry::ColoredPoint2D::b
      return self.uglySide.call('ritual_get_11QSGGeometry14ColoredPoint2D1b')

    @a.GET
    def _getA(self) -> int:
      """
      Reads Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::a'.
      """
      #  reads the data member unsigned char QSGGeometry::ColoredPoint2D::a
      return self.uglySide.call('ritual_get_11QSGGeometry14ColoredPoint2D1a')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::ColoredPoint2D::x'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member float QSGGeometry::ColoredPoint2D::x
      self.uglySide.call('ritual_set_11QSGGeometry14ColoredPoint2D1x', value)

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::ColoredPoint2D::y'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member float QSGGeometry::ColoredPoint2D::y
      self.uglySide.call('ritual_set_11QSGGeometry14ColoredPoint2D1y', value)

    @r.SET
    def _setR(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::r'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('r', value, int)
      #  writes the data member unsigned char QSGGeometry::ColoredPoint2D::r
      self.uglySide.call('ritual_set_11QSGGeometry14ColoredPoint2D1r', value)

    @g.SET
    def _setG(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::g'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('g', value, int)
      #  writes the data member unsigned char QSGGeometry::ColoredPoint2D::g
      self.uglySide.call('ritual_set_11QSGGeometry14ColoredPoint2D1g', value)

    @b.SET
    def _setB(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::b'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('b', value, int)
      #  writes the data member unsigned char QSGGeometry::ColoredPoint2D::b
      self.uglySide.call('ritual_set_11QSGGeometry14ColoredPoint2D1b', value)

    @a.SET
    def _setA(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned char QSGGeometry::ColoredPoint2D::a'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('a', value, int)
      #  writes the data member unsigned char QSGGeometry::ColoredPoint2D::a
      self.uglySide.call('ritual_set_11QSGGeometry14ColoredPoint2D1a', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ColoredPoint2D:
      """
      Gives a new QSGGeometry::ColoredPoint2D made by Qt's copy constructor:
      a C++ QSGGeometry::ColoredPoint2D of its own, which Python owns,
      holding what this one holds.
      """
      return QSGGeometry.ColoredPoint2D(self)

    def __deepcopy__(self, memo: dict) -> ColoredPoint2D:
      """As '__copy__': C++ copies a QSGGeometry::ColoredPoint2D whole."""
      return QSGGeometry.ColoredPoint2D(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGGeometry::ColoredPoint2D::ColoredPoint2D()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-coloredpoint2d.html#ColoredPoint2D
      """
      #  QSGGeometry::ColoredPoint2D::ColoredPoint2D()
      self._noteCreation(
          QSGGeometry.ColoredPoint2D, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN11QSGGeometry14ColoredPoint2DC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.ColoredPoint2D) -> None:
      """
      Calls Qt's 'QSGGeometry::ColoredPoint2D::ColoredPoint2D(const
      QSGGeometry::ColoredPoint2D &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-coloredpoint2d.html#ColoredPoint2D

      Parameters
      ----------

      other : QSGGeometry.ColoredPoint2D
        Passed on as a value: Qt reads the C++ QSGGeometry::ColoredPoint2D,
        which stays Python's own.
      """
      #  QSGGeometry::ColoredPoint2D::ColoredPoint2D(const
      #      QSGGeometry::ColoredPoint2D &other)
      self._noteCreation(
          QSGGeometry.ColoredPoint2D, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN11QSGGeometry14ColoredPoint2DC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

    @overload(float, float, int, int, int, int)
    def set(
        self,
        nx: float,
        ny: float,
        nr: int,
        ng: int,
        nb: int,
        na: int,
    ) -> None:
      """
      Calls Qt's 'void QSGGeometry::ColoredPoint2D::set(float nx, float ny,
      uchar nr, uchar ng, uchar nb, uchar na)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-coloredpoint2d.html#set

      Parameters
      ----------

      nx : float
        Passed on as it is.

      ny : float
        Passed on as it is.

      nr : int
        Passed on as it is.

      ng : int
        Passed on as it is.

      nb : int
        Passed on as it is.

      na : int
        Passed on as it is.
      """
      #  void QSGGeometry::ColoredPoint2D::set(float nx, float ny, uchar nr,
      #      uchar ng, uchar nb, uchar na)
      self.uglySide.call(
          'ritual_ZN11QSGGeometry14ColoredPoint2D3setEffhhhh',
          nx, ny, nr, ng, nb, na,
      )

  class Point2D(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGeometry::Point2D: a plain Python object
    standing in front of one C++ QSGGeometry::Point2D.

    C++ hands a QSGGeometry::Point2D around as a copy, so every C++
    QSGGeometry::Point2D behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGGeometry::Point2D that has a ritual and that
    Python can call so far, 1 name in all: 'set'. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QSGGeometry::Point2D
    that Python can read are attributes, 2 in all: 'x', 'y'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGeometry::Point2D::~Point2D()': the destructor: Python removes
      its C++ QSGGeometry::Point2D by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGGeometry::Point2D is created by 'QSGGeometry::Point2D(...)'
      at once where it is handed a cute object, a list, a map or memory,
      which Qt reads as it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGeometry::Point2D back gives a copy the ritual
      made for Python, in a new cute QSGGeometry::Point2D.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGeometry::Point2D'

    #  Knows when Qt has given the vertices other memory; see
    #  '_cuteVertexAt'.
    __ugly_class__ = SceneUgly

    #  Qt's '~QSGGeometry::Point2D()'. Naming it makes this a value class:
    #  Python owns every C++ QSGGeometry::Point2D behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QSGGeometry7Point2DD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGeometry::Point2D, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    x = Field()
    y = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::Point2D::x'.
      """
      #  reads the data member float QSGGeometry::Point2D::x
      return self.uglySide.call('ritual_get_11QSGGeometry7Point2D1x')

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::Point2D::y'.
      """
      #  reads the data member float QSGGeometry::Point2D::y
      return self.uglySide.call('ritual_get_11QSGGeometry7Point2D1y')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::Point2D::x'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member float QSGGeometry::Point2D::x
      self.uglySide.call('ritual_set_11QSGGeometry7Point2D1x', value)

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::Point2D::y'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member float QSGGeometry::Point2D::y
      self.uglySide.call('ritual_set_11QSGGeometry7Point2D1y', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Point2D:
      """
      Gives a new QSGGeometry::Point2D made by Qt's copy constructor: a C++
      QSGGeometry::Point2D of its own, which Python owns, holding what this
      one holds.
      """
      return QSGGeometry.Point2D(self)

    def __deepcopy__(self, memo: dict) -> Point2D:
      """As '__copy__': C++ copies a QSGGeometry::Point2D whole."""
      return QSGGeometry.Point2D(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSGGeometry::Point2D::Point2D()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qsggeometry-point2d.html#Point2D
      """
      #  QSGGeometry::Point2D::Point2D()
      self._noteCreation(QSGGeometry.Point2D, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry7Point2DC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.Point2D) -> None:
      """
      Calls Qt's 'QSGGeometry::Point2D::Point2D(const QSGGeometry::Point2D
      &other)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words: https://doc.qt.io/qt-6/qsggeometry-point2d.html#Point2D

      Parameters
      ----------

      other : QSGGeometry.Point2D
        Passed on as a value: Qt reads the C++ QSGGeometry::Point2D, which
        stays Python's own.
      """
      #  QSGGeometry::Point2D::Point2D(const QSGGeometry::Point2D &other)
      self._noteCreation(QSGGeometry.Point2D, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN11QSGGeometry7Point2DC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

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

    @overload(float, float)
    def set(self, nx: float, ny: float) -> None:
      """
      Calls Qt's 'void QSGGeometry::Point2D::set(float nx, float ny)'.

      Qt's own words: https://doc.qt.io/qt-6/qsggeometry-point2d.html#set

      Parameters
      ----------

      nx : float
        Passed on as it is.

      ny : float
        Passed on as it is.
      """
      #  void QSGGeometry::Point2D::set(float nx, float ny)
      self.uglySide.call('ritual_ZN11QSGGeometry7Point2D3setEff', nx, ny)

  class TexturedPoint2D(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGGeometry::TexturedPoint2D: a plain Python object
    standing in front of one C++ QSGGeometry::TexturedPoint2D.

    C++ hands a QSGGeometry::TexturedPoint2D around as a copy, so every C++
    QSGGeometry::TexturedPoint2D behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSGGeometry::TexturedPoint2D that has a ritual and
    that Python can call so far, 1 name in all: 'set'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGGeometry::TexturedPoint2D that Python can read are attributes, 4 in
    all: 'x', 'y', 'tx', 'ty'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGeometry::TexturedPoint2D::~TexturedPoint2D()': the
      destructor: Python removes its C++ QSGGeometry::TexturedPoint2D by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QSGGeometry::TexturedPoint2D is created by
      'QSGGeometry::TexturedPoint2D(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGGeometry::TexturedPoint2D back gives a copy the
      ritual made for Python, in a new cute QSGGeometry::TexturedPoint2D.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGGeometry::TexturedPoint2D'

    #  Knows when Qt has given the vertices other memory; see
    #  '_cuteVertexAt'.
    __ugly_class__ = SceneUgly

    #  Qt's '~QSGGeometry::TexturedPoint2D()'. Naming it makes this a value
    #  class: Python owns every C++ QSGGeometry::TexturedPoint2D behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QSGGeometry15TexturedPoint2DD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGGeometry::TexturedPoint2D, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x = Field()
    y = Field()
    tx = Field()
    ty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::TexturedPoint2D::x'.
      """
      #  reads the data member float QSGGeometry::TexturedPoint2D::x
      return self.uglySide.call(
          'ritual_get_11QSGGeometry15TexturedPoint2D1x',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::TexturedPoint2D::y'.
      """
      #  reads the data member float QSGGeometry::TexturedPoint2D::y
      return self.uglySide.call(
          'ritual_get_11QSGGeometry15TexturedPoint2D1y',
      )

    @tx.GET
    def _getTx(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::TexturedPoint2D::tx'.
      """
      #  reads the data member float QSGGeometry::TexturedPoint2D::tx
      return self.uglySide.call(
          'ritual_get_11QSGGeometry15TexturedPoint2D2tx',
      )

    @ty.GET
    def _getTy(self) -> float:
      """
      Reads Qt's data member 'float QSGGeometry::TexturedPoint2D::ty'.
      """
      #  reads the data member float QSGGeometry::TexturedPoint2D::ty
      return self.uglySide.call(
          'ritual_get_11QSGGeometry15TexturedPoint2D2ty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::TexturedPoint2D::x'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member float QSGGeometry::TexturedPoint2D::x
      self.uglySide.call(
          'ritual_set_11QSGGeometry15TexturedPoint2D1x', value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::TexturedPoint2D::y'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member float QSGGeometry::TexturedPoint2D::y
      self.uglySide.call(
          'ritual_set_11QSGGeometry15TexturedPoint2D1y', value,
      )

    @tx.SET
    def _setTx(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::TexturedPoint2D::tx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tx', value, int, float)
      #  writes the data member float QSGGeometry::TexturedPoint2D::tx
      self.uglySide.call(
          'ritual_set_11QSGGeometry15TexturedPoint2D2tx', value,
      )

    @ty.SET
    def _setTy(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGGeometry::TexturedPoint2D::ty'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('ty', value, int, float)
      #  writes the data member float QSGGeometry::TexturedPoint2D::ty
      self.uglySide.call(
          'ritual_set_11QSGGeometry15TexturedPoint2D2ty', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TexturedPoint2D:
      """
      Gives a new QSGGeometry::TexturedPoint2D made by Qt's copy constructor:
      a C++ QSGGeometry::TexturedPoint2D of its own, which Python owns,
      holding what this one holds.
      """
      return QSGGeometry.TexturedPoint2D(self)

    def __deepcopy__(self, memo: dict) -> TexturedPoint2D:
      """As '__copy__': C++ copies a QSGGeometry::TexturedPoint2D whole."""
      return QSGGeometry.TexturedPoint2D(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGGeometry::TexturedPoint2D::TexturedPoint2D()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-texturedpoint2d.html#TexturedPoint2D
      """
      #  QSGGeometry::TexturedPoint2D::TexturedPoint2D()
      self._noteCreation(
          QSGGeometry.TexturedPoint2D, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN11QSGGeometry15TexturedPoint2DC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.TexturedPoint2D) -> None:
      """
      Calls Qt's 'QSGGeometry::TexturedPoint2D::TexturedPoint2D(const
      QSGGeometry::TexturedPoint2D &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-texturedpoint2d.html#TexturedPoint2D

      Parameters
      ----------

      other : QSGGeometry.TexturedPoint2D
        Passed on as a value: Qt reads the C++ QSGGeometry::TexturedPoint2D,
        which stays Python's own.
      """
      #  QSGGeometry::TexturedPoint2D::TexturedPoint2D(const
      #      QSGGeometry::TexturedPoint2D &other)
      self._noteCreation(
          QSGGeometry.TexturedPoint2D, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN11QSGGeometry15TexturedPoint2DC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

    @overload(float, float, float, float)
    def set(self, nx: float, ny: float, ntx: float, nty: float) -> None:
      """
      Calls Qt's 'void QSGGeometry::TexturedPoint2D::set(float nx, float ny,
      float ntx, float nty)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsggeometry-texturedpoint2d.html#set

      Parameters
      ----------

      nx : float
        Passed on as it is.

      ny : float
        Passed on as it is.

      ntx : float
        Passed on as it is.

      nty : float
        Passed on as it is.
      """
      #  void QSGGeometry::TexturedPoint2D::set(float nx, float ny, float
      #      ntx, float nty)
      self.uglySide.call(
          'ritual_ZN11QSGGeometry15TexturedPoint2D3setEffff',
          nx, ny, ntx, nty,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultAttributes_Point2D() -> AttributeSet:
    """
    Calls Qt's 'const AttributeSet
    &QSGGeometry::defaultAttributes_Point2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#defaultAttributes_Point2D

    Returns
    -------

    AttributeSet
      A new cute QSGGeometry::AttributeSet around the copy Qt gave back.
      Python owns it; its attributes are Qt's own.
    """
    #  const AttributeSet &QSGGeometry::defaultAttributes_Point2D()
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGGeometry25defaultAttributes_Point2DEv',
    )
    return QSGGeometry._cuteOfQt(address)

  @staticmethod
  def defaultAttributes_TexturedPoint2D() -> AttributeSet:
    """
    Calls Qt's 'const AttributeSet
    &QSGGeometry::defaultAttributes_TexturedPoint2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#defaultAttributes_TexturedPoint2D

    Returns
    -------

    AttributeSet
      A new cute QSGGeometry::AttributeSet around the copy Qt gave back.
      Python owns it; its attributes are Qt's own.
    """
    #  const AttributeSet &QSGGeometry::defaultAttributes_TexturedPoint2D()
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN11QSGGeometry33defaultAttributes_TexturedPoint2DEv',
    )
    return QSGGeometry._cuteOfQt(address)

  @staticmethod
  def defaultAttributes_ColoredPoint2D() -> AttributeSet:
    """
    Calls Qt's 'const AttributeSet
    &QSGGeometry::defaultAttributes_ColoredPoint2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#defaultAttributes_ColoredPoint2D

    Returns
    -------

    AttributeSet
      A new cute QSGGeometry::AttributeSet around the copy Qt gave back.
      Python owns it; its attributes are Qt's own.
    """
    #  const AttributeSet &QSGGeometry::defaultAttributes_ColoredPoint2D()
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN11QSGGeometry32defaultAttributes_ColoredPoint2DEv',
    )
    return QSGGeometry._cuteOfQt(address)

  @staticmethod
  @overload(THIS, QRectF)
  def updateRectGeometry(g: QSGGeometry, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGGeometry::updateRectGeometry(QSGGeometry *g, const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#updateRectGeometry

    Parameters
    ----------

    g : QSGGeometry
      Passed on as the address of its C++ object, which stays Python's own:
      Qt writes its first four vertices and lets go of it.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Raises
    ------

    ValueError
      The vertices are not of the form of 'defaultAttributes_Point2D',
      or there are fewer than four: Qt looks at neither.
    """
    g._cuteLookAtForm('Point2D', 'QSGGeometry::updateRectGeometry', 4)
    #  void QSGGeometry::updateRectGeometry(QSGGeometry *g, const QRectF
    #      &rect)
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGGeometry18updateRectGeometryEPS_RK6QRectF',
        CuteMixin._lentAddressOf(g), CuteMixin._valueOf(rect),
    )

  @staticmethod
  @overload(THIS, QRectF, QRectF)
  def updateTexturedRectGeometry(
      g: QSGGeometry,
      rect: QRectF,
      sourceRect: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QSGGeometry::updateTexturedRectGeometry(QSGGeometry *g,
    const QRectF &rect, const QRectF &sourceRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#updateTexturedRectGeometry

    Parameters
    ----------

    g : QSGGeometry
      Passed on as the address of its C++ object, which stays Python's own:
      Qt writes its first four vertices and lets go of it.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    sourceRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Raises
    ------

    ValueError
      The vertices are not of the form of
      'defaultAttributes_TexturedPoint2D', or there are fewer than four: Qt
      looks at neither.
    """
    g._cuteLookAtForm(
        'TexturedPoint2D', 'QSGGeometry::updateTexturedRectGeometry', 4)
    #  void QSGGeometry::updateTexturedRectGeometry(QSGGeometry *g, const
    #      QRectF &rect, const QRectF &sourceRect)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN11QSGGeometry26updateTexturedRectGeometryEPS_RK6QRectFS3_',
        CuteMixin._lentAddressOf(g), CuteMixin._valueOf(rect),
        CuteMixin._valueOf(sourceRect),
    )

  @staticmethod
  @overload(THIS, QRectF)
  def updateColoredRectGeometry(
      g: QSGGeometry,
      rect: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QSGGeometry::updateColoredRectGeometry(QSGGeometry *g,
    const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#updateColoredRectGeometry

    Parameters
    ----------

    g : QSGGeometry
      Passed on as the address of its C++ object, which stays Python's own:
      Qt writes its first four vertices and lets go of it.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Raises
    ------

    ValueError
      The vertices are not of the form of 'defaultAttributes_ColoredPoint2D',
      or there are fewer than four: Qt looks at neither.
    """
    g._cuteLookAtForm(
        'ColoredPoint2D', 'QSGGeometry::updateColoredRectGeometry', 4)
    #  void QSGGeometry::updateColoredRectGeometry(QSGGeometry *g, const
    #      QRectF &rect)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN11QSGGeometry25updateColoredRectGeometryEPS_RK6QRectF',
        CuteMixin._lentAddressOf(g), CuteMixin._valueOf(rect),
    )

  @staticmethod
  def _cuteAttributeSize() -> int:
    """Gives how many bytes one C++ QSGGeometry::Attribute has, as Qt's
    meta-type of it says."""
    from ..QtCore import QMetaType
    return QMetaType.fromType(QSGGeometry.Attribute).sizeOf()

  @staticmethod
  def _cuteAttributesAt(
      address: Optional[int],
      count: int,
  ) -> Tuple[Attribute, ...]:
    """Gives a copy of each of so many attributes, the first of which is at
    an address, which Python owns: C++ lets nobody change them there. None
    for a count of 0 or less."""
    if count <= 0:
      return ()
    size = QSGGeometry._cuteAttributeSize()
    return (*(QSGGeometry.Attribute._cuteOwning(Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGGeometry9AttributeC1ERKS0_',
        address + place * size,
    )) for place in range(count)),)

  @staticmethod
  def _cuteOfQt(address: int) -> AttributeSet:
    """Gives the cute AttributeSet around the copy a ritual made of one of
    Qt's own, whose attributes are as many as it says and stay as long as
    the program runs."""
    given = QSGGeometry.AttributeSet._cuteOwning(address)
    given.__attributes_there__ = given.count
    return given

  @staticmethod
  def _cuteLookAtSet(attribs: AttributeSet) -> None:
    """
    Looks whether Qt can read vertices by an AttributeSet: whether as many
    attributes are there as 'count' says, and each stands inside the
    'stride' bytes of a vertex, one after the other, as Qt has them. Qt looks
    at none of it, and would read and write past the vertices.

    Raises
    ------

    ValueError
      It is not so.
    """
    there, count = attribs.__attributes_there__, attribs.count
    if not 0 < count <= there:
      infoSpec = """The 'count' of the AttributeSet is %d, and it has %d
      attributes: write its 'attributes' first."""
      raise ValueError(' '.join((infoSpec % (count, there)).split()))
    size = 0
    for each in attribs.attributes:
      width = QSGGeometry.__type_sizes__.get(each.type, None)
      if width is None or each.tupleSize < 1:
        infoSpec = """An attribute of %d numbers of the type %d is none: the
        type is one of 'QSGGeometry.Type'."""
        info = infoSpec % (each.tupleSize, each.type)
        raise ValueError(' '.join(info.split()))
      size += each.tupleSize * width
    if size > attribs.stride:
      infoSpec = """The attributes of the AttributeSet take %d bytes, and its
      'stride' leaves %d for a vertex."""
      raise ValueError(' '.join((infoSpec % (size, attribs.stride)).split()))

  @staticmethod
  def _cuteLookAtSizes(
      stride: int,
      vertexCount: int,
      indexCount: int,
      function: str,
  ) -> None:
    """
    Looks whether there may be so many vertices of 'stride' bytes and so many
    indexes, before a function of Qt asks for memory for them: Qt counts the
    bytes in an int, four for an index at most, and ends the program where
    there is no such memory.

    Raises
    ------

    ValueError
      A count is negative, or Qt's int overflows.

    MemoryError
      The system has no room for so many.
    """
    size = stride * vertexCount + 4 * indexCount
    if vertexCount < 0 or indexCount < 0 or size > 2 ** 31 - 1:
      infoSpec = """Qt's '%s' cannot make %d vertices of %d bytes and %d
      indexes: no count is negative, and Qt counts the bytes in an int."""
      info = infoSpec % (function, vertexCount, stride, indexCount)
      raise ValueError(' '.join(info.split()))
    CuteMixin._roomFor(size, 1, function)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGeometry'

  #  Knows when Qt has removed the C++ object.
  __ugly_class__ = SceneUgly

  #  Qt's '~QSGGeometry()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QSGGeometry behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN11QSGGeometryD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  How many bytes one number of each 'QSGGeometry.Type' has, by the number
  #  of the member. Qt adds them up to find where an attribute stands in a
  #  vertex, and looks at none ('size_of_type' of qsgbatchrenderer.cpp).
  __type_sizes__ = {
      5120: 1, 5121: 1, 5122: 2, 5123: 2, 5124: 4, 5125: 4, 5126: 4,
      5127: 2, 5128: 3, 5129: 4, 5130: 8,
  }
  #  The form of the vertices Qt has a class for, as Qt asserts it: how many
  #  bytes a vertex has, and the position, the tupleSize and the type of each
  #  attribute.
  __vertex_forms__ = {
      'Point2D': (8, ((0, 2, 5126),)),
      'TexturedPoint2D': (16, ((0, 2, 5126), (1, 2, 5126))),
      'ColoredPoint2D': (12, ((0, 2, 5126), (1, 4, 5121))),
  }
  #  How many vertices and how many indexes there is memory for, and how many
  #  were in use as that was noted; see '_cuteRooms'.
  __rooms_noted__: Optional[Tuple[Tuple[int, int], Tuple[int, int]]] = None
  #  Each vertex read that a program still has, weakly, by where it is; and
  #  each 'memoryview' given that is still there, weakly, with the array of
  #  'ctypes' it looks through; see '_cuteMoves'.
  __vertices_read__: Optional[Any] = None
  __views_given__: Tuple[Any, ...] = ()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawingMode(self) -> int:
    """
    Calls Qt's 'unsigned int QSGGeometry::drawingMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#drawingMode
    """
    #  unsigned int QSGGeometry::drawingMode() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry11drawingModeEv')

  def vertexCount(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::vertexCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#vertexCount
    """
    #  int QSGGeometry::vertexCount() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry11vertexCountEv')

  def indexType(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::indexType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#indexType
    """
    #  int QSGGeometry::indexType() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry9indexTypeEv')

  def indexCount(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::indexCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#indexCount
    """
    #  int QSGGeometry::indexCount() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry10indexCountEv')

  def sizeOfIndex(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::sizeOfIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#sizeOfIndex
    """
    #  int QSGGeometry::sizeOfIndex() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry11sizeOfIndexEv')

  def indexDataAsUInt(self) -> memoryview:
    """
    Calls Qt's 'uint *QSGGeometry::indexDataAsUInt()', and gives the indexes
    it points at as a 'memoryview' of whole numbers, which Python can read
    and write: 'geometry.indexDataAsUInt()[0] = 2'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#indexDataAsUInt-1

    Returns
    -------

    memoryview
      The 'indexCount' indexes, of the format 'I'. Empty where there are
      none. See '_cuteView'.

    Raises
    ------

    ValueError
      The 'indexType' of the geometry is not 'UnsignedIntType', as Qt asserts
      it.
    """
    self._cuteLookAtIndexes('UnsignedIntType')
    #  uint *QSGGeometry::indexDataAsUInt()
    address = self.uglySide.call('ritual_ZN11QSGGeometry15indexDataAsUIntEv')
    return self._cuteView(address, 4 * self.indexCount(), 'I')

  def indexDataAsUShort(self) -> memoryview:
    """
    Calls Qt's 'quint16 *QSGGeometry::indexDataAsUShort()', and gives the
    indexes it points at as a 'memoryview' of whole numbers, which Python can
    read and write: 'geometry.indexDataAsUShort()[0] = 2'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#indexDataAsUShort-1

    Returns
    -------

    memoryview
      The 'indexCount' indexes, of the format 'H'. Empty where there are
      none. See '_cuteView'.

    Raises
    ------

    ValueError
      The 'indexType' of the geometry is not 'UnsignedShortType', as Qt
      asserts it.
    """
    self._cuteLookAtIndexes('UnsignedShortType')
    #  quint16 *QSGGeometry::indexDataAsUShort()
    address = self.uglySide.call(
        'ritual_ZN11QSGGeometry17indexDataAsUShortEv')
    return self._cuteView(address, 2 * self.indexCount(), 'H')

  def attributeCount(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::attributeCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#attributeCount
    """
    #  int QSGGeometry::attributeCount() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry14attributeCountEv')

  def attributes(self) -> Tuple[Attribute, ...]:
    """
    Calls Qt's 'const Attribute *QSGGeometry::attributes() const', and gives
    all the attributes that start where it points: 'attributes()[i]', as in
    C++.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#attributes

    Returns
    -------

    Tuple[Attribute, ...]
      A copy of each of the 'attributeCount' attributes, as C++ lets nobody
      change them there. Python owns the copies.
    """
    #  const Attribute *QSGGeometry::attributes() const
    return QSGGeometry._cuteAttributesAt(
        self.uglySide.call('ritual_ZNK11QSGGeometry10attributesEv'),
        self.attributeCount())

  def sizeOfVertex(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::sizeOfVertex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#sizeOfVertex
    """
    #  int QSGGeometry::sizeOfVertex() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry12sizeOfVertexEv')

  def indexDataPattern(self) -> DataPattern:
    """
    Calls Qt's 'DataPattern QSGGeometry::indexDataPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#indexDataPattern

    Returns
    -------

    DataPattern
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'DataPattern(number)'
      gives.
    """
    #  DataPattern QSGGeometry::indexDataPattern() const
    return QSGGeometry.DataPattern(self.uglySide.call(
        'ritual_ZNK11QSGGeometry16indexDataPatternEv',
    ))

  def vertexDataPattern(self) -> DataPattern:
    """
    Calls Qt's 'DataPattern QSGGeometry::vertexDataPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#vertexDataPattern

    Returns
    -------

    DataPattern
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'DataPattern(number)'
      gives.
    """
    #  DataPattern QSGGeometry::vertexDataPattern() const
    return QSGGeometry.DataPattern(self.uglySide.call(
        'ritual_ZNK11QSGGeometry17vertexDataPatternEv',
    ))

  def lineWidth(self) -> float:
    """
    Calls Qt's 'float QSGGeometry::lineWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#lineWidth
    """
    #  float QSGGeometry::lineWidth() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry9lineWidthEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setDrawingMode(self, mode: int) -> None:
    """
    Calls Qt's 'void QSGGeometry::setDrawingMode(unsigned int mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#setDrawingMode

    Parameters
    ----------

    mode : int
      Passed on as it is.
    """
    #  void QSGGeometry::setDrawingMode(unsigned int mode)
    self.uglySide.call('ritual_ZN11QSGGeometry14setDrawingModeEj', mode)

  @overload(int)
  def setVertexCount(self, count: int) -> None:
    """
    Calls Qt's 'void QSGGeometry::setVertexCount(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#setVertexCount

    Parameters
    ----------

    count : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'count' is negative, or more than there is memory for: Qt looks at
      neither, and says that its caller has to. 'allocate' makes more.
    """
    rooms = self._cuteRooms()
    if not 0 <= count <= rooms[0]:
      infoSpec = """This QSGGeometry has memory for %d vertices, not for %d:
      'allocate' makes more."""
      raise ValueError(' '.join((infoSpec % (rooms[0], count)).split()))
    #  void QSGGeometry::setVertexCount(int count)
    self.uglySide.call('ritual_ZN11QSGGeometry14setVertexCountEi', count)
    self.__rooms_noted__ = rooms, (count, self.indexCount())

  @overload(int)
  def setIndexCount(self, count: int) -> None:
    """
    Calls Qt's 'void QSGGeometry::setIndexCount(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#setIndexCount

    Parameters
    ----------

    count : int
      Passed on as it is.

    Raises
    ------

    ValueError
      'count' is negative, or more than there is memory for: Qt looks at
      neither, and says that its caller has to. 'allocate' makes more.
    """
    rooms = self._cuteRooms()
    if not 0 <= count <= rooms[1]:
      infoSpec = """This QSGGeometry has memory for %d indexes, not for %d:
      'allocate' makes more."""
      raise ValueError(' '.join((infoSpec % (rooms[1], count)).split()))
    #  void QSGGeometry::setIndexCount(int count)
    self.uglySide.call('ritual_ZN11QSGGeometry13setIndexCountEi', count)
    self.__rooms_noted__ = rooms, (self.vertexCount(), count)

  @overload(DataPattern)
  def setIndexDataPattern(self, p: DataPattern) -> None:
    """
    Calls Qt's 'void QSGGeometry::setIndexDataPattern(DataPattern p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#setIndexDataPattern

    Parameters
    ----------

    p : DataPattern
      Passed on as its number.
    """
    #  void QSGGeometry::setIndexDataPattern(DataPattern p)
    self.uglySide.call(
        'ritual_ZN11QSGGeometry19setIndexDataPatternENS_11DataPatternE',
        p.value,
    )

  @overload(DataPattern)
  def setVertexDataPattern(self, p: DataPattern) -> None:
    """
    Calls Qt's 'void QSGGeometry::setVertexDataPattern(DataPattern p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#setVertexDataPattern

    Parameters
    ----------

    p : DataPattern
      Passed on as its number.
    """
    #  void QSGGeometry::setVertexDataPattern(DataPattern p)
    self.uglySide.call(
        'ritual_ZN11QSGGeometry20setVertexDataPatternENS_11DataPatternE',
        p.value,
    )

  @overload(float)
  def setLineWidth(self, w: float) -> None:
    """
    Calls Qt's 'void QSGGeometry::setLineWidth(float w)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#setLineWidth

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    #  void QSGGeometry::setLineWidth(float w)
    self.uglySide.call('ritual_ZN11QSGGeometry12setLineWidthEf', w)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(AttributeSet, int)
  @overload(AttributeSet, int, int)
  @overload(AttributeSet, int, int, int)
  def __init__(
      self,
      attribs: AttributeSet,
      vertexCount: int,
      indexCount: int = 0,
      indexType: int = 5123,
  ) -> None:
    """
    Calls Qt's 'QSGGeometry::QSGGeometry(const QSGGeometry::AttributeSet
    &attribs, int vertexCount, int indexCount, int indexType)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#QSGGeometry

    Parameters
    ----------

    attribs : AttributeSet
      Passed on as a value: Qt reads the C++ QSGGeometry::AttributeSet, which
      stays Python's own. The geometry holds a copy of it and of its
      attributes as long as it lives, one for all geometries of equal sets:
      Qt draws those at one go.

    vertexCount : int
      Passed on as it is.

    indexCount : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    indexType : int
      Passed on as it is: 'UnsignedShortType' or 'UnsignedIntType' of
      'QSGGeometry.Type', or 'UnsignedByteType', which Qt takes and does not
      draw. May be left out, as in Qt: it is then 5123, 'UnsignedShortType'.

    Raises
    ------

    ValueError
      'attribs' does not say of so many attributes how they stand in a
      vertex, see '_cuteLookAtSet'; a count is negative, or Qt's int
      overflows; or 'indexType' is none of the three, for which Qt ends the
      program.

    MemoryError
      The system has no room for so many.
    """
    QSGGeometry._cuteLookAtSet(attribs)
    QSGGeometry._cuteLookAtSizes(
        attribs.stride, vertexCount, indexCount, 'QSGGeometry::QSGGeometry')
    if indexType not in (5121, 5123, 5125):
      infoSpec = """An index of a QSGGeometry is of 'UnsignedShortType' or of
      'UnsignedIntType', not of the type %d."""
      raise ValueError(' '.join((infoSpec % indexType).split()))
    #  QSGGeometry::QSGGeometry(const QSGGeometry::AttributeSet &attribs, int
    #      vertexCount, int indexCount, int indexType)
    self._noteCreation(QSGGeometry, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGGeometryC1ERKNS_12AttributeSetEiii',
        self._valueOf(attribs), vertexCount, indexCount, indexType,
    ))
    self._getUglySide().noteTold()
    self._cuteRooms()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _cuteRooms(self) -> Tuple[int, int]:
    """
    Gives how many vertices and how many indexes the memory of this geometry
    is for. Qt does not tell, so it is noted as the memory is made, along
    with how many are in use then: by the constructor, and by 'allocate'. A
    geometry Qt made has room for as many as it uses, as far as is known, and
    so has one Qt gave other memory, which counts nobody set here tell.
    """
    counts = self.vertexCount(), self.indexCount()
    if self.__rooms_noted__ is None or self.__rooms_noted__[1] != counts:
      self.__rooms_noted__ = counts, counts
    return self.__rooms_noted__[0]

  def _cuteLookAtForm(
      self,
      name: str,
      function: str,
      least: int = 0,
  ) -> None:
    """
    Looks whether the vertices of this geometry are those of a class Qt has
    for them, as Qt asserts it, before one is read or written as such.

    Parameters
    ----------

    name : str
      The name of the class, as 'Point2D'.

    function : str
      The function of Qt, for the words of the error.

    least : int
      How many vertices the function writes without a look.

    Raises
    ------

    ValueError
      They are others, or there are fewer.
    """
    form = self.sizeOfVertex(), (*(
        (each.position, each.tupleSize, each.type)
        for each in self.attributes()),)
    if form != QSGGeometry.__vertex_forms__[name]:
      infoSpec = """Qt's '%s' takes the vertices of a QSGGeometry made with
      'QSGGeometry.defaultAttributes_%s()', and those of this one are of
      another form."""
      raise ValueError(' '.join((infoSpec % (function, name)).split()))
    if self.vertexCount() < least:
      infoSpec = """Qt's '%s' writes %d vertices, and this QSGGeometry has
      %d."""
      info = infoSpec % (function, least, self.vertexCount())
      raise ValueError(' '.join(info.split()))

  def _cuteLookAtIndexes(self, name: str) -> None:
    """Looks whether the indexes of this geometry are of the member of
    'QSGGeometry.Type' of a name. ValueError where they are not."""
    if self.indexType() != QSGGeometry.Type[name].value:
      infoSpec = """The indexes of this QSGGeometry are not of the type '%s',
      which is told as the geometry is made."""
      raise ValueError(' '.join((infoSpec % name).split()))

  def _cuteLookBeforeDrawing(self) -> None:
    """
    Looks whether Qt's renderer has a format for the attributes and the
    indexes of this geometry, before a node of the scene takes it. The
    renderer goes on without one, past the end of its own function
    ('Q_UNREACHABLE' in 'qsg_vertexInputFormat' and 'qsg_indexFormat').

    Raises
    ------

    ValueError
      It has none.
    """
    for each in self.attributes():
      if (each.type, each.tupleSize) not in (
          (5126, 1), (5126, 2), (5126, 3), (5126, 4),
          (5121, 1), (5121, 2), (5121, 4)):
        infoSpec = """Qt draws attributes of one to four numbers of
        'FloatType', or of one, two or four of 'UnsignedByteType', not of %d
        numbers of the type %d."""
        info = infoSpec % (each.tupleSize, each.type)
        raise ValueError(' '.join(info.split()))
    if self.indexType() not in (5123, 5125):
      infoSpec = """Qt draws with indexes of 'UnsignedShortType' or of
      'UnsignedIntType', not of 'UnsignedByteType'."""
      raise ValueError(' '.join(infoSpec.split()))

  def _cuteView(
      self,
      address: Optional[int],
      size: int,
      letter: str,
  ) -> memoryview:
    """
    Gives a piece of the memory of this geometry as a 'memoryview', to read
    and to write. It holds the geometry, so the memory is there as long as
    the view is, and 'allocate' lets go of the view first; see '_cuteMoves'.
    Of a geometry that is not one a program made it is a copy, to read alone:
    that goes with its node, and nobody can take the memory back from an
    array of numpy made of a view; see '_cuteTakeBack'.

    Parameters
    ----------

    address : Optional[int]
      Where the piece begins, or None where there is none.

    size : int
      How many bytes it has.

    letter : str
      The format of the view, as 'H' for a 'quint16'.
    """
    if not address or not size:
      return memoryview(array.array(letter))
    if not self.uglySide.isTold():
      return memoryview(ctypes.string_at(address, size)).cast(letter)
    memory = (ctypes.c_ubyte * size).from_address(address)
    #  The array over Qt's memory holds the geometry, and the view the array.
    memory.geometry = self
    view = memoryview(memory).cast('B').cast(letter)
    self.__views_given__ = (
        *(each for each in self.__views_given__ if each[1]() is not None),
        (weakref.ref(view), weakref.ref(memory)))
    return view

  def _cuteVertices(self, name: str) -> CuteArray:
    """Gives the vertices as those of the class of a name; see
    '_cuteLookAtForm'. The array asks this geometry anew at each use."""
    self._cuteLookAtForm(name, 'QSGGeometry::vertexDataAs%s' % name)
    return CuteArray(self.vertexCount, self._cuteVertexAt)

  def _cuteVertexAt(self, place: int) -> Any:
    """Gives the vertex at a place, in place, counted from the end for a
    negative one; the same object as before where a program still has it.
    IndexError where there is no such vertex."""
    place = self._placeFromEnd(place, self.vertexCount())
    #  void *QSGGeometry::vertexData()
    address = self.uglySide.call('ritual_ZN11QSGGeometry10vertexDataEv')
    size = self.sizeOfVertex()
    address += place * size
    if self.__vertices_read__ is None:
      self.__vertices_read__ = weakref.WeakValueDictionary()
    vertex = self.__vertices_read__.get(address, None)
    if vertex is None:
      vertexClass = {
          8: QSGGeometry.Point2D,
          12: QSGGeometry.ColoredPoint2D,
          16: QSGGeometry.TexturedPoint2D,
      }[size]
      vertex = vertexClass._cuteInside(address, self)
      if self.uglySide.isSought() and not self.uglySide.isSettled():
        vertex.uglySide.reachThrough(self, 'vertex')
      self.__vertices_read__[address] = vertex
    return vertex

  def _cuteMoves(self, function: str) -> None:
    """
    Ends the use of what was read of the memory of this geometry, before a
    function of Qt takes that memory away: a vertex then raises
    'RuntimeError', and a 'memoryview' 'ValueError', where C++ would read and
    write memory that is no longer there. How much the memory was for is
    forgotten with it; see '_cuteRooms'.

    Parameters
    ----------

    function : str
      The function of Qt, for the words of the errors.

    Raises
    ------

    BufferError
      A program made something of a 'memoryview' that goes on using the
      memory, as an array of numpy, or a piece of the view. Python tells so
      only as a view is ended, so the views themselves are ended by then.
    """
    inUse = False
    for reference, memory in self.__views_given__:
      view = reference()
      try:
        if view is not None:
          view.release()
        inUse = inUse or memory() is not None
      except BufferError:
        #  The other views are ended all the same.
        inUse = True
    if inUse:
      infoSpec = """Qt's '%s' takes the memory of this QSGGeometry away,
      and something made of a memoryview of it, as an array of numpy or a
      piece of the view, still uses it: let go of that first."""
      raise BufferError(' '.join((infoSpec % function).split()))
    self.__views_given__ = ()
    self._cuteEndVertices(function)
    self.__rooms_noted__ = None

  def _cuteEndVertices(self, function: str) -> None:
    """Ends the use of each vertex read of this geometry, as a function of Qt
    takes the memory away: each use of one raises 'RuntimeError'."""
    read, self.__vertices_read__ = self.__vertices_read__, None
    for vertex in (*(read or {}).values(),):
      vertex._endLoan(
          "Qt's '%s' took the memory of its QSGGeometry away" % function)

  def _cuteTakeBack(self) -> bool:
    """
    Says whether Python takes this geometry back from the node that is about
    to remove it with itself, and does so: where something a program made of
    a 'memoryview' reads its memory, as an array of numpy, which nobody can
    take the memory away from. It holds the geometry, which goes as the last
    of that does. The other views end here. See 'SceneUgly._noteEnd'.
    """
    if not self.uglySide.isTold() or self.uglySide.isEmptied():
      return False
    try:
      self._cuteMoves('QSGGeometry::~QSGGeometry')
    except BufferError:
      self.uglySide.takeBack(QSGGeometry.__delete_ritual__)
      return True
    return False

  def _endLoan(self, reason: str) -> None:
    """
    Ends the use of this geometry, and of what was read of its memory; see
    'CuteMixin._endLoan'.

    Raises
    ------

    BufferError
      An array of numpy, or the like, still uses the memory, which Qt has
      taken away.
    """
    try:
      if not self.uglySide.isEmptied():
        self._cuteMoves('QSGGeometry::~QSGGeometry')
    finally:
      #  The memory is gone, whatever still uses it.
      self._cuteEndVertices('QSGGeometry::~QSGGeometry')
      CuteMixin._endLoan(self, reason)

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

  @overload(int)
  @overload(int, int)
  def allocate(self, vertexCount: int, indexCount: int = 0) -> None:
    """
    Calls Qt's 'void QSGGeometry::allocate(int vertexCount, int indexCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#allocate

    Parameters
    ----------

    vertexCount : int
      Passed on as it is.

    indexCount : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Raises
    ------

    ValueError
      A count is negative, or Qt's int overflows.

    MemoryError
      The system has no room for so many.

    BufferError
      An array of numpy, or the like, still uses the memory there is; see
      '_cuteMoves'. The geometry stays as it is, and each 'memoryview' given
      before is ended all the same.
    """
    counts = vertexCount, indexCount
    #  Qt does nothing where the counts are what they were.
    if counts != (self.vertexCount(), self.indexCount()):
      self._cuteLookAtSizes(
          self.sizeOfVertex(), *counts, 'QSGGeometry::allocate')
      self._cuteMoves('QSGGeometry::allocate')
    #  void QSGGeometry::allocate(int vertexCount, int indexCount)
    self.uglySide.call('ritual_ZN11QSGGeometry8allocateEii', *counts)
    self._cuteRooms()

  def vertexData(self) -> memoryview:
    """
    Calls Qt's 'void *QSGGeometry::vertexData()', and gives the bytes of the
    vertices it points at as a 'memoryview', which Python can read and write.
    For vertices of a form of the program's own, 'struct.pack_into' writes
    one, and an array of numpy made of the view all of them.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#vertexData

    Returns
    -------

    memoryview
      The bytes of the 'vertexCount' vertices, each of 'sizeOfVertex' bytes,
      of the format 'B'. Empty where there are none. A copy, to read alone,
      where the geometry is not one a program made; see '_cuteView'.
    """
    #  void *QSGGeometry::vertexData()
    address = self.uglySide.call('ritual_ZN11QSGGeometry10vertexDataEv')
    return self._cuteView(
        address, self.vertexCount() * self.sizeOfVertex(), 'B')

  def vertexDataAsPoint2D(self) -> CuteArray:
    """
    Gives what Qt's 'Point2D *QSGGeometry::vertexDataAsPoint2D()' points at:
    'geometry.vertexDataAsPoint2D()[1].set(3.0, 4.0)', as in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#vertexDataAsPoint2D-1

    Returns
    -------

    CuteArray
      The 'vertexCount' vertices, each a 'QSGGeometry.Point2D' read in place:
      a change made through it is a change of the geometry.

    Raises
    ------

    ValueError
      The vertices are not of the form of 'defaultAttributes_Point2D', as Qt
      asserts it.
    """
    return self._cuteVertices('Point2D')

  def vertexDataAsTexturedPoint2D(self) -> CuteArray:
    """
    Gives what Qt's 'TexturedPoint2D
    *QSGGeometry::vertexDataAsTexturedPoint2D()' points at, as
    'vertexDataAsPoint2D' does: each a 'QSGGeometry.TexturedPoint2D'.
    ValueError where the vertices are not of the form of
    'defaultAttributes_TexturedPoint2D'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#vertexDataAsTexturedPoint2D-1
    """
    return self._cuteVertices('TexturedPoint2D')

  def vertexDataAsColoredPoint2D(self) -> CuteArray:
    """
    Gives what Qt's 'ColoredPoint2D
    *QSGGeometry::vertexDataAsColoredPoint2D()' points at, as
    'vertexDataAsPoint2D' does: each a 'QSGGeometry.ColoredPoint2D'.
    ValueError where the vertices are not of the form of
    'defaultAttributes_ColoredPoint2D'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#vertexDataAsColoredPoint2D-1
    """
    return self._cuteVertices('ColoredPoint2D')

  def indexData(self) -> memoryview:
    """
    Calls Qt's 'void *QSGGeometry::indexData()', and gives the bytes of the
    indexes it points at as a 'memoryview', which Python can read and write.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#indexData

    Returns
    -------

    memoryview
      The bytes of the 'indexCount' indexes, each of 'sizeOfIndex' bytes, of
      the format 'B'. Empty where there are none. A copy, to read alone,
      where the geometry is not one a program made; see '_cuteView'.
    """
    #  void *QSGGeometry::indexData()
    address = self.uglySide.call('ritual_ZN11QSGGeometry9indexDataEv')
    return self._cuteView(
        address, self.indexCount() * self.sizeOfIndex(), 'B')

  def markIndexDataDirty(self) -> None:
    """
    Calls Qt's 'void QSGGeometry::markIndexDataDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#markIndexDataDirty
    """
    #  void QSGGeometry::markIndexDataDirty()
    self.uglySide.call('ritual_ZN11QSGGeometry18markIndexDataDirtyEv')

  def markVertexDataDirty(self) -> None:
    """
    Calls Qt's 'void QSGGeometry::markVertexDataDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#markVertexDataDirty
    """
    #  void QSGGeometry::markVertexDataDirty()
    self.uglySide.call('ritual_ZN11QSGGeometry19markVertexDataDirtyEv')
