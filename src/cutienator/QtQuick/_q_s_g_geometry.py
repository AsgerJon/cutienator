"""
QSGGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGGeometry: a plain Python object standing in front
  of one C++ QSGGeometry.

  What exists
  -----------

  Every function of Qt's QSGGeometry that has a ritual and that Python can
  call so far, 29 names in all: 'defaultAttributes_Point2D',
  'defaultAttributes_TexturedPoint2D', 'defaultAttributes_ColoredPoint2D',
  'setDrawingMode', 'drawingMode', 'allocate', 'vertexCount',
  'setVertexCount', 'vertexDataAsPoint2D', 'vertexDataAsTexturedPoint2D',
  'vertexDataAsColoredPoint2D', 'indexType', 'indexCount', 'setIndexCount',
  'sizeOfIndex', 'attributeCount', 'attributes', 'sizeOfVertex',
  'updateRectGeometry', 'updateTexturedRectGeometry',
  'updateColoredRectGeometry', 'setIndexDataPattern', 'indexDataPattern',
  'setVertexDataPattern', 'vertexDataPattern', 'markIndexDataDirty',
  'markVertexDataDirty', 'lineWidth', 'setLineWidth'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QSGGeometry that
  Python can read are attributes, 14 in all: 'm_drawing_mode',
  'm_vertex_count', 'm_index_count', 'm_index_type', 'm_attributes',
  'm_index_data_offset', 'm_server_data', 'm_owns_data',
  'm_index_usage_pattern', 'm_vertex_usage_pattern', 'm_dirty_index_data',
  'm_dirty_vertex_data', 'm_reserved_bits', 'm_line_width'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGGeometry::~QSGGeometry()': the destructor: Python never removes
    a C++ QSGGeometry.
  - Qt's 'void *QSGGeometry::vertexData()': gives 'void', which has no cute
    class yet.
  - Qt's 'const void *QSGGeometry::vertexData() const': gives 'void', which
    has no cute class yet.
  - Qt's 'const Point2D *QSGGeometry::vertexDataAsPoint2D() const': takes in
    Python what 'Point2D *QSGGeometry::vertexDataAsPoint2D()' takes.
  - Qt's 'const TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D()
    const': takes in Python what 'TexturedPoint2D
    *QSGGeometry::vertexDataAsTexturedPoint2D()' takes.
  - Qt's 'const ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D()
    const': takes in Python what 'ColoredPoint2D
    *QSGGeometry::vertexDataAsColoredPoint2D()' takes.
  - Qt's 'void *QSGGeometry::indexData()': gives 'void', which has no cute
    class yet.
  - Qt's 'const void *QSGGeometry::indexData() const': gives 'void', which
    has no cute class yet.
  - Qt's 'const uint *QSGGeometry::indexDataAsUInt() const': gives 'unsigned
    int', which has no cute class yet.
  - Qt's 'const quint16 *QSGGeometry::indexDataAsUShort() const': gives
    'unsigned short', which has no cute class yet.
  - Qt's 'reads the data member void * QSGGeometry::m_data': gives 'void',
    which has no cute class yet.

  What has no ritual
  ------------------

  6 of the 46 functions Qt declares: 4 forbidden; 2 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QSGGeometry is created at the first use, not by
    'QSGGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGGeometry.
  - Each name of Qt's QSGGeometry that has no cute function yet, 'indexData',
    'indexDataAsUInt', 'indexDataAsUShort', 'vertexData', holds a function
    that raises 'NotImplementedError', and its docstring says why.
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
    Python can call so far, 1 name in all: 'create'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGGeometry::Attribute that Python can read are attributes, 5 in all:
    'position', 'tupleSize', 'type', 'isVertexCoordinate', 'reserved'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Attribute QSGGeometry::Attribute::createWithAttributeType(int
      pos, int tupleSize, int primitiveType, AttributeType attributeType)':
      names the enum 'QSGGeometry::AttributeType', whose class cannot be
      named here.
    - Qt's 'QSGGeometry::Attribute::~Attribute()': the destructor: Python
      removes its C++ QSGGeometry::Attribute by it, and has no other use for
      it.
    - Qt's 'reads the data member AttributeType
      QSGGeometry::Attribute::attributeType': gives the enum
      'QSGGeometry::AttributeType', whose class cannot be named here.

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
    - Each name of Qt's QSGGeometry::Attribute that has no cute function yet,
      'createWithAttributeType', holds a function that raises
      'NotImplementedError', and its docstring says why.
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
      address = Rituals.call(
          'ritual_ZN11QSGGeometry9Attribute6createEiiib',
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
      self._noteCreation(QSGGeometry.Attribute, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry9AttributeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.Attribute) -> None:
      """
      Notes what was given, for Qt's 'QSGGeometry::Attribute::Attribute(const
      QSGGeometry::Attribute &other)', which is called at the first use.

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
      self._noteCreation(QSGGeometry.Attribute, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry9AttributeC1ERKS0_', self._valueOf(other),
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

    @staticmethod
    def createWithAttributeType(*__, **_) -> Never:
      """
      Qt's 'Attribute QSGGeometry::Attribute::createWithAttributeType(int
      pos, int tupleSize, int primitiveType, AttributeType attributeType)':
      names the enum 'QSGGeometry::AttributeType', whose class cannot be
      named here.
      """
      raise NotImplementedError(
          "'QSGGeometry.Attribute.createWithAttributeType' has no cute "
          "function yet. Qt's 'Attribute "
          "QSGGeometry::Attribute::createWithAttributeType(int pos, int "
          "tupleSize, int primitiveType, AttributeType attributeType)': "
          "names the enum 'QSGGeometry::AttributeType', whose class cannot "
          "be named here.")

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
    QSGGeometry::AttributeSet that Python can read are attributes, 2 in all:
    'count', 'stride'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGGeometry::AttributeSet::~AttributeSet()': the destructor:
      Python removes its C++ QSGGeometry::AttributeSet by it, and has no
      other use for it.
    - Qt's 'reads the data member const Attribute *
      QSGGeometry::AttributeSet::attributes': gives 'QSGGeometry::Attribute',
      which stands beside this class inside 'QSGGeometry' and cannot be named
      from here.

    What to expect
    --------------

    - The C++ QSGGeometry::AttributeSet is created at the first use, not by
      'QSGGeometry::AttributeSet(...)'.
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

    #  Public Variables
    #  The data members of Qt's QSGGeometry::AttributeSet, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    count = Field()
    stride = Field()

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
      self._noteCreation(QSGGeometry.AttributeSet, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry12AttributeSetC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.AttributeSet) -> None:
      """
      Notes what was given, for Qt's
      'QSGGeometry::AttributeSet::AttributeSet(const
      QSGGeometry::AttributeSet &other)', which is called at the first use.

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
      self._noteCreation(QSGGeometry.AttributeSet, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry12AttributeSetC1ERKS0_',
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

    - The C++ QSGGeometry::ColoredPoint2D is created at the first use, not by
      'QSGGeometry::ColoredPoint2D(...)'.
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
      self._noteCreation(QSGGeometry.ColoredPoint2D, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry14ColoredPoint2DC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.ColoredPoint2D) -> None:
      """
      Notes what was given, for Qt's
      'QSGGeometry::ColoredPoint2D::ColoredPoint2D(const
      QSGGeometry::ColoredPoint2D &other)', which is called at the first use.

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
      self._noteCreation(QSGGeometry.ColoredPoint2D, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry14ColoredPoint2DC1ERKS0_',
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

  #  Qt's 'QList<QSGGeometry::ColoredPoint2D>': the list of
  #  QSGGeometry::ColoredPoint2D, which 'QList[ColoredPoint2D]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QSGGeometry::ColoredPoint2D.
  QList.createKind(
      ColoredPoint2D, 'value',
      make='ritual_list_make_QSGGeometry__ColoredPoint2D',
      add='ritual_list_add_QSGGeometry__ColoredPoint2D',
      size='ritual_list_size_QSGGeometry__ColoredPoint2D',
      at='ritual_list_at_QSGGeometry__ColoredPoint2D',
      drop='ritual_list_drop_QSGGeometry__ColoredPoint2D',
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

    - The C++ QSGGeometry::Point2D is created at the first use, not by
      'QSGGeometry::Point2D(...)'.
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
      self._noteCreation(QSGGeometry.Point2D, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry7Point2DC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.Point2D) -> None:
      """
      Notes what was given, for Qt's 'QSGGeometry::Point2D::Point2D(const
      QSGGeometry::Point2D &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qsggeometry-point2d.html#Point2D

      Parameters
      ----------

      other : QSGGeometry.Point2D
        Passed on as a value: Qt reads the C++ QSGGeometry::Point2D, which
        stays Python's own.
      """
      #  QSGGeometry::Point2D::Point2D(const QSGGeometry::Point2D &other)
      self._noteCreation(QSGGeometry.Point2D, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry7Point2DC1ERKS0_', self._valueOf(other),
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

    - The C++ QSGGeometry::TexturedPoint2D is created at the first use, not
      by 'QSGGeometry::TexturedPoint2D(...)'.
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
      self._noteCreation(QSGGeometry.TexturedPoint2D, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry15TexturedPoint2DC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGGeometry.TexturedPoint2D) -> None:
      """
      Notes what was given, for Qt's
      'QSGGeometry::TexturedPoint2D::TexturedPoint2D(const
      QSGGeometry::TexturedPoint2D &other)', which is called at the first
      use.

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
      self._noteCreation(QSGGeometry.TexturedPoint2D, lambda: Rituals.call(
          'ritual_ZN11QSGGeometry15TexturedPoint2DC1ERKS0_',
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
      Python owns it.
    """
    #  const AttributeSet &QSGGeometry::defaultAttributes_Point2D()
    address = Rituals.call(
        'ritual_ZN11QSGGeometry25defaultAttributes_Point2DEv',
    )
    return QSGGeometry.AttributeSet._cuteOwning(address)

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
      Python owns it.
    """
    #  const AttributeSet &QSGGeometry::defaultAttributes_TexturedPoint2D()
    address = Rituals.call(
        'ritual_ZN11QSGGeometry33defaultAttributes_TexturedPoint2DEv',
    )
    return QSGGeometry.AttributeSet._cuteOwning(address)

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
      Python owns it.
    """
    #  const AttributeSet &QSGGeometry::defaultAttributes_ColoredPoint2D()
    address = Rituals.call(
        'ritual_ZN11QSGGeometry32defaultAttributes_ColoredPoint2DEv',
    )
    return QSGGeometry.AttributeSet._cuteOwning(address)

  @staticmethod
  @overload(THIS, QRectF)
  @overload(NoneType, QRectF)
  def updateRectGeometry(g: Optional[QSGGeometry], rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGGeometry::updateRectGeometry(QSGGeometry *g, const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#updateRectGeometry

    Parameters
    ----------

    g : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGGeometry::updateRectGeometry(QSGGeometry *g, const QRectF
    #      &rect)
    Rituals.call(
        'ritual_ZN11QSGGeometry18updateRectGeometryEPS_RK6QRectF',
        CuteMixin._addressOf(g), CuteMixin._valueOf(rect),
    )

  @staticmethod
  @overload(THIS, QRectF, QRectF)
  @overload(NoneType, QRectF, QRectF)
  def updateTexturedRectGeometry(
      g: Optional[QSGGeometry],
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

    g : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    sourceRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGGeometry::updateTexturedRectGeometry(QSGGeometry *g, const
    #      QRectF &rect, const QRectF &sourceRect)
    Rituals.call(
        'ritual_ZN11QSGGeometry26updateTexturedRectGeometryEPS_RK6QRectFS3_',
        CuteMixin._addressOf(g), CuteMixin._valueOf(rect),
        CuteMixin._valueOf(sourceRect),
    )

  @staticmethod
  @overload(THIS, QRectF)
  @overload(NoneType, QRectF)
  def updateColoredRectGeometry(
      g: Optional[QSGGeometry],
      rect: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QSGGeometry::updateColoredRectGeometry(QSGGeometry *g,
    const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#updateColoredRectGeometry

    Parameters
    ----------

    g : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGGeometry::updateColoredRectGeometry(QSGGeometry *g, const
    #      QRectF &rect)
    Rituals.call(
        'ritual_ZN11QSGGeometry25updateColoredRectGeometryEPS_RK6QRectF',
        CuteMixin._addressOf(g), CuteMixin._valueOf(rect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGGeometry, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_drawing_mode = Field()
  m_vertex_count = Field()
  m_index_count = Field()
  m_index_type = Field()
  m_attributes = Field()
  m_index_data_offset = Field()
  m_server_data = Field()
  m_owns_data = Field()
  m_index_usage_pattern = Field()
  m_vertex_usage_pattern = Field()
  m_dirty_index_data = Field()
  m_dirty_vertex_data = Field()
  m_reserved_bits = Field()
  m_line_width = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_drawing_mode.GET
  def _getM_drawing_mode(self) -> int:
    """
    Reads Qt's data member 'int QSGGeometry::m_drawing_mode'.
    """
    #  reads the data member int QSGGeometry::m_drawing_mode
    return self.uglySide.call('ritual_get_11QSGGeometry14m_drawing_mode')

  @m_vertex_count.GET
  def _getM_vertex_count(self) -> int:
    """
    Reads Qt's data member 'int QSGGeometry::m_vertex_count'.
    """
    #  reads the data member int QSGGeometry::m_vertex_count
    return self.uglySide.call('ritual_get_11QSGGeometry14m_vertex_count')

  @m_index_count.GET
  def _getM_index_count(self) -> int:
    """
    Reads Qt's data member 'int QSGGeometry::m_index_count'.
    """
    #  reads the data member int QSGGeometry::m_index_count
    return self.uglySide.call('ritual_get_11QSGGeometry13m_index_count')

  @m_index_type.GET
  def _getM_index_type(self) -> int:
    """
    Reads Qt's data member 'int QSGGeometry::m_index_type'.
    """
    #  reads the data member int QSGGeometry::m_index_type
    return self.uglySide.call('ritual_get_11QSGGeometry12m_index_type')

  @m_attributes.GET
  def _getM_attributes(self) -> AttributeSet:
    """
    Reads Qt's data member 'const QSGGeometry::AttributeSet &
    QSGGeometry::m_attributes'.
    """
    #  reads the data member const AttributeSet & QSGGeometry::m_attributes
    address = self.uglySide.call('ritual_get_11QSGGeometry12m_attributes')
    return QSGGeometry.AttributeSet._cuteOwning(address)

  @m_index_data_offset.GET
  def _getM_index_data_offset(self) -> int:
    """
    Reads Qt's data member 'int QSGGeometry::m_index_data_offset'.
    """
    #  reads the data member int QSGGeometry::m_index_data_offset
    return self.uglySide.call(
        'ritual_get_11QSGGeometry19m_index_data_offset',
    )

  @m_server_data.GET
  def _getM_server_data(self) -> Optional[QSGGeometryData]:
    """
    Reads Qt's data member 'QSGGeometryData * QSGGeometry::m_server_data'.
    """
    #  reads the data member QSGGeometryData * QSGGeometry::m_server_data
    address = self.uglySide.call('ritual_get_11QSGGeometry13m_server_data')
    from . import QSGGeometryData
    return QSGGeometryData._cuteAt(address)

  @m_owns_data.GET
  def _getM_owns_data(self) -> int:
    """
    Reads Qt's data member 'uint QSGGeometry::m_owns_data'.
    """
    #  reads the data member uint QSGGeometry::m_owns_data
    return self.uglySide.call('ritual_get_11QSGGeometry11m_owns_data')

  @m_index_usage_pattern.GET
  def _getM_index_usage_pattern(self) -> int:
    """
    Reads Qt's data member 'uint QSGGeometry::m_index_usage_pattern'.
    """
    #  reads the data member uint QSGGeometry::m_index_usage_pattern
    return self.uglySide.call(
        'ritual_get_11QSGGeometry21m_index_usage_pattern',
    )

  @m_vertex_usage_pattern.GET
  def _getM_vertex_usage_pattern(self) -> int:
    """
    Reads Qt's data member 'uint QSGGeometry::m_vertex_usage_pattern'.
    """
    #  reads the data member uint QSGGeometry::m_vertex_usage_pattern
    return self.uglySide.call(
        'ritual_get_11QSGGeometry22m_vertex_usage_pattern',
    )

  @m_dirty_index_data.GET
  def _getM_dirty_index_data(self) -> int:
    """
    Reads Qt's data member 'uint QSGGeometry::m_dirty_index_data'.
    """
    #  reads the data member uint QSGGeometry::m_dirty_index_data
    return self.uglySide.call('ritual_get_11QSGGeometry18m_dirty_index_data')

  @m_dirty_vertex_data.GET
  def _getM_dirty_vertex_data(self) -> int:
    """
    Reads Qt's data member 'uint QSGGeometry::m_dirty_vertex_data'.
    """
    #  reads the data member uint QSGGeometry::m_dirty_vertex_data
    return self.uglySide.call(
        'ritual_get_11QSGGeometry19m_dirty_vertex_data',
    )

  @m_reserved_bits.GET
  def _getM_reserved_bits(self) -> int:
    """
    Reads Qt's data member 'uint QSGGeometry::m_reserved_bits'.
    """
    #  reads the data member uint QSGGeometry::m_reserved_bits
    return self.uglySide.call('ritual_get_11QSGGeometry15m_reserved_bits')

  @m_line_width.GET
  def _getM_line_width(self) -> float:
    """
    Reads Qt's data member 'float QSGGeometry::m_line_width'.
    """
    #  reads the data member float QSGGeometry::m_line_width
    return self.uglySide.call('ritual_get_11QSGGeometry12m_line_width')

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

  def attributeCount(self) -> int:
    """
    Calls Qt's 'int QSGGeometry::attributeCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#attributeCount
    """
    #  int QSGGeometry::attributeCount() const
    return self.uglySide.call('ritual_ZNK11QSGGeometry14attributeCountEv')

  def attributes(self) -> Optional[Attribute]:
    """
    Calls Qt's 'const Attribute *QSGGeometry::attributes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#attributes

    Returns
    -------

    Optional[Attribute]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Attribute *QSGGeometry::attributes() const
    address = self.uglySide.call('ritual_ZNK11QSGGeometry10attributesEv')
    return QSGGeometry.Attribute._cuteAt(address)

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

  @m_drawing_mode.SET
  def _setM_drawing_mode(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGGeometry::m_drawing_mode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_drawing_mode', value, int)
    #  writes the data member int QSGGeometry::m_drawing_mode
    self.uglySide.call('ritual_set_11QSGGeometry14m_drawing_mode', value)

  @m_vertex_count.SET
  def _setM_vertex_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGGeometry::m_vertex_count'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertex_count', value, int)
    #  writes the data member int QSGGeometry::m_vertex_count
    self.uglySide.call('ritual_set_11QSGGeometry14m_vertex_count', value)

  @m_index_count.SET
  def _setM_index_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGGeometry::m_index_count'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index_count', value, int)
    #  writes the data member int QSGGeometry::m_index_count
    self.uglySide.call('ritual_set_11QSGGeometry13m_index_count', value)

  @m_index_type.SET
  def _setM_index_type(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGGeometry::m_index_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index_type', value, int)
    #  writes the data member int QSGGeometry::m_index_type
    self.uglySide.call('ritual_set_11QSGGeometry12m_index_type', value)

  @m_index_data_offset.SET
  def _setM_index_data_offset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGGeometry::m_index_data_offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index_data_offset', value, int)
    #  writes the data member int QSGGeometry::m_index_data_offset
    self.uglySide.call(
        'ritual_set_11QSGGeometry19m_index_data_offset', value,
    )

  @m_server_data.SET
  def _setM_server_data(self, value: QSGGeometryData) -> None:
    """
    Writes Qt's data member 'QSGGeometryData * QSGGeometry::m_server_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGGeometryData
    if not isinstance(value, (QSGGeometryData, NoneType)):
      raise TypeException('m_server_data', value, QSGGeometryData, NoneType)
    #  writes the data member QSGGeometryData * QSGGeometry::m_server_data
    self.uglySide.call(
        'ritual_set_11QSGGeometry13m_server_data', self._addressOf(value),
    )

  @m_owns_data.SET
  def _setM_owns_data(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGGeometry::m_owns_data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_owns_data', value, int)
    #  writes the data member uint QSGGeometry::m_owns_data
    self.uglySide.call('ritual_set_11QSGGeometry11m_owns_data', value)

  @m_index_usage_pattern.SET
  def _setM_index_usage_pattern(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGGeometry::m_index_usage_pattern'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index_usage_pattern', value, int)
    #  writes the data member uint QSGGeometry::m_index_usage_pattern
    self.uglySide.call(
        'ritual_set_11QSGGeometry21m_index_usage_pattern', value,
    )

  @m_vertex_usage_pattern.SET
  def _setM_vertex_usage_pattern(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGGeometry::m_vertex_usage_pattern'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertex_usage_pattern', value, int)
    #  writes the data member uint QSGGeometry::m_vertex_usage_pattern
    self.uglySide.call(
        'ritual_set_11QSGGeometry22m_vertex_usage_pattern', value,
    )

  @m_dirty_index_data.SET
  def _setM_dirty_index_data(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGGeometry::m_dirty_index_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty_index_data', value, int)
    #  writes the data member uint QSGGeometry::m_dirty_index_data
    self.uglySide.call('ritual_set_11QSGGeometry18m_dirty_index_data', value)

  @m_dirty_vertex_data.SET
  def _setM_dirty_vertex_data(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGGeometry::m_dirty_vertex_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty_vertex_data', value, int)
    #  writes the data member uint QSGGeometry::m_dirty_vertex_data
    self.uglySide.call(
        'ritual_set_11QSGGeometry19m_dirty_vertex_data', value,
    )

  @m_reserved_bits.SET
  def _setM_reserved_bits(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGGeometry::m_reserved_bits'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved_bits', value, int)
    #  writes the data member uint QSGGeometry::m_reserved_bits
    self.uglySide.call('ritual_set_11QSGGeometry15m_reserved_bits', value)

  @m_line_width.SET
  def _setM_line_width(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGGeometry::m_line_width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_line_width', value, int, float)
    #  writes the data member float QSGGeometry::m_line_width
    self.uglySide.call('ritual_set_11QSGGeometry12m_line_width', value)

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
    """
    #  void QSGGeometry::setVertexCount(int count)
    self.uglySide.call('ritual_ZN11QSGGeometry14setVertexCountEi', count)

  @overload(int)
  def setIndexCount(self, count: int) -> None:
    """
    Calls Qt's 'void QSGGeometry::setIndexCount(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#setIndexCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QSGGeometry::setIndexCount(int count)
    self.uglySide.call('ritual_ZN11QSGGeometry13setIndexCountEi', count)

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
    Notes what was given, for Qt's 'QSGGeometry::QSGGeometry(const
    QSGGeometry::AttributeSet &attribs, int vertexCount, int indexCount, int
    indexType)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometry.html#QSGGeometry

    Parameters
    ----------

    attribs : AttributeSet
      Passed on as a value: Qt reads the C++ QSGGeometry::AttributeSet, which
      stays Python's own.

    vertexCount : int
      Passed on as it is.

    indexCount : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    indexType : int
      Passed on as it is. May be left out, as in Qt: it is then 5123.
    """
    #  QSGGeometry::QSGGeometry(const QSGGeometry::AttributeSet &attribs, int
    #      vertexCount, int indexCount, int indexType)
    self._noteCreation(QSGGeometry, lambda: Rituals.call(
        'ritual_ZN11QSGGeometryC1ERKNS_12AttributeSetEiii',
        self._valueOf(attribs), vertexCount, indexCount, indexType,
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
    """
    #  void QSGGeometry::allocate(int vertexCount, int indexCount)
    self.uglySide.call(
        'ritual_ZN11QSGGeometry8allocateEii', vertexCount, indexCount,
    )

  def vertexDataAsPoint2D(self) -> Optional[Point2D]:
    """
    Calls Qt's 'Point2D *QSGGeometry::vertexDataAsPoint2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#vertexDataAsPoint2D

    Returns
    -------

    Optional[Point2D]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Point2D *QSGGeometry::vertexDataAsPoint2D()
    address = self.uglySide.call(
        'ritual_ZN11QSGGeometry19vertexDataAsPoint2DEv',
    )
    return QSGGeometry.Point2D._cuteAt(address)

  def vertexDataAsTexturedPoint2D(self) -> Optional[TexturedPoint2D]:
    """
    Calls Qt's 'TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#vertexDataAsTexturedPoint2D

    Returns
    -------

    Optional[TexturedPoint2D]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D()
    address = self.uglySide.call(
        'ritual_ZN11QSGGeometry27vertexDataAsTexturedPoint2DEv',
    )
    return QSGGeometry.TexturedPoint2D._cuteAt(address)

  def vertexDataAsColoredPoint2D(self) -> Optional[ColoredPoint2D]:
    """
    Calls Qt's 'ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometry.html#vertexDataAsColoredPoint2D

    Returns
    -------

    Optional[ColoredPoint2D]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D()
    address = self.uglySide.call(
        'ritual_ZN11QSGGeometry26vertexDataAsColoredPoint2DEv',
    )
    return QSGGeometry.ColoredPoint2D._cuteAt(address)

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

  @staticmethod
  def indexData(*__, **_) -> Never:
    """
    - Qt's 'void *QSGGeometry::indexData()': gives 'void', which has no cute
      class yet.
    - Qt's 'const void *QSGGeometry::indexData() const': gives 'void', which
      has no cute class yet.
    """
    raise NotImplementedError(
        "'QSGGeometry.indexData' has no cute function yet. Qt's 'void "
        "*QSGGeometry::indexData()': gives 'void', which has no cute class "
        "yet. Qt's 'const void *QSGGeometry::indexData() const': gives "
        "'void', which has no cute class yet.")

  @staticmethod
  def indexDataAsUInt(*__, **_) -> Never:
    """
    - Qt's 'const uint *QSGGeometry::indexDataAsUInt() const': gives
      'unsigned int', which has no cute class yet.
    - Qt's 'uint *QSGGeometry::indexDataAsUInt()': takes or gives a type that
      cannot be passed yet: uint *.
    """
    raise NotImplementedError(
        "'QSGGeometry.indexDataAsUInt' has no cute function yet. Qt's "
        "'const uint *QSGGeometry::indexDataAsUInt() const': gives "
        "'unsigned int', which has no cute class yet. Qt's 'uint "
        "*QSGGeometry::indexDataAsUInt()': takes or gives a type that "
        "cannot be passed yet: uint *.")

  @staticmethod
  def indexDataAsUShort(*__, **_) -> Never:
    """
    - Qt's 'const quint16 *QSGGeometry::indexDataAsUShort() const': gives
      'unsigned short', which has no cute class yet.
    - Qt's 'quint16 *QSGGeometry::indexDataAsUShort()': takes or gives a type
      that cannot be passed yet: quint16 *.
    """
    raise NotImplementedError(
        "'QSGGeometry.indexDataAsUShort' has no cute function yet. Qt's "
        "'const quint16 *QSGGeometry::indexDataAsUShort() const': gives "
        "'unsigned short', which has no cute class yet. Qt's 'quint16 "
        "*QSGGeometry::indexDataAsUShort()': takes or gives a type that "
        "cannot be passed yet: quint16 *.")

  @staticmethod
  def vertexData(*__, **_) -> Never:
    """
    - Qt's 'void *QSGGeometry::vertexData()': gives 'void', which has no cute
      class yet.
    - Qt's 'const void *QSGGeometry::vertexData() const': gives 'void', which
      has no cute class yet.
    """
    raise NotImplementedError(
        "'QSGGeometry.vertexData' has no cute function yet. Qt's 'void "
        "*QSGGeometry::vertexData()': gives 'void', which has no cute class "
        "yet. Qt's 'const void *QSGGeometry::vertexData() const': gives "
        "'void', which has no cute class yet.")
