"""
Qt3DRender::Render::GLTFSkeletonLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/gltfskeletonloader_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::GLTFSkeletonLoader to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice, QJsonDocument, QJsonObject
  from ..QtGui import QMatrix4x4
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QJsonDocument = WAIT['QJsonDocument']
  QJsonObject = WAIT['QJsonObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GLTFSkeletonLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::GLTFSkeletonLoader: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::GLTFSkeletonLoader.

  C++ hands a Qt3DRender::Render::GLTFSkeletonLoader around as a copy, so
  every C++ Qt3DRender::Render::GLTFSkeletonLoader behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::GLTFSkeletonLoader that has a
  ritual and that Python can call so far, 20 names in all: 'load',
  'createSkeleton', 'accessorTypeFromJSON', 'accessorTypeSize',
  'accessorDataSizeFromJson', 'setBasePath', 'setJSON', 'parse',
  'parseGLTF2', 'cleanup', 'processJSONBuffer', 'processJSONBufferView',
  'processJSONAccessor', 'processJSONSkin', 'processJSONNode',
  'setupNodeParentLinks', 'resolveLocalData', 'createSkeletonFromSkin',
  'inverseBindMatrix', 'accessorData'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's
  Qt3DRender::Render::GLTFSkeletonLoader that Python can read are attributes,
  2 in all: 'm_json', 'm_basePath'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::GLTFSkeletonLoader::~GLTFSkeletonLoader()': the
    destructor: Python removes its C++ Qt3DRender::Render::GLTFSkeletonLoader
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::GLTFSkeletonLoader is created at the first
    use, not by 'Qt3DRender::Render::GLTFSkeletonLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::GLTFSkeletonLoader back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::GLTFSkeletonLoader.
  """

  #  The classes Qt writes inside Qt3DRender::Render::GLTFSkeletonLoader,
  #  each a class in here as in C++.

  class AccessorData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData: a plain Python
    object standing in front of one C++
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData.

    C++ hands a Qt3DRender::Render::GLTFSkeletonLoader::AccessorData around
    as a copy, so every C++
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::GLTFSkeletonLoader::AccessorData
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DRender::Render::GLTFSkeletonLoader::AccessorData that
    Python can read are attributes, 6 in all: 'bufferViewIndex', 'type',
    'dataSize', 'count', 'byteOffset', 'byteStride'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::~AccessorData(
      )': the destructor: Python removes its C++
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::GLTFSkeletonLoader::AccessorData is created
      at the first use, not by
      'Qt3DRender::Render::GLTFSkeletonLoader::AccessorData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData back gives a copy
      the ritual made for Python, in a new cute
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader::AccessorData'

    #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader::AccessorData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    bufferViewIndex = Field()
    type = Field()
    dataSize = Field()
    count = Field()
    byteOffset = Field()
    byteStride = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bufferViewIndex.GET
    def _getBufferViewIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::bufferViewIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::
      #      bufferViewIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '15bufferViewIndex',
      )

    @type.GET
    def _getType(self) -> Qt3DCore.QAttribute.VertexBaseType:
      """
      Reads Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::type'.
      """
      #  reads the data member Qt3DCore::QAttribute::VertexBaseType
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::type
      return Qt3DCore.QAttribute.VertexBaseType(self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '4type',
      ))

    @dataSize.GET
    def _getDataSize(self) -> int:
      """
      Reads Qt's data member 'uint
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::dataSize'.
      """
      #  reads the data member uint
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::dataSize
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '8dataSize',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::count'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::count
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '5count',
      )

    @byteOffset.GET
    def _getByteOffset(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteOffset'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteOffset
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '10byteOffset',
      )

    @byteStride.GET
    def _getByteStride(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteStride'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteStride
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '10byteStride',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bufferViewIndex.SET
    def _setBufferViewIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::bufferViewIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bufferViewIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::
      #      bufferViewIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '15bufferViewIndex',
          value,
      )

    @type.SET
    def _setType(self, value: Qt3DCore.QAttribute.VertexBaseType) -> None:
      """
      Writes Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::type'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.QAttribute.VertexBaseType):
        raise TypeException(
            'type', value, Qt3DCore.QAttribute.VertexBaseType)
      #  writes the data member Qt3DCore::QAttribute::VertexBaseType
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::type
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '4type',
          value.value,
      )

    @dataSize.SET
    def _setDataSize(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::dataSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('dataSize', value, int)
      #  writes the data member uint
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::dataSize
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '8dataSize',
          value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::count'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::count
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '5count',
          value,
      )

    @byteOffset.SET
    def _setByteOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteOffset', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteOffset
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '10byteOffset',
          value,
      )

    @byteStride.SET
    def _setByteStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteStride'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteStride', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteStride
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData'
          '10byteStride',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AccessorData:
      """
      Gives a new Qt3DRender::Render::GLTFSkeletonLoader::AccessorData made
      by Qt's copy constructor: a C++
      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFSkeletonLoader.AccessorData(self)

    def __deepcopy__(self, memo: dict) -> AccessorData:
      """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader::AccessorData whole."""
      return GLTFSkeletonLoader.AccessorData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::AccessorData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-accessordata.html
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::AccessorData()
      self._noteCreation(
          GLTFSkeletonLoader.AccessorData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDa'
              'taC1Ev',
          ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::AccessorData(
      const QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-accessordata.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::
      #      AccessorData(const QJsonObject &json)
      self._noteCreation(
          GLTFSkeletonLoader.AccessorData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDa'
              'taC1ERK11QJsonObject',
              self._valueOf(json),
          ))

    @overload(THIS)
    def __init__(self, other: GLTFSkeletonLoader.AccessorData) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::AccessorData(
      const Qt3DRender::Render::GLTFSkeletonLoader::AccessorData &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-accessordata.html

      Parameters
      ----------

      other : GLTFSkeletonLoader.AccessorData
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::GLTFSkeletonLoader::AccessorData, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::
      #      AccessorData(const
      #      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData &other)
      self._noteCreation(
          GLTFSkeletonLoader.AccessorData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDa'
              'taC1ERKS2_',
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

  class BufferData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::GLTFSkeletonLoader::BufferData:
    a plain Python object standing in front of one C++
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData.

    C++ hands a Qt3DRender::Render::GLTFSkeletonLoader::BufferData around as
    a copy, so every C++ Qt3DRender::Render::GLTFSkeletonLoader::BufferData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::GLTFSkeletonLoader::BufferData
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DRender::Render::GLTFSkeletonLoader::BufferData that
    Python can read are attributes, 3 in all: 'byteLength', 'path', 'data';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferData::~BufferData()':
      the destructor: Python removes its C++
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::GLTFSkeletonLoader::BufferData is created
      at the first use, not by
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::GLTFSkeletonLoader::BufferData
      back gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader::BufferData'

    #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader::BufferData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DRender::Render::GLTFSkeletonLoader::BufferData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::Render::GLTFSkeletonLoader::BufferData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    byteLength = Field()
    path = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @byteLength.GET
    def _getByteLength(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::byteLength'.
      """
      #  reads the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::byteLength
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData10'
          'byteLength',
      )

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::path'.
      """
      #  reads the data member QString
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::path
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4p'
          'ath',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::data' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DRender::Render::GLTFSkeletonLoader::BufferData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::data
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4d'
          'ata',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @byteLength.SET
    def _setByteLength(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::byteLength'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteLength', value, int)
      #  writes the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::byteLength
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData10'
          'byteLength',
          value,
      )

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::path'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::path
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4p'
          'ath',
          value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::data'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::data
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4d'
          'ata',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BufferData:
      """
      Gives a new Qt3DRender::Render::GLTFSkeletonLoader::BufferData made by
      Qt's copy constructor: a C++
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFSkeletonLoader.BufferData(self)

    def __deepcopy__(self, memo: dict) -> BufferData:
      """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader::BufferData whole."""
      return GLTFSkeletonLoader.BufferData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-bufferdata.html
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData()
      self._noteCreation(
          GLTFSkeletonLoader.BufferData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferData'
              'C1Ev',
          ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-bufferdata.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData(const
      #      QJsonObject &json)
      self._noteCreation(
          GLTFSkeletonLoader.BufferData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferData'
              'C1ERK11QJsonObject',
              self._valueOf(json),
          ))

    @overload(THIS)
    def __init__(self, other: GLTFSkeletonLoader.BufferData) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData(const
      Qt3DRender::Render::GLTFSkeletonLoader::BufferData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-bufferdata.html

      Parameters
      ----------

      other : GLTFSkeletonLoader.BufferData
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::GLTFSkeletonLoader::BufferData, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData(const
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferData &other)
      self._noteCreation(
          GLTFSkeletonLoader.BufferData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferData'
              'C1ERKS2_',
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

  class BufferView(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::GLTFSkeletonLoader::BufferView:
    a plain Python object standing in front of one C++
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView.

    C++ hands a Qt3DRender::Render::GLTFSkeletonLoader::BufferView around as
    a copy, so every C++ Qt3DRender::Render::GLTFSkeletonLoader::BufferView
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::GLTFSkeletonLoader::BufferView
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DRender::Render::GLTFSkeletonLoader::BufferView that
    Python can read are attributes, 4 in all: 'bufferIndex', 'byteOffset',
    'byteLength', 'target'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferView::~BufferView()':
      the destructor: Python removes its C++
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::GLTFSkeletonLoader::BufferView is created
      at the first use, not by
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferView(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::GLTFSkeletonLoader::BufferView
      back gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader::BufferView'

    #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader::BufferView()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DRender::Render::GLTFSkeletonLoader::BufferView behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::Render::GLTFSkeletonLoader::BufferView, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    bufferIndex = Field()
    byteOffset = Field()
    byteLength = Field()
    target = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bufferIndex.GET
    def _getBufferIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::bufferIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::bufferIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView11'
          'bufferIndex',
      )

    @byteOffset.GET
    def _getByteOffset(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteOffset'.
      """
      #  reads the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteOffset
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10'
          'byteOffset',
      )

    @byteLength.GET
    def _getByteLength(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteLength'.
      """
      #  reads the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteLength
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10'
          'byteLength',
      )

    @target.GET
    def _getTarget(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::target'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::target
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView6t'
          'arget',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bufferIndex.SET
    def _setBufferIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::bufferIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bufferIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::bufferIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView11'
          'bufferIndex',
          value,
      )

    @byteOffset.SET
    def _setByteOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteOffset', value, int)
      #  writes the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteOffset
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10'
          'byteOffset',
          value,
      )

    @byteLength.SET
    def _setByteLength(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteLength'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteLength', value, int)
      #  writes the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteLength
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10'
          'byteLength',
          value,
      )

    @target.SET
    def _setTarget(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::target'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('target', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::target
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView6t'
          'arget',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BufferView:
      """
      Gives a new Qt3DRender::Render::GLTFSkeletonLoader::BufferView made by
      Qt's copy constructor: a C++
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFSkeletonLoader.BufferView(self)

    def __deepcopy__(self, memo: dict) -> BufferView:
      """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader::BufferView whole."""
      return GLTFSkeletonLoader.BufferView(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-bufferview.html
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView()
      self._noteCreation(
          GLTFSkeletonLoader.BufferView, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferView'
              'C1Ev',
          ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-bufferview.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView(const
      #      QJsonObject &json)
      self._noteCreation(
          GLTFSkeletonLoader.BufferView, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferView'
              'C1ERK11QJsonObject',
              self._valueOf(json),
          ))

    @overload(THIS)
    def __init__(self, other: GLTFSkeletonLoader.BufferView) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView(const
      Qt3DRender::Render::GLTFSkeletonLoader::BufferView &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-bufferview.html

      Parameters
      ----------

      other : GLTFSkeletonLoader.BufferView
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::GLTFSkeletonLoader::BufferView, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView(const
      #      Qt3DRender::Render::GLTFSkeletonLoader::BufferView &other)
      self._noteCreation(
          GLTFSkeletonLoader.BufferView, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferView'
              'C1ERKS2_',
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

  class Node(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::GLTFSkeletonLoader::Node: a
    plain Python object standing in front of one C++
    Qt3DRender::Render::GLTFSkeletonLoader::Node.

    C++ hands a Qt3DRender::Render::GLTFSkeletonLoader::Node around as a
    copy, so every C++ Qt3DRender::Render::GLTFSkeletonLoader::Node behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::GLTFSkeletonLoader::Node yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's Qt3DRender::Render::GLTFSkeletonLoader::Node that Python can read
    are attributes, 6 in all: 'localTransform', 'name', 'parentNodeIndex',
    'cameraIndex', 'meshIndex', 'skinIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Render::GLTFSkeletonLoader::Node::~Node()': the
      destructor: Python removes its C++
      Qt3DRender::Render::GLTFSkeletonLoader::Node by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::GLTFSkeletonLoader::Node is created at the
      first use, not by 'Qt3DRender::Render::GLTFSkeletonLoader::Node(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::GLTFSkeletonLoader::Node back
      gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::GLTFSkeletonLoader::Node.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader::Node'

    #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader::Node()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DRender::Render::GLTFSkeletonLoader::Node behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Render::GLTFSkeletonLoader::Node,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    localTransform = Field()
    name = Field()
    parentNodeIndex = Field()
    cameraIndex = Field()
    meshIndex = Field()
    skinIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @localTransform.GET
    def _getLocalTransform(self) -> Qt3DCore.Sqt:
      """
      Reads Qt's data member 'Qt3DCore::Sqt
      Qt3DRender::Render::GLTFSkeletonLoader::Node::localTransform' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DRender::Render::GLTFSkeletonLoader::Node. It keeps
      this object alive while it is held.
      """
      #  reads the data member Qt3DCore::Sqt
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::localTransform
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node14localTr'
          'ansform',
      )
      return Qt3DCore.Sqt._cuteInside(address, self)

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DRender::Render::GLTFSkeletonLoader::Node::name'.
      """
      #  reads the data member QString
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::name
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node4name',
      )

    @parentNodeIndex.GET
    def _getParentNodeIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::parentNodeIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::parentNodeIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node15parentN'
          'odeIndex',
      )

    @cameraIndex.GET
    def _getCameraIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::cameraIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::cameraIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node11cameraI'
          'ndex',
      )

    @meshIndex.GET
    def _getMeshIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::meshIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::meshIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node9meshInde'
          'x',
      )

    @skinIndex.GET
    def _getSkinIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::skinIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::skinIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node9skinInde'
          'x',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @localTransform.SET
    def _setLocalTransform(self, value: Qt3DCore.Sqt) -> None:
      """
      Writes Qt's data member 'Qt3DCore::Sqt
      Qt3DRender::Render::GLTFSkeletonLoader::Node::localTransform'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.Sqt):
        raise TypeException('localTransform', value, Qt3DCore.Sqt)
      #  writes the data member Qt3DCore::Sqt
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::localTransform
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node14localTr'
          'ansform',
          self._valueOf(value),
      )

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DRender::Render::GLTFSkeletonLoader::Node::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::name
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node4name',
          value,
      )

    @parentNodeIndex.SET
    def _setParentNodeIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::parentNodeIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('parentNodeIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::parentNodeIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node15parentN'
          'odeIndex',
          value,
      )

    @cameraIndex.SET
    def _setCameraIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::cameraIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cameraIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::cameraIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node11cameraI'
          'ndex',
          value,
      )

    @meshIndex.SET
    def _setMeshIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::meshIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('meshIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::meshIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node9meshInde'
          'x',
          value,
      )

    @skinIndex.SET
    def _setSkinIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Node::skinIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('skinIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node::skinIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node9skinInde'
          'x',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Node:
      """
      Gives a new Qt3DRender::Render::GLTFSkeletonLoader::Node made by Qt's
      copy constructor: a C++ Qt3DRender::Render::GLTFSkeletonLoader::Node of
      its own, which Python owns, holding what this one holds.
      """
      return GLTFSkeletonLoader.Node(self)

    def __deepcopy__(self, memo: dict) -> Node:
      """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader::Node whole."""
      return GLTFSkeletonLoader.Node(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::Node::Node()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-node.html
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::Node::Node()
      self._noteCreation(GLTFSkeletonLoader.Node, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::Node::Node(const QJsonObject
      &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-node.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::Node::Node(const QJsonObject
      #      &json)
      self._noteCreation(GLTFSkeletonLoader.Node, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1ERK11QJso'
          'nObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFSkeletonLoader.Node) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::Node::Node(const
      Qt3DRender::Render::GLTFSkeletonLoader::Node &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-node.html

      Parameters
      ----------

      other : GLTFSkeletonLoader.Node
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::GLTFSkeletonLoader::Node, which stays Python's
        own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::Node::Node(const
      #      Qt3DRender::Render::GLTFSkeletonLoader::Node &other)
      self._noteCreation(GLTFSkeletonLoader.Node, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1ERKS2_',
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

  class RawData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::GLTFSkeletonLoader::RawData: a
    plain Python object standing in front of one C++
    Qt3DRender::Render::GLTFSkeletonLoader::RawData.

    C++ hands a Qt3DRender::Render::GLTFSkeletonLoader::RawData around as a
    copy, so every C++ Qt3DRender::Render::GLTFSkeletonLoader::RawData behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::GLTFSkeletonLoader::RawData yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's Qt3DRender::Render::GLTFSkeletonLoader::RawData that Python can
    read are attributes, 2 in all: 'data', 'byteLength'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Render::GLTFSkeletonLoader::RawData::~RawData()': the
      destructor: Python removes its C++
      Qt3DRender::Render::GLTFSkeletonLoader::RawData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::GLTFSkeletonLoader::RawData is created at
      the first use, not by
      'Qt3DRender::Render::GLTFSkeletonLoader::RawData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::GLTFSkeletonLoader::RawData
      back gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::GLTFSkeletonLoader::RawData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader::RawData'

    #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader::RawData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DRender::Render::GLTFSkeletonLoader::RawData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7RawDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DRender::Render::GLTFSkeletonLoader::RawData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    data = Field()
    byteLength = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.GET
    def _getData(self) -> Optional[str]:
      """
      Reads Qt's data member 'const char *
      Qt3DRender::Render::GLTFSkeletonLoader::RawData::data'.
      """
      #  reads the data member const char *
      #      Qt3DRender::Render::GLTFSkeletonLoader::RawData::data
      chars = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader7RawData4data',
      )
      return None if not chars else ctypes.string_at(chars).decode()

    @byteLength.GET
    def _getByteLength(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::RawData::byteLength'.
      """
      #  reads the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::RawData::byteLength
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader7RawData10byte'
          'Length',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.SET
    def _setData(self, value: str) -> None:
      """
      Writes Qt's data member 'const char *
      Qt3DRender::Render::GLTFSkeletonLoader::RawData::data'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('data', value, str)
      #  writes the data member const char *
      #      Qt3DRender::Render::GLTFSkeletonLoader::RawData::data
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader7RawData4data',
          self._bytesOf(value),
      )

    @byteLength.SET
    def _setByteLength(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DRender::Render::GLTFSkeletonLoader::RawData::byteLength'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteLength', value, int)
      #  writes the data member quint64
      #      Qt3DRender::Render::GLTFSkeletonLoader::RawData::byteLength
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader7RawData10byte'
          'Length',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RawData:
      """
      Gives a new Qt3DRender::Render::GLTFSkeletonLoader::RawData made by
      Qt's copy constructor: a C++
      Qt3DRender::Render::GLTFSkeletonLoader::RawData of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFSkeletonLoader.RawData(self)

    def __deepcopy__(self, memo: dict) -> RawData:
      """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader::RawData whole."""
      return GLTFSkeletonLoader.RawData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::RawData::RawData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-rawdata.html
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::RawData::RawData()
      self._noteCreation(
          GLTFSkeletonLoader.RawData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7RawDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: GLTFSkeletonLoader.RawData) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::RawData::RawData(const
      Qt3DRender::Render::GLTFSkeletonLoader::RawData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-rawdata.html

      Parameters
      ----------

      other : GLTFSkeletonLoader.RawData
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::GLTFSkeletonLoader::RawData, which stays Python's
        own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::RawData::RawData(const
      #      Qt3DRender::Render::GLTFSkeletonLoader::RawData &other)
      self._noteCreation(
          GLTFSkeletonLoader.RawData, lambda: Rituals.callFrom(
              'Qt3DRender',
              'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7RawDataC1ER'
              'KS2_',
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

  class Skin(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::GLTFSkeletonLoader::Skin: a
    plain Python object standing in front of one C++
    Qt3DRender::Render::GLTFSkeletonLoader::Skin.

    C++ hands a Qt3DRender::Render::GLTFSkeletonLoader::Skin around as a
    copy, so every C++ Qt3DRender::Render::GLTFSkeletonLoader::Skin behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::GLTFSkeletonLoader::Skin yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's Qt3DRender::Render::GLTFSkeletonLoader::Skin that Python can read
    are attributes, 2 in all: 'name', 'inverseBindAccessorIndex'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Render::GLTFSkeletonLoader::Skin::~Skin()': the
      destructor: Python removes its C++
      Qt3DRender::Render::GLTFSkeletonLoader::Skin by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::GLTFSkeletonLoader::Skin is created at the
      first use, not by 'Qt3DRender::Render::GLTFSkeletonLoader::Skin(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::GLTFSkeletonLoader::Skin back
      gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::GLTFSkeletonLoader::Skin.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader::Skin'

    #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader::Skin()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DRender::Render::GLTFSkeletonLoader::Skin behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Render::GLTFSkeletonLoader::Skin,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    inverseBindAccessorIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DRender::Render::GLTFSkeletonLoader::Skin::name'.
      """
      #  reads the data member QString
      #      Qt3DRender::Render::GLTFSkeletonLoader::Skin::name
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Skin4name',
      )

    @inverseBindAccessorIndex.GET
    def _getInverseBindAccessorIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Skin::inverseBindAccessorIndex'.
      """
      #  reads the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Skin::
      #      inverseBindAccessorIndex
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Skin24inverse'
          'BindAccessorIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DRender::Render::GLTFSkeletonLoader::Skin::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      Qt3DRender::Render::GLTFSkeletonLoader::Skin::name
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Skin4name',
          value,
      )

    @inverseBindAccessorIndex.SET
    def _setInverseBindAccessorIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DRender::Render::GLTFSkeletonLoader::Skin::inverseBindAccessorIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('inverseBindAccessorIndex', value, int)
      #  writes the data member int
      #      Qt3DRender::Render::GLTFSkeletonLoader::Skin::
      #      inverseBindAccessorIndex
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Skin24inverse'
          'BindAccessorIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Skin:
      """
      Gives a new Qt3DRender::Render::GLTFSkeletonLoader::Skin made by Qt's
      copy constructor: a C++ Qt3DRender::Render::GLTFSkeletonLoader::Skin of
      its own, which Python owns, holding what this one holds.
      """
      return GLTFSkeletonLoader.Skin(self)

    def __deepcopy__(self, memo: dict) -> Skin:
      """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader::Skin whole."""
      return GLTFSkeletonLoader.Skin(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-skin.html
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin()
      self._noteCreation(GLTFSkeletonLoader.Skin, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin(const QJsonObject
      &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-skin.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin(const QJsonObject
      #      &json)
      self._noteCreation(GLTFSkeletonLoader.Skin, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1ERK11QJso'
          'nObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFSkeletonLoader.Skin) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin(const
      Qt3DRender::Render::GLTFSkeletonLoader::Skin &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader-skin.html

      Parameters
      ----------

      other : GLTFSkeletonLoader.Skin
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::GLTFSkeletonLoader::Skin, which stays Python's
        own.
      """
      #  Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin(const
      #      Qt3DRender::Render::GLTFSkeletonLoader::Skin &other)
      self._noteCreation(GLTFSkeletonLoader.Skin, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1ERKS2_',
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

  @staticmethod
  @overload(int)
  def accessorTypeFromJSON(
      componentType: int,
  ) -> Qt3DCore.QAttribute.VertexBaseType:
    """
    Calls Qt's 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DRender::Render::GLTFSkeletonLoader::accessorTypeFromJSON(int
    componentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    componentType : int
      Passed on as it is.

    Returns
    -------

    Qt3DCore.QAttribute.VertexBaseType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.QAttribute.VertexBaseType(number)' gives.
    """
    #  Qt3DCore::QAttribute::VertexBaseType
    #      Qt3DRender::Render::GLTFSkeletonLoader::accessorTypeFromJSON(int
    #      componentType)
    return Qt3DCore.QAttribute.VertexBaseType(Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader20accessorTypeFrom'
        'JSONEi',
        componentType,
    ))

  @staticmethod
  @overload(Qt3DCore.QAttribute.VertexBaseType)
  def accessorTypeSize(
      componentType: Qt3DCore.QAttribute.VertexBaseType,
  ) -> int:
    """
    Calls Qt's 'uint
    Qt3DRender::Render::GLTFSkeletonLoader::accessorTypeSize(Qt3DCore::
    QAttribute::VertexBaseType componentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    componentType : Qt3DCore.QAttribute.VertexBaseType
      Passed on as its number.
    """
    #  uint Qt3DRender::Render::GLTFSkeletonLoader::accessorTypeSize(
    #      Qt3DCore::QAttribute::VertexBaseType componentType)
    return Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader16accessorTypeSize'
        'EN8Qt3DCore10QAttribute14VertexBaseTypeE',
        componentType.value,
    )

  @staticmethod
  @overload(str)
  def accessorDataSizeFromJson(type: str) -> int:
    """
    Calls Qt's 'uint
    Qt3DRender::Render::GLTFSkeletonLoader::accessorDataSizeFromJson(const
    QString &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  uint Qt3DRender::Render::GLTFSkeletonLoader::accessorDataSizeFromJson(
    #      const QString &type)
    return Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader24accessorDataSize'
        'FromJsonERK7QString',
        type,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::GLTFSkeletonLoader'

  #  Qt's '~Qt3DRender::Render::GLTFSkeletonLoader()'. Naming it makes this a
  #  value class: Python owns every C++
  #  Qt3DRender::Render::GLTFSkeletonLoader behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::GLTFSkeletonLoader, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_json = Field()
  m_basePath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_json.GET
  def _getM_json(self) -> QJsonDocument:
    """
    Reads Qt's data member 'QJsonDocument
    Qt3DRender::Render::GLTFSkeletonLoader::m_json' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::GLTFSkeletonLoader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QJsonDocument
    #      Qt3DRender::Render::GLTFSkeletonLoader::m_json
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader6m_json',
    )
    from ..QtCore import QJsonDocument
    return QJsonDocument._cuteInside(address, self)

  @m_basePath.GET
  def _getM_basePath(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::Render::GLTFSkeletonLoader::m_basePath'.
    """
    #  reads the data member QString
    #      Qt3DRender::Render::GLTFSkeletonLoader::m_basePath
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10m_basePath',
    )

  @overload(str)
  def resolveLocalData(self, path: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::Render::GLTFSkeletonLoader::resolveLocalData(const QString
    &path) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray
    #      Qt3DRender::Render::GLTFSkeletonLoader::resolveLocalData(const
    #      QString &path) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render18GLTFSkeletonLoader16resolveLocalDat'
        'aERK7QString',
        path,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(Skin)
  def createSkeletonFromSkin(
      self,
      skin: Skin,
  ) -> Qt3DRender.Render.SkeletonData:
    """
    Calls Qt's 'SkeletonData
    Qt3DRender::Render::GLTFSkeletonLoader::createSkeletonFromSkin(const Skin
    &skin) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    skin : Skin
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::GLTFSkeletonLoader::Skin, which stays Python's own.

    Returns
    -------

    Qt3DRender.Render.SkeletonData
      A new cute Qt3DRender::Render::SkeletonData around the copy Qt gave
      back. Python owns it.
    """
    #  SkeletonData
    #      Qt3DRender::Render::GLTFSkeletonLoader::createSkeletonFromSkin(
    #      const Skin &skin) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render18GLTFSkeletonLoader22createSkeletonF'
        'romSkinERKNS1_4SkinE',
        self._valueOf(skin),
    )
    return Qt3DRender.Render.SkeletonData._cuteOwning(address)

  @overload(Skin, int)
  def inverseBindMatrix(self, skin: Skin, jointIndex: int) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4
    Qt3DRender::Render::GLTFSkeletonLoader::inverseBindMatrix(const Skin
    &skin, int jointIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    skin : Skin
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::GLTFSkeletonLoader::Skin, which stays Python's own.

    jointIndex : int
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4
    #      Qt3DRender::Render::GLTFSkeletonLoader::inverseBindMatrix(const
    #      Skin &skin, int jointIndex) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render18GLTFSkeletonLoader17inverseBindMatr'
        'ixERKNS1_4SkinEi',
        self._valueOf(skin), jointIndex,
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(int, int)
  def accessorData(self, accessorIndex: int, index: int) -> RawData:
    """
    Calls Qt's 'RawData
    Qt3DRender::Render::GLTFSkeletonLoader::accessorData(int accessorIndex,
    int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    accessorIndex : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    RawData
      A new cute Qt3DRender::Render::GLTFSkeletonLoader::RawData around the
      copy Qt gave back. Python owns it.
    """
    #  RawData Qt3DRender::Render::GLTFSkeletonLoader::accessorData(int
    #      accessorIndex, int index) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render18GLTFSkeletonLoader12accessorDataEii',
        accessorIndex, index,
    )
    return Qt3DRender.Render.GLTFSkeletonLoader.RawData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_json.SET
  def _setM_json(self, value: QJsonDocument) -> None:
    """
    Writes Qt's data member 'QJsonDocument
    Qt3DRender::Render::GLTFSkeletonLoader::m_json'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QJsonDocument
    if not isinstance(value, QJsonDocument):
      raise TypeException('m_json', value, QJsonDocument)
    #  writes the data member QJsonDocument
    #      Qt3DRender::Render::GLTFSkeletonLoader::m_json
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader6m_json',
        self._valueOf(value),
    )

  @m_basePath.SET
  def _setM_basePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::Render::GLTFSkeletonLoader::m_basePath'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_basePath', value, str)
    #  writes the data member QString
    #      Qt3DRender::Render::GLTFSkeletonLoader::m_basePath
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10m_basePath',
        value,
    )

  @overload(str)
  def setBasePath(self, path: str) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::GLTFSkeletonLoader::setBasePath(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::Render::GLTFSkeletonLoader::setBasePath(const QString
    #      &path)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader11setBasePathERK7Q'
        'String',
        path,
    )

  @overload(QJsonDocument)
  def setJSON(self, json: QJsonDocument) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::GLTFSkeletonLoader::setJSON(const
    QJsonDocument &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html#setJSON

    Parameters
    ----------

    json : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::setJSON(const
    #      QJsonDocument &json)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7setJSONERK13QJson'
        'Document',
        self._valueOf(json),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GLTFSkeletonLoader:
    """
    Gives a new Qt3DRender::Render::GLTFSkeletonLoader made by Qt's copy
    constructor: a C++ Qt3DRender::Render::GLTFSkeletonLoader of its own,
    which Python owns, holding what this one holds.
    """
    return GLTFSkeletonLoader(self)

  def __deepcopy__(self, memo: dict) -> GLTFSkeletonLoader:
    """As '__copy__': C++ copies a Qt3DRender::Render::GLTFSkeletonLoader whole."""
    return GLTFSkeletonLoader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::GLTFSkeletonLoader::GLTFSkeletonLoader()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html
    """
    #  Qt3DRender::Render::GLTFSkeletonLoader::GLTFSkeletonLoader()
    self._noteCreation(GLTFSkeletonLoader, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GLTFSkeletonLoader) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::GLTFSkeletonLoader::GLTFSkeletonLoader(const
    Qt3DRender::Render::GLTFSkeletonLoader &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    other : GLTFSkeletonLoader
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::GLTFSkeletonLoader, which stays Python's own.
    """
    #  Qt3DRender::Render::GLTFSkeletonLoader::GLTFSkeletonLoader(const
    #      Qt3DRender::Render::GLTFSkeletonLoader &other)
    self._noteCreation(GLTFSkeletonLoader, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoaderC1ERKS1_',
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

  @overload(QIODevice)
  @overload(NoneType)
  def load(self, ioDev: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::GLTFSkeletonLoader::load(QIODevice
    *ioDev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html#load

    Parameters
    ----------

    ioDev : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::load(QIODevice *ioDev)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4loadEP9QIODevice',
        self._addressOf(ioDev),
    )

  @overload(str)
  def createSkeleton(
      self,
      skeletonName: str,
  ) -> Qt3DRender.Render.SkeletonData:
    """
    Calls Qt's 'SkeletonData
    Qt3DRender::Render::GLTFSkeletonLoader::createSkeleton(const QString
    &skeletonName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    skeletonName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Qt3DRender.Render.SkeletonData
      A new cute Qt3DRender::Render::SkeletonData around the copy Qt gave
      back. Python owns it.
    """
    #  SkeletonData
    #      Qt3DRender::Render::GLTFSkeletonLoader::createSkeleton(const
    #      QString &skeletonName)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader14createSkeletonER'
        'K7QString',
        skeletonName,
    )
    return Qt3DRender.Render.SkeletonData._cuteOwning(address)

  def parse(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::GLTFSkeletonLoader::parse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html#parse
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::parse()
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader5parseEv',
    )

  def parseGLTF2(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::GLTFSkeletonLoader::parseGLTF2()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::parseGLTF2()
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10parseGLTF2Ev',
    )

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::GLTFSkeletonLoader::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html#cleanup
    """
    #  void Qt3DRender::Render::GLTFSkeletonLoader::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7cleanupEv',
    )

  @overload(QJsonObject)
  def processJSONBuffer(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::GLTFSkeletonLoader::processJSONBuffer(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::processJSONBuffer(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader17processJSONBuffe'
        'rERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONBufferView(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::GLTFSkeletonLoader::processJSONBufferView(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::processJSONBufferView(
    #      const QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader21processJSONBuffe'
        'rViewERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONAccessor(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::GLTFSkeletonLoader::processJSONAccessor(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::processJSONAccessor(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader19processJSONAcces'
        'sorERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONSkin(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::GLTFSkeletonLoader::processJSONSkin(const QJsonObject
    &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::processJSONSkin(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader15processJSONSkinE'
        'RK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONNode(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::GLTFSkeletonLoader::processJSONNode(const QJsonObject
    &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DRender::Render::GLTFSkeletonLoader::processJSONNode(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader15processJSONNodeE'
        'RK11QJsonObject',
        self._valueOf(json),
    )

  def setupNodeParentLinks(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::GLTFSkeletonLoader::setupNodeParentLinks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-gltfskeletonloader.html
    """
    #  void Qt3DRender::Render::GLTFSkeletonLoader::setupNodeParentLinks()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader20setupNodeParentL'
        'inksEv',
    )
