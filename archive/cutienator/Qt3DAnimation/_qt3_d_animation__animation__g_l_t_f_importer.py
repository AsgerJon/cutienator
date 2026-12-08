"""
Qt3DAnimation::Animation::GLTFImporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/gltfimporter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::GLTFImporter to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice, QJsonDocument, QJsonObject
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


class GLTFImporter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::GLTFImporter.

  C++ hands a Qt3DAnimation::Animation::GLTFImporter around as a copy, so
  every C++ Qt3DAnimation::Animation::GLTFImporter behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::GLTFImporter that has a
  ritual and that Python can call so far, 21 names in all: 'load',
  'animations', 'createAnimationData', 'accessorTypeFromJSON',
  'accessorTypeSize', 'accessorDataSizeFromJson', 'setBasePath', 'setJSON',
  'parse', 'parseGLTF2', 'cleanup', 'createNodeIndexToJointIndexMap',
  'processJSONBuffer', 'processJSONBufferView', 'processJSONAccessor',
  'processJSONSkin', 'processJSONAnimation', 'processJSONNode',
  'setupNodeParentLinks', 'resolveLocalData', 'accessorData'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::GLTFImporter that Python can read are attributes,
  8 in all: 'm_json', 'm_basePath', 'm_bufferDatas', 'm_bufferViews',
  'm_accessors', 'm_skins', 'm_animations', 'm_nodes'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::GLTFImporter::~GLTFImporter()': the
    destructor: Python removes its C++ Qt3DAnimation::Animation::GLTFImporter
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::GLTFImporter is created at the first
    use, not by 'Qt3DAnimation::Animation::GLTFImporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::GLTFImporter back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::GLTFImporter.
  """

  #  The classes Qt writes inside Qt3DAnimation::Animation::GLTFImporter,
  #  each a class in here as in C++.

  class AccessorData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DAnimation::Animation::GLTFImporter::AccessorData: a plain Python
    object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::AccessorData.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::AccessorData around
    as a copy, so every C++
    Qt3DAnimation::Animation::GLTFImporter::AccessorData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::AccessorData
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DAnimation::Animation::GLTFImporter::AccessorData that
    Python can read are attributes, 6 in all: 'bufferViewIndex', 'type',
    'dataSize', 'count', 'byteOffset', 'byteStride'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AccessorData::~AccessorData(
      )': the destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::AccessorData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::AccessorData is created
      at the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::AccessorData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      Qt3DAnimation::Animation::GLTFImporter::AccessorData back gives a copy
      the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::AccessorData.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::AccessorData'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::AccessorData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::AccessorData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::AccessorData, each read and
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
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::bufferViewIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::
      #      bufferViewIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '15bufferViewIndex',
      )

    @type.GET
    def _getType(self) -> Qt3DCore.QAttribute.VertexBaseType:
      """
      Reads Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::type'.
      """
      #  reads the data member Qt3DCore::QAttribute::VertexBaseType
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::type
      return Qt3DCore.QAttribute.VertexBaseType(self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '4type',
      ))

    @dataSize.GET
    def _getDataSize(self) -> int:
      """
      Reads Qt's data member 'uint
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::dataSize'.
      """
      #  reads the data member uint
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::dataSize
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '8dataSize',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::count'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::count
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '5count',
      )

    @byteOffset.GET
    def _getByteOffset(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteOffset'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteOffset
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '10byteOffset',
      )

    @byteStride.GET
    def _getByteStride(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteStride'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteStride
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '10byteStride',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bufferViewIndex.SET
    def _setBufferViewIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::bufferViewIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bufferViewIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::
      #      bufferViewIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '15bufferViewIndex',
          value,
      )

    @type.SET
    def _setType(self, value: Qt3DCore.QAttribute.VertexBaseType) -> None:
      """
      Writes Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::type'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.QAttribute.VertexBaseType):
        raise TypeException(
            'type', value, Qt3DCore.QAttribute.VertexBaseType)
      #  writes the data member Qt3DCore::QAttribute::VertexBaseType
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::type
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '4type',
          value.value,
      )

    @dataSize.SET
    def _setDataSize(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::dataSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('dataSize', value, int)
      #  writes the data member uint
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::dataSize
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '8dataSize',
          value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::count'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::count
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '5count',
          value,
      )

    @byteOffset.SET
    def _setByteOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteOffset', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteOffset
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
          '10byteOffset',
          value,
      )

    @byteStride.SET
    def _setByteStride(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteStride'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteStride', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteStride
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData'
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
      Gives a new Qt3DAnimation::Animation::GLTFImporter::AccessorData made
      by Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::AccessorData of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.AccessorData(self)

    def __deepcopy__(self, memo: dict) -> AccessorData:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::AccessorData whole."""
      return GLTFImporter.AccessorData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-accessordata.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData()
      self._noteCreation(GLTFImporter.AccessorData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1'
          'Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData(
      const QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-accessordata.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::AccessorData::
      #      AccessorData(const QJsonObject &json)
      self._noteCreation(GLTFImporter.AccessorData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1'
          'ERK11QJsonObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.AccessorData) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData(
      const Qt3DAnimation::Animation::GLTFImporter::AccessorData &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-accessordata.html

      Parameters
      ----------

      other : GLTFImporter.AccessorData
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::AccessorData, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::AccessorData::
      #      AccessorData(const
      #      Qt3DAnimation::Animation::GLTFImporter::AccessorData &other)
      self._noteCreation(GLTFImporter.AccessorData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1'
          'ERKS2_',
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>': the
  #  list of Qt3DAnimation::Animation::GLTFImporter::AccessorData, which
  #  'QList[AccessorData]' gives. It is made here, so that there is one as
  #  soon as there can be a
  #  Qt3DAnimation::Animation::GLTFImporter::AccessorData.
  QList.createSpecialization(
      AccessorData, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__AccessorData',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__AccessorData',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__AccessorData',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__AccessorData',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__AccessorData',
  )

  class Animation(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::Animation:
    a plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::Animation.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::Animation around as a
    copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::Animation
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::Animation
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DAnimation::Animation::GLTFImporter::Animation that
    Python can read are attributes, 1 in all: 'name'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::GLTFImporter::Animation::~Animation()':
      the destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::Animation by it, and has no
      other use for it.
    - Qt's 'reads the data member QList<Channel>
      Qt3DAnimation::Animation::GLTFImporter::Animation::channels': a list of
      'Qt3DAnimation::Animation::GLTFImporter::Channel': names
      'Qt3DAnimation::Animation::GLTFImporter::Channel', which stands beside
      this class inside 'Qt3DAnimation::Animation::GLTFImporter' and cannot
      be named from here.
    - Qt's 'reads the data member QList<Sampler>
      Qt3DAnimation::Animation::GLTFImporter::Animation::samplers': a list of
      'Qt3DAnimation::Animation::GLTFImporter::Sampler': names
      'Qt3DAnimation::Animation::GLTFImporter::Sampler', which stands beside
      this class inside 'Qt3DAnimation::Animation::GLTFImporter' and cannot
      be named from here.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::Animation is created at
      the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::Animation(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::Animation
      back gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::Animation.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::Animation'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::Animation()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::Animation behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::Animation, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Animation::name'.
      """
      #  reads the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Animation::name
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter9Animation4nam'
          'e',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Animation::name'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Animation::name
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter9Animation4nam'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Animation:
      """
      Gives a new Qt3DAnimation::Animation::GLTFImporter::Animation made by
      Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::Animation of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.Animation(self)

    def __deepcopy__(self, memo: dict) -> Animation:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::Animation whole."""
      return GLTFImporter.Animation(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Animation::Animation()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-animation.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Animation::Animation()
      self._noteCreation(GLTFImporter.Animation, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Animation::Animation(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-animation.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Animation::Animation(const
      #      QJsonObject &json)
      self._noteCreation(GLTFImporter.Animation, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1ERK1'
          '1QJsonObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.Animation) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Animation::Animation(const
      Qt3DAnimation::Animation::GLTFImporter::Animation &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-animation.html

      Parameters
      ----------

      other : GLTFImporter.Animation
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::Animation, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Animation::Animation(const
      #      Qt3DAnimation::Animation::GLTFImporter::Animation &other)
      self._noteCreation(GLTFImporter.Animation, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1ERKS'
          '2_',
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::Animation>': the
  #  list of Qt3DAnimation::Animation::GLTFImporter::Animation, which
  #  'QList[Animation]' gives. It is made here, so that there is one as soon
  #  as there can be a Qt3DAnimation::Animation::GLTFImporter::Animation.
  QList.createSpecialization(
      Animation, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Animation',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Animation',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Animation',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Animation',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Animation',
  )

  class AnimationNameAndChannels(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels: a plain
    Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels.

    C++ hands a
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels around
    as a copy, so every C++
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels
    that Python can read are attributes, 2 in all: 'name', 'channels'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::
      ~AnimationNameAndChannels()': the destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels is
      created at the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels(
      ...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels back
      gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels'

    #  Qt's
    #  '~Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels()'.
    #  Naming it makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannelsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    name = Field()
    channels = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::name'.
      """
      #  reads the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::
      #      AnimationNameAndChannels::name
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter24AnimationNam'
          'eAndChannels4name',
      )

    @channels.GET
    def _getChannels(self) -> QList[Qt3DAnimation.Animation.Channel]:
      """
      Reads Qt's data member 'QVector<Qt3DAnimation::Animation::Channel>
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::channels'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels. It
      keeps this object alive while it is held.
      """
      #  reads the data member QVector<Qt3DAnimation::Animation::Channel>
      #      Qt3DAnimation::Animation::GLTFImporter::
      #      AnimationNameAndChannels::channels
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter24AnimationNam'
          'eAndChannels8channels',
      )
      return QList[Qt3DAnimation.Animation.Channel]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::
      #      AnimationNameAndChannels::name
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter24AnimationNam'
          'eAndChannels4name',
          value,
      )

    @channels.SET
    def _setChannels(
        self,
        value: QList[Qt3DAnimation.Animation.Channel],
    ) -> None:
      """
      Writes Qt's data member 'QVector<Qt3DAnimation::Animation::Channel>
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::channels'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[Qt3DAnimation.Animation.Channel](value)
      if not isinstance(value, QList[Qt3DAnimation.Animation.Channel]):
        raise TypeException(
            'channels', value, QList[Qt3DAnimation.Animation.Channel])
      #  writes the data member QVector<Qt3DAnimation::Animation::Channel>
      #      Qt3DAnimation::Animation::GLTFImporter::
      #      AnimationNameAndChannels::channels
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter24AnimationNam'
          'eAndChannels8channels',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AnimationNameAndChannels:
      """
      Gives a new
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels made
      by Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels of its
      own, which Python owns, holding what this one holds.
      """
      return GLTFImporter.AnimationNameAndChannels(self)

    def __deepcopy__(self, memo: dict) -> AnimationNameAndChannels:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels whole."""
      return GLTFImporter.AnimationNameAndChannels(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::
      AnimationNameAndChannels()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-animationnameandchannels.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::
      #      AnimationNameAndChannels::AnimationNameAndChannels()
      self._noteCreation(
          GLTFImporter.AnimationNameAndChannels, lambda: Rituals.callFrom(
              'Qt3DAnimation',
              'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24AnimationN'
              'ameAndChannelsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.AnimationNameAndChannels) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::
      AnimationNameAndChannels(const
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-animationnameandchannels.html

      Parameters
      ----------

      other : GLTFImporter.AnimationNameAndChannels
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels,
        which stays Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::
      #      AnimationNameAndChannels::AnimationNameAndChannels(const
      #      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels
      #      &other)
      self._noteCreation(
          GLTFImporter.AnimationNameAndChannels, lambda: Rituals.callFrom(
              'Qt3DAnimation',
              'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24AnimationN'
              'ameAndChannelsC1ERKS2_',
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
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::BufferData:
    a plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::BufferData.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::BufferData around as
    a copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::BufferData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::BufferData
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DAnimation::Animation::GLTFImporter::BufferData that
    Python can read are attributes, 3 in all: 'byteLength', 'path', 'data';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferData::~BufferData()':
      the destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::BufferData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::BufferData is created
      at the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::BufferData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::BufferData
      back gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::BufferData.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::BufferData'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::BufferData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::BufferData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::BufferData, each read and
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
      Qt3DAnimation::Animation::GLTFImporter::BufferData::byteLength'.
      """
      #  reads the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData::byteLength
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferData10'
          'byteLength',
      )

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::BufferData::path'.
      """
      #  reads the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData::path
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferData4p'
          'ath',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      Qt3DAnimation::Animation::GLTFImporter::BufferData::data' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DAnimation::Animation::GLTFImporter::BufferData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData::data
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferData4d'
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
      Qt3DAnimation::Animation::GLTFImporter::BufferData::byteLength'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteLength', value, int)
      #  writes the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData::byteLength
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferData10'
          'byteLength',
          value,
      )

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::BufferData::path'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData::path
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferData4p'
          'ath',
          value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DAnimation::Animation::GLTFImporter::BufferData::data'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData::data
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferData4d'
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
      Gives a new Qt3DAnimation::Animation::GLTFImporter::BufferData made by
      Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::BufferData of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.BufferData(self)

    def __deepcopy__(self, memo: dict) -> BufferData:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::BufferData whole."""
      return GLTFImporter.BufferData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-bufferdata.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData()
      self._noteCreation(GLTFImporter.BufferData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-bufferdata.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData(const
      #      QJsonObject &json)
      self._noteCreation(GLTFImporter.BufferData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1ER'
          'K11QJsonObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.BufferData) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData(const
      Qt3DAnimation::Animation::GLTFImporter::BufferData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-bufferdata.html

      Parameters
      ----------

      other : GLTFImporter.BufferData
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::BufferData, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData(const
      #      Qt3DAnimation::Animation::GLTFImporter::BufferData &other)
      self._noteCreation(GLTFImporter.BufferData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1ER'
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>': the
  #  list of Qt3DAnimation::Animation::GLTFImporter::BufferData, which
  #  'QList[BufferData]' gives. It is made here, so that there is one as soon
  #  as there can be a Qt3DAnimation::Animation::GLTFImporter::BufferData.
  QList.createSpecialization(
      BufferData, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__BufferData',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__BufferData',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__BufferData',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__BufferData',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__BufferData',
  )

  class BufferView(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::BufferView:
    a plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::BufferView.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::BufferView around as
    a copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::BufferView
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::BufferView
    yet. It can be made from Python, in 3 ways; see '__init__'. The data
    members of Qt's Qt3DAnimation::Animation::GLTFImporter::BufferView that
    Python can read are attributes, 4 in all: 'byteOffset', 'byteLength',
    'bufferIndex', 'target'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferView::~BufferView()':
      the destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::BufferView by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::BufferView is created
      at the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::BufferView(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::BufferView
      back gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::BufferView.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::BufferView'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::BufferView()'. Naming
    #  it makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::BufferView behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::BufferView, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    byteOffset = Field()
    byteLength = Field()
    bufferIndex = Field()
    target = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @byteOffset.GET
    def _getByteOffset(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteOffset'.
      """
      #  reads the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteOffset
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView10'
          'byteOffset',
      )

    @byteLength.GET
    def _getByteLength(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteLength'.
      """
      #  reads the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteLength
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView10'
          'byteLength',
      )

    @bufferIndex.GET
    def _getBufferIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::BufferView::bufferIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::bufferIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView11'
          'bufferIndex',
      )

    @target.GET
    def _getTarget(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::BufferView::target'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::target
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView6t'
          'arget',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @byteOffset.SET
    def _setByteOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteOffset', value, int)
      #  writes the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteOffset
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView10'
          'byteOffset',
          value,
      )

    @byteLength.SET
    def _setByteLength(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteLength'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteLength', value, int)
      #  writes the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteLength
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView10'
          'byteLength',
          value,
      )

    @bufferIndex.SET
    def _setBufferIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::BufferView::bufferIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bufferIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::bufferIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView11'
          'bufferIndex',
          value,
      )

    @target.SET
    def _setTarget(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::BufferView::target'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('target', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView::target
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView6t'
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
      Gives a new Qt3DAnimation::Animation::GLTFImporter::BufferView made by
      Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::BufferView of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.BufferView(self)

    def __deepcopy__(self, memo: dict) -> BufferView:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::BufferView whole."""
      return GLTFImporter.BufferView(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-bufferview.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView()
      self._noteCreation(GLTFImporter.BufferView, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-bufferview.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView(const
      #      QJsonObject &json)
      self._noteCreation(GLTFImporter.BufferView, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1ER'
          'K11QJsonObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.BufferView) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView(const
      Qt3DAnimation::Animation::GLTFImporter::BufferView &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-bufferview.html

      Parameters
      ----------

      other : GLTFImporter.BufferView
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::BufferView, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView(const
      #      Qt3DAnimation::Animation::GLTFImporter::BufferView &other)
      self._noteCreation(GLTFImporter.BufferView, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1ER'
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>': the
  #  list of Qt3DAnimation::Animation::GLTFImporter::BufferView, which
  #  'QList[BufferView]' gives. It is made here, so that there is one as soon
  #  as there can be a Qt3DAnimation::Animation::GLTFImporter::BufferView.
  QList.createSpecialization(
      BufferView, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__BufferView',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__BufferView',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__BufferView',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__BufferView',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__BufferView',
  )

  class Channel(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::Channel: a
    plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::Channel.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::Channel around as a
    copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::Channel behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::Channel yet.
    It can be made from Python, in 3 ways; see '__init__'. The data members
    of Qt's Qt3DAnimation::Animation::GLTFImporter::Channel that Python can
    read are attributes, 3 in all: 'samplerIndex', 'targetNodeIndex',
    'targetProperty'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::GLTFImporter::Channel::~Channel()': the
      destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::Channel by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::Channel is created at
      the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::Channel(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::Channel
      back gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::Channel.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::Channel'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::Channel()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::Channel behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::Channel, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    samplerIndex = Field()
    targetNodeIndex = Field()
    targetProperty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @samplerIndex.GET
    def _getSamplerIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Channel::samplerIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Channel::samplerIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Channel12samp'
          'lerIndex',
      )

    @targetNodeIndex.GET
    def _getTargetNodeIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Channel::targetNodeIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Channel::targetNodeIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Channel15targ'
          'etNodeIndex',
      )

    @targetProperty.GET
    def _getTargetProperty(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Channel::targetProperty'.
      """
      #  reads the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Channel::targetProperty
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Channel14targ'
          'etProperty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @samplerIndex.SET
    def _setSamplerIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Channel::samplerIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('samplerIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Channel::samplerIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Channel12samp'
          'lerIndex',
          value,
      )

    @targetNodeIndex.SET
    def _setTargetNodeIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Channel::targetNodeIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('targetNodeIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Channel::targetNodeIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Channel15targ'
          'etNodeIndex',
          value,
      )

    @targetProperty.SET
    def _setTargetProperty(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Channel::targetProperty'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('targetProperty', value, str)
      #  writes the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Channel::targetProperty
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Channel14targ'
          'etProperty',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Channel:
      """
      Gives a new Qt3DAnimation::Animation::GLTFImporter::Channel made by
      Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::Channel of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.Channel(self)

    def __deepcopy__(self, memo: dict) -> Channel:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::Channel whole."""
      return GLTFImporter.Channel(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Channel::Channel()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-channel.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Channel::Channel()
      self._noteCreation(GLTFImporter.Channel, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Channel::Channel(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-channel.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Channel::Channel(const
      #      QJsonObject &json)
      self._noteCreation(GLTFImporter.Channel, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1ERK11Q'
          'JsonObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.Channel) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Channel::Channel(const
      Qt3DAnimation::Animation::GLTFImporter::Channel &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-channel.html

      Parameters
      ----------

      other : GLTFImporter.Channel
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::Channel, which stays Python's
        own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Channel::Channel(const
      #      Qt3DAnimation::Animation::GLTFImporter::Channel &other)
      self._noteCreation(GLTFImporter.Channel, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1ERKS2_',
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::Channel>': the list
  #  of Qt3DAnimation::Animation::GLTFImporter::Channel, which
  #  'QList[Channel]' gives. It is made here, so that there is one as soon as
  #  there can be a Qt3DAnimation::Animation::GLTFImporter::Channel.
  QList.createSpecialization(
      Channel, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Channel',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Channel',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Channel',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Channel',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Channel',
  )

  class Node(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::Node: a
    plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::Node.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::Node around as a
    copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::Node behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::Node yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's Qt3DAnimation::Animation::GLTFImporter::Node that Python can read
    are attributes, 7 in all: 'localTransform', 'childNodeIndices', 'name',
    'parentNodeIndex', 'cameraIndex', 'meshIndex', 'skinIndex'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::GLTFImporter::Node::~Node()': the
      destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::Node by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::Node is created at the
      first use, not by 'Qt3DAnimation::Animation::GLTFImporter::Node(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::Node back
      gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::Node.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::Node'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::Node()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::Node behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DAnimation::Animation::GLTFImporter::Node,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    localTransform = Field()
    childNodeIndices = Field()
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
      Qt3DAnimation::Animation::GLTFImporter::Node::localTransform' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DAnimation::Animation::GLTFImporter::Node. It keeps
      this object alive while it is held.
      """
      #  reads the data member Qt3DCore::Sqt
      #      Qt3DAnimation::Animation::GLTFImporter::Node::localTransform
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node14localTr'
          'ansform',
      )
      return Qt3DCore.Sqt._cuteInside(address, self)

    @childNodeIndices.GET
    def _getChildNodeIndices(self) -> QList['qint64']:
      """
      Reads Qt's data member 'QList<qsizetype>
      Qt3DAnimation::Animation::GLTFImporter::Node::childNodeIndices' in
      place: what it gives stands for the member itself, and a change made
      through it changes this Qt3DAnimation::Animation::GLTFImporter::Node.
      It keeps this object alive while it is held.
      """
      #  reads the data member QList<qsizetype>
      #      Qt3DAnimation::Animation::GLTFImporter::Node::childNodeIndices
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node16childNo'
          'deIndices',
      )
      return QList['qint64']._cuteInside(address, self)

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Node::name'.
      """
      #  reads the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Node::name
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node4name',
      )

    @parentNodeIndex.GET
    def _getParentNodeIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::parentNodeIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::parentNodeIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node15parentN'
          'odeIndex',
      )

    @cameraIndex.GET
    def _getCameraIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::cameraIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::cameraIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node11cameraI'
          'ndex',
      )

    @meshIndex.GET
    def _getMeshIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::meshIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::meshIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node9meshInde'
          'x',
      )

    @skinIndex.GET
    def _getSkinIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::skinIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::skinIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node9skinInde'
          'x',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @localTransform.SET
    def _setLocalTransform(self, value: Qt3DCore.Sqt) -> None:
      """
      Writes Qt's data member 'Qt3DCore::Sqt
      Qt3DAnimation::Animation::GLTFImporter::Node::localTransform'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.Sqt):
        raise TypeException('localTransform', value, Qt3DCore.Sqt)
      #  writes the data member Qt3DCore::Sqt
      #      Qt3DAnimation::Animation::GLTFImporter::Node::localTransform
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node14localTr'
          'ansform',
          self._valueOf(value),
      )

    @childNodeIndices.SET
    def _setChildNodeIndices(self, value: QList['qint64']) -> None:
      """
      Writes Qt's data member 'QList<qsizetype>
      Qt3DAnimation::Animation::GLTFImporter::Node::childNodeIndices'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['qint64'](value)
      if not isinstance(value, QList['qint64']):
        raise TypeException('childNodeIndices', value, QList['qint64'])
      #  writes the data member QList<qsizetype>
      #      Qt3DAnimation::Animation::GLTFImporter::Node::childNodeIndices
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node16childNo'
          'deIndices',
          self._valueOf(value),
      )

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Node::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Node::name
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node4name',
          value,
      )

    @parentNodeIndex.SET
    def _setParentNodeIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::parentNodeIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('parentNodeIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::parentNodeIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node15parentN'
          'odeIndex',
          value,
      )

    @cameraIndex.SET
    def _setCameraIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::cameraIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cameraIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::cameraIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node11cameraI'
          'ndex',
          value,
      )

    @meshIndex.SET
    def _setMeshIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::meshIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('meshIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::meshIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node9meshInde'
          'x',
          value,
      )

    @skinIndex.SET
    def _setSkinIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Node::skinIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('skinIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Node::skinIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node9skinInde'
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
      Gives a new Qt3DAnimation::Animation::GLTFImporter::Node made by Qt's
      copy constructor: a C++ Qt3DAnimation::Animation::GLTFImporter::Node of
      its own, which Python owns, holding what this one holds.
      """
      return GLTFImporter.Node(self)

    def __deepcopy__(self, memo: dict) -> Node:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::Node whole."""
      return GLTFImporter.Node(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Node::Node()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-node.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Node::Node()
      self._noteCreation(GLTFImporter.Node, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Node::Node(const QJsonObject
      &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-node.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Node::Node(const QJsonObject
      #      &json)
      self._noteCreation(GLTFImporter.Node, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1ERK11QJso'
          'nObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.Node) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Node::Node(const
      Qt3DAnimation::Animation::GLTFImporter::Node &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-node.html

      Parameters
      ----------

      other : GLTFImporter.Node
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::Node, which stays Python's
        own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Node::Node(const
      #      Qt3DAnimation::Animation::GLTFImporter::Node &other)
      self._noteCreation(GLTFImporter.Node, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1ERKS2_',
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::Node>': the list of
  #  Qt3DAnimation::Animation::GLTFImporter::Node, which 'QList[Node]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  Qt3DAnimation::Animation::GLTFImporter::Node.
  QList.createSpecialization(
      Node, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Node',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Node',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Node',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Node',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Node',
  )

  class RawData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::RawData: a
    plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::RawData.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::RawData around as a
    copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::RawData behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::RawData yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's Qt3DAnimation::Animation::GLTFImporter::RawData that Python can
    read are attributes, 2 in all: 'data', 'byteLength'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::GLTFImporter::RawData::~RawData()': the
      destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::RawData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::RawData is created at
      the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::RawData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::RawData
      back gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::RawData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::RawData'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::RawData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::RawData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7RawDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::RawData, each read and written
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
      Qt3DAnimation::Animation::GLTFImporter::RawData::data'.
      """
      #  reads the data member const char *
      #      Qt3DAnimation::Animation::GLTFImporter::RawData::data
      chars = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7RawData4data',
      )
      return None if not chars else ctypes.string_at(chars).decode()

    @byteLength.GET
    def _getByteLength(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DAnimation::Animation::GLTFImporter::RawData::byteLength'.
      """
      #  reads the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::RawData::byteLength
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7RawData10byte'
          'Length',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.SET
    def _setData(self, value: str) -> None:
      """
      Writes Qt's data member 'const char *
      Qt3DAnimation::Animation::GLTFImporter::RawData::data'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('data', value, str)
      #  writes the data member const char *
      #      Qt3DAnimation::Animation::GLTFImporter::RawData::data
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7RawData4data',
          self._bytesOf(value),
      )

    @byteLength.SET
    def _setByteLength(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DAnimation::Animation::GLTFImporter::RawData::byteLength'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteLength', value, int)
      #  writes the data member quint64
      #      Qt3DAnimation::Animation::GLTFImporter::RawData::byteLength
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7RawData10byte'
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
      Gives a new Qt3DAnimation::Animation::GLTFImporter::RawData made by
      Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::RawData of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.RawData(self)

    def __deepcopy__(self, memo: dict) -> RawData:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::RawData whole."""
      return GLTFImporter.RawData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::RawData::RawData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-rawdata.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::RawData::RawData()
      self._noteCreation(GLTFImporter.RawData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7RawDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.RawData) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::RawData::RawData(const
      Qt3DAnimation::Animation::GLTFImporter::RawData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-rawdata.html

      Parameters
      ----------

      other : GLTFImporter.RawData
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::RawData, which stays Python's
        own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::RawData::RawData(const
      #      Qt3DAnimation::Animation::GLTFImporter::RawData &other)
      self._noteCreation(GLTFImporter.RawData, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7RawDataC1ERKS2_',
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

  class Sampler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::Sampler: a
    plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::Sampler.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::Sampler around as a
    copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::Sampler behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's Qt3DAnimation::Animation::GLTFImporter::Sampler
    that has a ritual and that Python can call so far, 1 name in all:
    'interpolationModeString'. It can be made from Python, in 3 ways; see
    '__init__'. The data members of Qt's
    Qt3DAnimation::Animation::GLTFImporter::Sampler that Python can read are
    attributes, 3 in all: 'inputAccessorIndex', 'outputAccessorIndex',
    'interpolationMode'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::GLTFImporter::Sampler::~Sampler()': the
      destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::Sampler by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::Sampler is created at
      the first use, not by
      'Qt3DAnimation::Animation::GLTFImporter::Sampler(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::Sampler
      back gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::Sampler.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJsonObject = WAIT['QJsonObject']

    #  The enums Qt writes inside
    #  Qt3DAnimation::Animation::GLTFImporter::Sampler, each a class in here
    #  as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class InterpolationMode(CuteNum):
      """
      The enum
      'Qt3DAnimation::Animation::GLTFImporter::Sampler::InterpolationMode' of
      Qt, with the 4 names Qt gives in it.
      """

      Linear = Kee[int](0)
      Step = Kee[int](1)
      CatmullRomSpline = Kee[int](2)
      CubicSpline = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::Sampler'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::Sampler()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::Sampler behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::Animation::GLTFImporter::Sampler, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    inputAccessorIndex = Field()
    outputAccessorIndex = Field()
    interpolationMode = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @inputAccessorIndex.GET
    def _getInputAccessorIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Sampler::inputAccessorIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      inputAccessorIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Sampler18inpu'
          'tAccessorIndex',
      )

    @outputAccessorIndex.GET
    def _getOutputAccessorIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Sampler::outputAccessorIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      outputAccessorIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Sampler19outp'
          'utAccessorIndex',
      )

    @interpolationMode.GET
    def _getInterpolationMode(self) -> InterpolationMode:
      """
      Reads Qt's data member
      'Qt3DAnimation::Animation::GLTFImporter::Sampler::InterpolationMode
      Qt3DAnimation::Animation::GLTFImporter::Sampler::interpolationMode'.
      """
      #  reads the data member InterpolationMode
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      interpolationMode
      return GLTFImporter.Sampler.InterpolationMode(self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Sampler17inte'
          'rpolationMode',
      ))

    def interpolationModeString(self) -> str:
      """
      Calls Qt's 'QString Qt3DAnimation::Animation::GLTFImporter::Sampler::
      interpolationModeString() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-sampler.html

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      interpolationModeString() const
      return self.uglySide.call(
          'ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter7Sampler23inter'
          'polationModeStringEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @inputAccessorIndex.SET
    def _setInputAccessorIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Sampler::inputAccessorIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('inputAccessorIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      inputAccessorIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Sampler18inpu'
          'tAccessorIndex',
          value,
      )

    @outputAccessorIndex.SET
    def _setOutputAccessorIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Sampler::outputAccessorIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('outputAccessorIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      outputAccessorIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Sampler19outp'
          'utAccessorIndex',
          value,
      )

    @interpolationMode.SET
    def _setInterpolationMode(self, value: InterpolationMode) -> None:
      """
      Writes Qt's data member
      'Qt3DAnimation::Animation::GLTFImporter::Sampler::InterpolationMode
      Qt3DAnimation::Animation::GLTFImporter::Sampler::interpolationMode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, GLTFImporter.Sampler.InterpolationMode):
        raise TypeException(
            'interpolationMode', value, GLTFImporter.Sampler.InterpolationMode)
      #  writes the data member InterpolationMode
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler::
      #      interpolationMode
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Sampler17inte'
          'rpolationMode',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Sampler:
      """
      Gives a new Qt3DAnimation::Animation::GLTFImporter::Sampler made by
      Qt's copy constructor: a C++
      Qt3DAnimation::Animation::GLTFImporter::Sampler of its own, which
      Python owns, holding what this one holds.
      """
      return GLTFImporter.Sampler(self)

    def __deepcopy__(self, memo: dict) -> Sampler:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::Sampler whole."""
      return GLTFImporter.Sampler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-sampler.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler()
      self._noteCreation(GLTFImporter.Sampler, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler(const
      QJsonObject &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-sampler.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler(const
      #      QJsonObject &json)
      self._noteCreation(GLTFImporter.Sampler, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1ERK11Q'
          'JsonObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.Sampler) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler(const
      Qt3DAnimation::Animation::GLTFImporter::Sampler &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-sampler.html

      Parameters
      ----------

      other : GLTFImporter.Sampler
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::Sampler, which stays Python's
        own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler(const
      #      Qt3DAnimation::Animation::GLTFImporter::Sampler &other)
      self._noteCreation(GLTFImporter.Sampler, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1ERKS2_',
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>': the list
  #  of Qt3DAnimation::Animation::GLTFImporter::Sampler, which
  #  'QList[Sampler]' gives. It is made here, so that there is one as soon as
  #  there can be a Qt3DAnimation::Animation::GLTFImporter::Sampler.
  QList.createSpecialization(
      Sampler, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Sampler',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Sampler',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Sampler',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Sampler',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Sampler',
  )

  class Skin(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::Animation::GLTFImporter::Skin: a
    plain Python object standing in front of one C++
    Qt3DAnimation::Animation::GLTFImporter::Skin.

    C++ hands a Qt3DAnimation::Animation::GLTFImporter::Skin around as a
    copy, so every C++ Qt3DAnimation::Animation::GLTFImporter::Skin behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::Animation::GLTFImporter::Skin yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's Qt3DAnimation::Animation::GLTFImporter::Skin that Python can read
    are attributes, 3 in all: 'name', 'inverseBindAccessorIndex',
    'jointNodeIndices'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::Animation::GLTFImporter::Skin::~Skin()': the
      destructor: Python removes its C++
      Qt3DAnimation::Animation::GLTFImporter::Skin by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::Animation::GLTFImporter::Skin is created at the
      first use, not by 'Qt3DAnimation::Animation::GLTFImporter::Skin(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::Animation::GLTFImporter::Skin back
      gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::Animation::GLTFImporter::Skin.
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
    __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter::Skin'

    #  Qt's '~Qt3DAnimation::Animation::GLTFImporter::Skin()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::Animation::GLTFImporter::Skin behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DAnimation::Animation::GLTFImporter::Skin,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    inverseBindAccessorIndex = Field()
    jointNodeIndices = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Skin::name'.
      """
      #  reads the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Skin::name
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Skin4name',
      )

    @inverseBindAccessorIndex.GET
    def _getInverseBindAccessorIndex(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Skin::inverseBindAccessorIndex'.
      """
      #  reads the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Skin::
      #      inverseBindAccessorIndex
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Skin24inverse'
          'BindAccessorIndex',
      )

    @jointNodeIndices.GET
    def _getJointNodeIndices(self) -> QList['qint64']:
      """
      Reads Qt's data member 'QList<qsizetype>
      Qt3DAnimation::Animation::GLTFImporter::Skin::jointNodeIndices' in
      place: what it gives stands for the member itself, and a change made
      through it changes this Qt3DAnimation::Animation::GLTFImporter::Skin.
      It keeps this object alive while it is held.
      """
      #  reads the data member QList<qsizetype>
      #      Qt3DAnimation::Animation::GLTFImporter::Skin::jointNodeIndices
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Skin16jointNo'
          'deIndices',
      )
      return QList['qint64']._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DAnimation::Animation::GLTFImporter::Skin::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      Qt3DAnimation::Animation::GLTFImporter::Skin::name
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Skin4name',
          value,
      )

    @inverseBindAccessorIndex.SET
    def _setInverseBindAccessorIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DAnimation::Animation::GLTFImporter::Skin::inverseBindAccessorIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('inverseBindAccessorIndex', value, int)
      #  writes the data member int
      #      Qt3DAnimation::Animation::GLTFImporter::Skin::
      #      inverseBindAccessorIndex
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Skin24inverse'
          'BindAccessorIndex',
          value,
      )

    @jointNodeIndices.SET
    def _setJointNodeIndices(self, value: QList['qint64']) -> None:
      """
      Writes Qt's data member 'QList<qsizetype>
      Qt3DAnimation::Animation::GLTFImporter::Skin::jointNodeIndices'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['qint64'](value)
      if not isinstance(value, QList['qint64']):
        raise TypeException('jointNodeIndices', value, QList['qint64'])
      #  writes the data member QList<qsizetype>
      #      Qt3DAnimation::Animation::GLTFImporter::Skin::jointNodeIndices
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Skin16jointNo'
          'deIndices',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Skin:
      """
      Gives a new Qt3DAnimation::Animation::GLTFImporter::Skin made by Qt's
      copy constructor: a C++ Qt3DAnimation::Animation::GLTFImporter::Skin of
      its own, which Python owns, holding what this one holds.
      """
      return GLTFImporter.Skin(self)

    def __deepcopy__(self, memo: dict) -> Skin:
      """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter::Skin whole."""
      return GLTFImporter.Skin(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Skin::Skin()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-skin.html
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Skin::Skin()
      self._noteCreation(GLTFImporter.Skin, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1Ev',
      ))

    @overload(QJsonObject)
    def __init__(self, json: QJsonObject) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Skin::Skin(const QJsonObject
      &json)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-skin.html

      Parameters
      ----------

      json : QJsonObject
        Passed on as a value: Qt reads the C++ QJsonObject, which stays
        Python's own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Skin::Skin(const QJsonObject
      #      &json)
      self._noteCreation(GLTFImporter.Skin, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1ERK11QJso'
          'nObject',
          self._valueOf(json),
      ))

    @overload(THIS)
    def __init__(self, other: GLTFImporter.Skin) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::Animation::GLTFImporter::Skin::Skin(const
      Qt3DAnimation::Animation::GLTFImporter::Skin &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter-skin.html

      Parameters
      ----------

      other : GLTFImporter.Skin
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::Animation::GLTFImporter::Skin, which stays Python's
        own.
      """
      #  Qt3DAnimation::Animation::GLTFImporter::Skin::Skin(const
      #      Qt3DAnimation::Animation::GLTFImporter::Skin &other)
      self._noteCreation(GLTFImporter.Skin, lambda: Rituals.callFrom(
          'Qt3DAnimation',
          'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1ERKS2_',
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

  #  Qt's 'QList<Qt3DAnimation::Animation::GLTFImporter::Skin>': the list of
  #  Qt3DAnimation::Animation::GLTFImporter::Skin, which 'QList[Skin]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  Qt3DAnimation::Animation::GLTFImporter::Skin.
  QList.createSpecialization(
      Skin, 'value',
      make='ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Skin',
      add='ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Skin',
      size='ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Skin',
      at='ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Skin',
      drop='ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Skin',
  )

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
    Qt3DAnimation::Animation::GLTFImporter::accessorTypeFromJSON(int
    componentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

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
    #      Qt3DAnimation::Animation::GLTFImporter::accessorTypeFromJSON(int
    #      componentType)
    return Qt3DCore.QAttribute.VertexBaseType(Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter20accessorTypeFrom'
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
    Qt3DAnimation::Animation::GLTFImporter::accessorTypeSize(Qt3DCore::
    QAttribute::VertexBaseType componentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    componentType : Qt3DCore.QAttribute.VertexBaseType
      Passed on as its number.
    """
    #  uint Qt3DAnimation::Animation::GLTFImporter::accessorTypeSize(
    #      Qt3DCore::QAttribute::VertexBaseType componentType)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter16accessorTypeSize'
        'EN8Qt3DCore10QAttribute14VertexBaseTypeE',
        componentType.value,
    )

  @staticmethod
  @overload(str)
  def accessorDataSizeFromJson(type: str) -> int:
    """
    Calls Qt's 'uint
    Qt3DAnimation::Animation::GLTFImporter::accessorDataSizeFromJson(const
    QString &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  uint Qt3DAnimation::Animation::GLTFImporter::accessorDataSizeFromJson(
    #      const QString &type)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24accessorDataSize'
        'FromJsonERK7QString',
        type,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::GLTFImporter'

  #  Qt's '~Qt3DAnimation::Animation::GLTFImporter()'. Naming it makes this a
  #  value class: Python owns every C++
  #  Qt3DAnimation::Animation::GLTFImporter behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation9Animation12GLTFImporterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::GLTFImporter, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_json = Field()
  m_basePath = Field()
  m_bufferDatas = Field()
  m_bufferViews = Field()
  m_accessors = Field()
  m_skins = Field()
  m_animations = Field()
  m_nodes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_json.GET
  def _getM_json(self) -> QJsonDocument:
    """
    Reads Qt's data member 'QJsonDocument
    Qt3DAnimation::Animation::GLTFImporter::m_json' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive while
    it is held.
    """
    #  reads the data member QJsonDocument
    #      Qt3DAnimation::Animation::GLTFImporter::m_json
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter6m_json',
    )
    from ..QtCore import QJsonDocument
    return QJsonDocument._cuteInside(address, self)

  @m_basePath.GET
  def _getM_basePath(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::Animation::GLTFImporter::m_basePath'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::Animation::GLTFImporter::m_basePath
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter10m_basePath',
    )

  @m_bufferDatas.GET
  def _getM_bufferDatas(self) -> QList[BufferData]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>
    Qt3DAnimation::Animation::GLTFImporter::m_bufferDatas' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<BufferData>
    #      Qt3DAnimation::Animation::GLTFImporter::m_bufferDatas
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter13m_bufferDatas',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.BufferData]._cuteInside(address, self)

  @m_bufferViews.GET
  def _getM_bufferViews(self) -> QList[BufferView]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>
    Qt3DAnimation::Animation::GLTFImporter::m_bufferViews' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<BufferView>
    #      Qt3DAnimation::Animation::GLTFImporter::m_bufferViews
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter13m_bufferViews',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.BufferView]._cuteInside(address, self)

  @m_accessors.GET
  def _getM_accessors(self) -> QList[AccessorData]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>
    Qt3DAnimation::Animation::GLTFImporter::m_accessors' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<AccessorData>
    #      Qt3DAnimation::Animation::GLTFImporter::m_accessors
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter11m_accessors',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.AccessorData]._cuteInside(address, self)

  @m_skins.GET
  def _getM_skins(self) -> QList[Skin]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::Skin>
    Qt3DAnimation::Animation::GLTFImporter::m_skins' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Skin>
    #      Qt3DAnimation::Animation::GLTFImporter::m_skins
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7m_skins',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.Skin]._cuteInside(address, self)

  @m_animations.GET
  def _getM_animations(self) -> QList[Animation]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::Animation>
    Qt3DAnimation::Animation::GLTFImporter::m_animations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<Animation>
    #      Qt3DAnimation::Animation::GLTFImporter::m_animations
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter12m_animations',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.Animation]._cuteInside(address, self)

  @m_nodes.GET
  def _getM_nodes(self) -> QList[Node]:
    """
    Reads Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::Node>
    Qt3DAnimation::Animation::GLTFImporter::m_nodes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::GLTFImporter. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Node>
    #      Qt3DAnimation::Animation::GLTFImporter::m_nodes
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation12GLTFImporter7m_nodes',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.Node]._cuteInside(address, self)

  def animations(self) -> QList[Animation]:
    """
    Calls Qt's 'const QList<Animation>
    Qt3DAnimation::Animation::GLTFImporter::animations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Returns
    -------

    QList[Animation]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<Animation>
    #      Qt3DAnimation::Animation::GLTFImporter::animations() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter10animationsEv',
    )
    return QList[Qt3DAnimation.Animation.GLTFImporter.Animation]._cuteOwning(address)

  @overload(int)
  @overload(int, str)
  def createAnimationData(
      self,
      animationIndex: int,
      animationName: str = '',
  ) -> AnimationNameAndChannels:
    """
    Calls Qt's 'AnimationNameAndChannels
    Qt3DAnimation::Animation::GLTFImporter::createAnimationData(qsizetype
    animationIndex, const QString &animationName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    animationIndex : int
      Passed on as it is.

    animationName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    AnimationNameAndChannels
      A new cute
      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels around
      the copy Qt gave back. Python owns it.
    """
    #  AnimationNameAndChannels
    #      Qt3DAnimation::Animation::GLTFImporter::createAnimationData(
    #      qsizetype animationIndex, const QString &animationName) const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter19createAnimation'
        'DataExRK7QString',
        animationIndex, animationName,
    )
    return Qt3DAnimation.Animation.GLTFImporter.AnimationNameAndChannels._cuteOwning(address)

  @overload(Skin)
  def createNodeIndexToJointIndexMap(
      self,
      skin: Skin,
  ) -> QHash['qsizetype', 'qsizetype']:
    """
    Calls Qt's 'QHash<qsizetype, qsizetype>
    Qt3DAnimation::Animation::GLTFImporter::createNodeIndexToJointIndexMap(
    const Skin &skin) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    skin : Skin
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::GLTFImporter::Skin, which stays Python's own.

    Returns
    -------

    QHash['qsizetype', 'qsizetype']
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<qsizetype, qsizetype> Qt3DAnimation::Animation::GLTFImporter::
    #      createNodeIndexToJointIndexMap(const Skin &skin) const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter30createNodeIndex'
        'ToJointIndexMapERKNS1_4SkinE',
        self._valueOf(skin),
    )
    return QHash['qsizetype', 'qsizetype']._cuteOwning(address)

  @overload(str)
  def resolveLocalData(self, path: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DAnimation::Animation::GLTFImporter::resolveLocalData(const QString
    &path) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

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
    #      Qt3DAnimation::Animation::GLTFImporter::resolveLocalData(const
    #      QString &path) const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter16resolveLocalDat'
        'aERK7QString',
        path,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int, int)
  def accessorData(self, accessorIndex: int, index: int) -> RawData:
    """
    Calls Qt's 'RawData
    Qt3DAnimation::Animation::GLTFImporter::accessorData(int accessorIndex,
    int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    accessorIndex : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    RawData
      A new cute Qt3DAnimation::Animation::GLTFImporter::RawData around the
      copy Qt gave back. Python owns it.
    """
    #  RawData Qt3DAnimation::Animation::GLTFImporter::accessorData(int
    #      accessorIndex, int index) const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter12accessorDataEii',
        accessorIndex, index,
    )
    return Qt3DAnimation.Animation.GLTFImporter.RawData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_json.SET
  def _setM_json(self, value: QJsonDocument) -> None:
    """
    Writes Qt's data member 'QJsonDocument
    Qt3DAnimation::Animation::GLTFImporter::m_json'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QJsonDocument
    if not isinstance(value, QJsonDocument):
      raise TypeException('m_json', value, QJsonDocument)
    #  writes the data member QJsonDocument
    #      Qt3DAnimation::Animation::GLTFImporter::m_json
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter6m_json',
        self._valueOf(value),
    )

  @m_basePath.SET
  def _setM_basePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::Animation::GLTFImporter::m_basePath'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_basePath', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::Animation::GLTFImporter::m_basePath
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter10m_basePath',
        value,
    )

  @m_bufferDatas.SET
  def _setM_bufferDatas(self, value: QList[BufferData]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>
    Qt3DAnimation::Animation::GLTFImporter::m_bufferDatas'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.GLTFImporter.BufferData](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.GLTFImporter.BufferData]):
      raise TypeException(
          'm_bufferDatas', value, QList[Qt3DAnimation.Animation.GLTFImporter.BufferData])
    #  writes the data member QList<BufferData>
    #      Qt3DAnimation::Animation::GLTFImporter::m_bufferDatas
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter13m_bufferDatas',
        self._valueOf(value),
    )

  @m_bufferViews.SET
  def _setM_bufferViews(self, value: QList[BufferView]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>
    Qt3DAnimation::Animation::GLTFImporter::m_bufferViews'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.GLTFImporter.BufferView](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.GLTFImporter.BufferView]):
      raise TypeException(
          'm_bufferViews', value, QList[Qt3DAnimation.Animation.GLTFImporter.BufferView])
    #  writes the data member QList<BufferView>
    #      Qt3DAnimation::Animation::GLTFImporter::m_bufferViews
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter13m_bufferViews',
        self._valueOf(value),
    )

  @m_accessors.SET
  def _setM_accessors(self, value: QList[AccessorData]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>
    Qt3DAnimation::Animation::GLTFImporter::m_accessors'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.GLTFImporter.AccessorData](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.GLTFImporter.AccessorData]):
      raise TypeException(
          'm_accessors', value, QList[Qt3DAnimation.Animation.GLTFImporter.AccessorData])
    #  writes the data member QList<AccessorData>
    #      Qt3DAnimation::Animation::GLTFImporter::m_accessors
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter11m_accessors',
        self._valueOf(value),
    )

  @m_skins.SET
  def _setM_skins(self, value: QList[Skin]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::Skin>
    Qt3DAnimation::Animation::GLTFImporter::m_skins'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.GLTFImporter.Skin](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.GLTFImporter.Skin]):
      raise TypeException(
          'm_skins', value, QList[Qt3DAnimation.Animation.GLTFImporter.Skin])
    #  writes the data member QList<Skin>
    #      Qt3DAnimation::Animation::GLTFImporter::m_skins
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7m_skins',
        self._valueOf(value),
    )

  @m_animations.SET
  def _setM_animations(self, value: QList[Animation]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::Animation>
    Qt3DAnimation::Animation::GLTFImporter::m_animations'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.GLTFImporter.Animation](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.GLTFImporter.Animation]):
      raise TypeException(
          'm_animations', value, QList[Qt3DAnimation.Animation.GLTFImporter.Animation])
    #  writes the data member QList<Animation>
    #      Qt3DAnimation::Animation::GLTFImporter::m_animations
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter12m_animations',
        self._valueOf(value),
    )

  @m_nodes.SET
  def _setM_nodes(self, value: QList[Node]) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DAnimation::Animation::GLTFImporter::Node>
    Qt3DAnimation::Animation::GLTFImporter::m_nodes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.GLTFImporter.Node](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.GLTFImporter.Node]):
      raise TypeException(
          'm_nodes', value, QList[Qt3DAnimation.Animation.GLTFImporter.Node])
    #  writes the data member QList<Node>
    #      Qt3DAnimation::Animation::GLTFImporter::m_nodes
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation12GLTFImporter7m_nodes',
        self._valueOf(value),
    )

  @overload(str)
  def setBasePath(self, path: str) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::GLTFImporter::setBasePath(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::Animation::GLTFImporter::setBasePath(const QString
    #      &path)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter11setBasePathERK7Q'
        'String',
        path,
    )

  @overload(QJsonDocument)
  def setJSON(self, json: QJsonDocument) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::Animation::GLTFImporter::setJSON(const
    QJsonDocument &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html#setJSON

    Parameters
    ----------

    json : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::setJSON(const
    #      QJsonDocument &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7setJSONERK13QJson'
        'Document',
        self._valueOf(json),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GLTFImporter:
    """
    Gives a new Qt3DAnimation::Animation::GLTFImporter made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::GLTFImporter of its own,
    which Python owns, holding what this one holds.
    """
    return GLTFImporter(self)

  def __deepcopy__(self, memo: dict) -> GLTFImporter:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::GLTFImporter whole."""
    return GLTFImporter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::GLTFImporter::GLTFImporter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html
    """
    #  Qt3DAnimation::Animation::GLTFImporter::GLTFImporter()
    self._noteCreation(GLTFImporter, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GLTFImporter) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::GLTFImporter::GLTFImporter(const
    Qt3DAnimation::Animation::GLTFImporter &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    other : GLTFImporter
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::GLTFImporter, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::GLTFImporter::GLTFImporter(const
    #      Qt3DAnimation::Animation::GLTFImporter &other)
    self._noteCreation(GLTFImporter, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporterC1ERKS1_',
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
    Calls Qt's 'bool Qt3DAnimation::Animation::GLTFImporter::load(QIODevice
    *ioDev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html#load

    Parameters
    ----------

    ioDev : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::load(QIODevice *ioDev)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4loadEP9QIODevice',
        self._addressOf(ioDev),
    )

  def parse(self) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::Animation::GLTFImporter::parse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html#parse
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::parse()
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter5parseEv',
    )

  def parseGLTF2(self) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::Animation::GLTFImporter::parseGLTF2()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::parseGLTF2()
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10parseGLTF2Ev',
    )

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::GLTFImporter::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html#cleanup
    """
    #  void Qt3DAnimation::Animation::GLTFImporter::cleanup()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7cleanupEv',
    )

  @overload(QJsonObject)
  def processJSONBuffer(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::GLTFImporter::processJSONBuffer(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::processJSONBuffer(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter17processJSONBuffe'
        'rERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONBufferView(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::GLTFImporter::processJSONBufferView(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::processJSONBufferView(
    #      const QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter21processJSONBuffe'
        'rViewERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONAccessor(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::GLTFImporter::processJSONAccessor(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::processJSONAccessor(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter19processJSONAcces'
        'sorERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONSkin(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::GLTFImporter::processJSONSkin(const QJsonObject
    &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::processJSONSkin(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter15processJSONSkinE'
        'RK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONAnimation(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::GLTFImporter::processJSONAnimation(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool
    #      Qt3DAnimation::Animation::GLTFImporter::processJSONAnimation(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter20processJSONAnima'
        'tionERK11QJsonObject',
        self._valueOf(json),
    )

  @overload(QJsonObject)
  def processJSONNode(self, json: QJsonObject) -> bool:
    """
    Calls Qt's 'bool
    Qt3DAnimation::Animation::GLTFImporter::processJSONNode(const QJsonObject
    &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  bool Qt3DAnimation::Animation::GLTFImporter::processJSONNode(const
    #      QJsonObject &json)
    return self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter15processJSONNodeE'
        'RK11QJsonObject',
        self._valueOf(json),
    )

  def setupNodeParentLinks(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::GLTFImporter::setupNodeParentLinks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-gltfimporter.html
    """
    #  void Qt3DAnimation::Animation::GLTFImporter::setupNodeParentLinks()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation12GLTFImporter20setupNodeParentL'
        'inksEv',
    )
