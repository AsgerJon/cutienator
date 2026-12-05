"""
QSSGMesh::MeshInternal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMesh::MeshInternal to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGRenderComponentType, QSSGMesh

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice
  from . import QSSGBounds3
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MeshInternal(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMesh::MeshInternal: a plain Python object
  standing in front of one C++ QSSGMesh::MeshInternal.

  C++ hands a QSSGMesh::MeshInternal around as a copy, so every C++
  QSSGMesh::MeshInternal behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGMesh::MeshInternal that has a ritual and that
  Python can call so far, 17 names in all: 'readFileHeader',
  'writeFileHeader', 'readMeshData', 'writeMeshHeader', 'writeMeshData',
  'byteSizeForComponentType', 'getPositionAttrName', 'getNormalAttrName',
  'getUV0AttrName', 'getUV1AttrName', 'getLightmapUVAttrName',
  'getTexTanAttrName', 'getTexBinormalAttrName', 'getColorAttrName',
  'getJointAttrName', 'getWeightAttrName', 'calculateSubsetBounds'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMesh::MeshInternal::~MeshInternal()': the destructor: Python
    removes its C++ QSSGMesh::MeshInternal by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSSGMesh::MeshInternal is created at the first use, not by
    'QSSGMesh::MeshInternal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMesh::MeshInternal back gives a copy the ritual
    made for Python, in a new cute QSSGMesh::MeshInternal.
  """

  #  The classes Qt writes inside QSSGMesh::MeshInternal, each a class in
  #  here as in C++.

  class MeshDataHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::MeshInternal::MeshDataHeader: a plain
    Python object standing in front of one C++
    QSSGMesh::MeshInternal::MeshDataHeader.

    C++ hands a QSSGMesh::MeshInternal::MeshDataHeader around as a copy, so
    every C++ QSSGMesh::MeshInternal::MeshDataHeader behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGMesh::MeshInternal::MeshDataHeader that has a
    ritual and that Python can call so far, 5 names in all: 'withDefaults',
    'isValid', 'hasLightmapSizeHint', 'hasLodDataHint',
    'hasSeparateTargetBuffer'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSSGMesh::MeshInternal::MeshDataHeader that Python can read are
    attributes, 4 in all: 'fileId', 'fileVersion', 'flags', 'sizeInBytes';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::MeshInternal::MeshDataHeader::~MeshDataHeader()': the
      destructor: Python removes its C++
      QSSGMesh::MeshInternal::MeshDataHeader by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGMesh::MeshInternal::MeshDataHeader is created at the first
      use, not by 'QSSGMesh::MeshInternal::MeshDataHeader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::MeshInternal::MeshDataHeader back gives a
      copy the ritual made for Python, in a new cute
      QSSGMesh::MeshInternal::MeshDataHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def withDefaults() -> MeshInternal.MeshDataHeader:
      """
      Calls Qt's 'MeshDataHeader
      QSSGMesh::MeshInternal::MeshDataHeader::withDefaults()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html

      Returns
      -------

      MeshInternal.MeshDataHeader
        A new cute QSSGMesh::MeshInternal::MeshDataHeader around the copy Qt
        gave back. Python owns it.
      """
      #  MeshDataHeader
      #      QSSGMesh::MeshInternal::MeshDataHeader::withDefaults()
      address = Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeader12withDefaultsEv',
      )
      return MeshInternal.MeshDataHeader._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::MeshInternal::MeshDataHeader'

    #  Qt's '~QSSGMesh::MeshInternal::MeshDataHeader()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGMesh::MeshInternal::MeshDataHeader behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeaderD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::MeshInternal::MeshDataHeader, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    fileId = Field()
    fileVersion = Field()
    flags = Field()
    sizeInBytes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileId.GET
    def _getFileId(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshDataHeader::fileId'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::MeshDataHeader::fileId
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader6fileId',
      )

    @fileVersion.GET
    def _getFileVersion(self) -> int:
      """
      Reads Qt's data member 'quint16
      QSSGMesh::MeshInternal::MeshDataHeader::fileVersion'.
      """
      #  reads the data member quint16
      #      QSSGMesh::MeshInternal::MeshDataHeader::fileVersion
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader11fileVersion',
      )

    @flags.GET
    def _getFlags(self) -> int:
      """
      Reads Qt's data member 'quint16
      QSSGMesh::MeshInternal::MeshDataHeader::flags'.
      """
      #  reads the data member quint16
      #      QSSGMesh::MeshInternal::MeshDataHeader::flags
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader5flags',
      )

    @sizeInBytes.GET
    def _getSizeInBytes(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshDataHeader::sizeInBytes'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::MeshDataHeader::sizeInBytes
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal14MeshDataHeader11sizeInBytes',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QSSGMesh::MeshInternal::MeshDataHeader::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html
      """
      #  bool QSSGMesh::MeshInternal::MeshDataHeader::isValid() const
      return self.uglySide.call(
          'ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader7isValidEv',
      )

    def hasLightmapSizeHint(self) -> bool:
      """
      Calls Qt's 'bool
      QSSGMesh::MeshInternal::MeshDataHeader::hasLightmapSizeHint() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html
      """
      #  bool QSSGMesh::MeshInternal::MeshDataHeader::hasLightmapSizeHint()
      #      const
      return self.uglySide.call(
          'ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader19hasLightmapSi'
          'zeHintEv',
      )

    def hasLodDataHint(self) -> bool:
      """
      Calls Qt's 'bool
      QSSGMesh::MeshInternal::MeshDataHeader::hasLodDataHint() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html
      """
      #  bool QSSGMesh::MeshInternal::MeshDataHeader::hasLodDataHint() const
      return self.uglySide.call(
          'ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader14hasLodDataHin'
          'tEv',
      )

    def hasSeparateTargetBuffer(self) -> bool:
      """
      Calls Qt's 'bool
      QSSGMesh::MeshInternal::MeshDataHeader::hasSeparateTargetBuffer()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html
      """
      #  bool
      #      QSSGMesh::MeshInternal::MeshDataHeader::hasSeparateTargetBuffer(
      #      ) const
      return self.uglySide.call(
          'ritual_ZNK8QSSGMesh12MeshInternal14MeshDataHeader23hasSeparateTa'
          'rgetBufferEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileId.SET
    def _setFileId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshDataHeader::fileId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fileId', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::MeshDataHeader::fileId
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader6fileId', value,
      )

    @fileVersion.SET
    def _setFileVersion(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QSSGMesh::MeshInternal::MeshDataHeader::fileVersion'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fileVersion', value, int)
      #  writes the data member quint16
      #      QSSGMesh::MeshInternal::MeshDataHeader::fileVersion
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader11fileVersion',
          value,
      )

    @flags.SET
    def _setFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QSSGMesh::MeshInternal::MeshDataHeader::flags'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flags', value, int)
      #  writes the data member quint16
      #      QSSGMesh::MeshInternal::MeshDataHeader::flags
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader5flags', value,
      )

    @sizeInBytes.SET
    def _setSizeInBytes(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshDataHeader::sizeInBytes'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sizeInBytes', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::MeshDataHeader::sizeInBytes
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal14MeshDataHeader11sizeInBytes',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MeshDataHeader:
      """
      Gives a new QSSGMesh::MeshInternal::MeshDataHeader made by Qt's copy
      constructor: a C++ QSSGMesh::MeshInternal::MeshDataHeader of its own,
      which Python owns, holding what this one holds.
      """
      return MeshInternal.MeshDataHeader(self)

    def __deepcopy__(self, memo: dict) -> MeshDataHeader:
      """As '__copy__': C++ copies a QSSGMesh::MeshInternal::MeshDataHeader whole."""
      return MeshInternal.MeshDataHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::MeshDataHeader::MeshDataHeader()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html
      """
      #  QSSGMesh::MeshInternal::MeshDataHeader::MeshDataHeader()
      self._noteCreation(
          MeshInternal.MeshDataHeader, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeaderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: MeshInternal.MeshDataHeader) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::MeshDataHeader::MeshDataHeader(const
      QSSGMesh::MeshInternal::MeshDataHeader &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshdataheader.html

      Parameters
      ----------

      other : MeshInternal.MeshDataHeader
        Passed on as a value: Qt reads the C++
        QSSGMesh::MeshInternal::MeshDataHeader, which stays Python's own.
      """
      #  QSSGMesh::MeshInternal::MeshDataHeader::MeshDataHeader(const
      #      QSSGMesh::MeshInternal::MeshDataHeader &other)
      self._noteCreation(
          MeshInternal.MeshDataHeader, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh12MeshInternal14MeshDataHeaderC1ERKS1_',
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

  class MeshOffsetTracker(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::MeshInternal::MeshOffsetTracker: a plain
    Python object standing in front of one C++
    QSSGMesh::MeshInternal::MeshOffsetTracker.

    C++ hands a QSSGMesh::MeshInternal::MeshOffsetTracker around as a copy,
    so every C++ QSSGMesh::MeshInternal::MeshOffsetTracker behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGMesh::MeshInternal::MeshOffsetTracker that has
    a ritual and that Python can call so far, 3 names in all: 'offset',
    'alignedAdvance', 'advance'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSSGMesh::MeshInternal::MeshOffsetTracker that Python can read are
    attributes, 2 in all: 'startOffset', 'byteCounter'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::MeshInternal::MeshOffsetTracker::~MeshOffsetTracker()':
      the destructor: Python removes its C++
      QSSGMesh::MeshInternal::MeshOffsetTracker by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGMesh::MeshInternal::MeshOffsetTracker is created at the
      first use, not by 'QSSGMesh::MeshInternal::MeshOffsetTracker(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::MeshInternal::MeshOffsetTracker back
      gives a copy the ritual made for Python, in a new cute
      QSSGMesh::MeshInternal::MeshOffsetTracker.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::MeshInternal::MeshOffsetTracker'

    #  What C++ makes a QSSGMesh::MeshInternal::MeshOffsetTracker of,
    #  unasked, where a QSSGMesh::MeshInternal::MeshOffsetTracker is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QSSGMesh::MeshInternal::MeshOffsetTracker is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('int',)

    #  Qt's '~QSSGMesh::MeshInternal::MeshOffsetTracker()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGMesh::MeshInternal::MeshOffsetTracker behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTrackerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::MeshInternal::MeshOffsetTracker,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    startOffset = Field()
    byteCounter = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startOffset.GET
    def _getStartOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshOffsetTracker::startOffset'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::MeshOffsetTracker::startOffset
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal17MeshOffsetTracker11startOffs'
          'et',
      )

    @byteCounter.GET
    def _getByteCounter(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshOffsetTracker::byteCounter'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::MeshOffsetTracker::byteCounter
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal17MeshOffsetTracker11byteCount'
          'er',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startOffset.SET
    def _setStartOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshOffsetTracker::startOffset'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('startOffset', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::MeshOffsetTracker::startOffset
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal17MeshOffsetTracker11startOffs'
          'et',
          value,
      )

    @byteCounter.SET
    def _setByteCounter(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::MeshOffsetTracker::byteCounter'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteCounter', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::MeshOffsetTracker::byteCounter
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal17MeshOffsetTracker11byteCount'
          'er',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MeshOffsetTracker:
      """
      Gives a new QSSGMesh::MeshInternal::MeshOffsetTracker made by Qt's copy
      constructor: a C++ QSSGMesh::MeshInternal::MeshOffsetTracker of its
      own, which Python owns, holding what this one holds.
      """
      return MeshInternal.MeshOffsetTracker(self)

    def __deepcopy__(self, memo: dict) -> MeshOffsetTracker:
      """As '__copy__': C++ copies a QSSGMesh::MeshInternal::MeshOffsetTracker whole."""
      return MeshInternal.MeshOffsetTracker(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __init__(self, offset: int) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::MeshOffsetTracker::MeshOffsetTracker(int
      offset)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshoffsettracker.html

      Parameters
      ----------

      offset : int
        Passed on as it is.
      """
      #  QSSGMesh::MeshInternal::MeshOffsetTracker::MeshOffsetTracker(int
      #      offset)
      self._noteCreation(
          MeshInternal.MeshOffsetTracker, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTrackerC1Ei',
              offset,
          ))

    @overload(THIS)
    def __init__(self, other: MeshInternal.MeshOffsetTracker) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::MeshOffsetTracker::MeshOffsetTracker(const
      QSSGMesh::MeshInternal::MeshOffsetTracker &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshoffsettracker.html

      Parameters
      ----------

      other : MeshInternal.MeshOffsetTracker
        Passed on as a value: Qt reads the C++
        QSSGMesh::MeshInternal::MeshOffsetTracker, which stays Python's own.
      """
      #  QSSGMesh::MeshInternal::MeshOffsetTracker::MeshOffsetTracker(const
      #      QSSGMesh::MeshInternal::MeshOffsetTracker &other)
      self._noteCreation(
          MeshInternal.MeshOffsetTracker, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTrackerC1ERKS1_',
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

    def offset(self) -> int:
      """
      Calls Qt's 'int QSSGMesh::MeshInternal::MeshOffsetTracker::offset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshoffsettracker.html
      """
      #  int QSSGMesh::MeshInternal::MeshOffsetTracker::offset()
      return self.uglySide.call(
          'ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTracker6offsetEv',
      )

    @overload(int)
    def alignedAdvance(self, advanceAmount: int) -> int:
      """
      Calls Qt's 'quint32
      QSSGMesh::MeshInternal::MeshOffsetTracker::alignedAdvance(int
      advanceAmount)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshoffsettracker.html

      Parameters
      ----------

      advanceAmount : int
        Passed on as it is.
      """
      #  quint32
      #      QSSGMesh::MeshInternal::MeshOffsetTracker::alignedAdvance(int
      #      advanceAmount)
      return self.uglySide.call(
          'ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTracker14alignedAdva'
          'nceEi',
          advanceAmount,
      )

    @overload(int)
    def advance(self, advanceAmount: int) -> None:
      """
      Calls Qt's 'void QSSGMesh::MeshInternal::MeshOffsetTracker::advance(int
      advanceAmount)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-meshoffsettracker.html

      Parameters
      ----------

      advanceAmount : int
        Passed on as it is.
      """
      #  void QSSGMesh::MeshInternal::MeshOffsetTracker::advance(int
      #      advanceAmount)
      self.uglySide.call(
          'ritual_ZN8QSSGMesh12MeshInternal17MeshOffsetTracker7advanceEi',
          advanceAmount,
      )

  class MultiMeshInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::MeshInternal::MultiMeshInfo: a plain
    Python object standing in front of one C++
    QSSGMesh::MeshInternal::MultiMeshInfo.

    C++ hands a QSSGMesh::MeshInternal::MultiMeshInfo around as a copy, so
    every C++ QSSGMesh::MeshInternal::MultiMeshInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGMesh::MeshInternal::MultiMeshInfo that has a
    ritual and that Python can call so far, 2 names in all: 'isValid',
    'withDefaults'. It can be made from Python, in 2 ways; see '__init__'.
    The data members of Qt's QSSGMesh::MeshInternal::MultiMeshInfo that
    Python can read are attributes, 2 in all: 'fileId', 'fileVersion'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::MeshInternal::MultiMeshInfo::~MultiMeshInfo()': the
      destructor: Python removes its C++
      QSSGMesh::MeshInternal::MultiMeshInfo by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGMesh::MeshInternal::MultiMeshInfo is created at the first
      use, not by 'QSSGMesh::MeshInternal::MultiMeshInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::MeshInternal::MultiMeshInfo back gives a
      copy the ritual made for Python, in a new cute
      QSSGMesh::MeshInternal::MultiMeshInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def withDefaults() -> MeshInternal.MultiMeshInfo:
      """
      Calls Qt's 'MultiMeshInfo
      QSSGMesh::MeshInternal::MultiMeshInfo::withDefaults()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-multimeshinfo.html

      Returns
      -------

      MeshInternal.MultiMeshInfo
        A new cute QSSGMesh::MeshInternal::MultiMeshInfo around the copy Qt
        gave back. Python owns it.
      """
      #  MultiMeshInfo QSSGMesh::MeshInternal::MultiMeshInfo::withDefaults()
      address = Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfo12withDefaultsEv',
      )
      return MeshInternal.MultiMeshInfo._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::MeshInternal::MultiMeshInfo'

    #  Qt's '~QSSGMesh::MeshInternal::MultiMeshInfo()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGMesh::MeshInternal::MultiMeshInfo behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::MeshInternal::MultiMeshInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    fileId = Field()
    fileVersion = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileId.GET
    def _getFileId(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::MultiMeshInfo::fileId'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::MultiMeshInfo::fileId
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal13MultiMeshInfo6fileId',
      )

    @fileVersion.GET
    def _getFileVersion(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::MultiMeshInfo::fileVersion'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::MultiMeshInfo::fileVersion
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal13MultiMeshInfo11fileVersion',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QSSGMesh::MeshInternal::MultiMeshInfo::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-multimeshinfo.html#isValid
      """
      #  bool QSSGMesh::MeshInternal::MultiMeshInfo::isValid() const
      return self.uglySide.call(
          'ritual_ZNK8QSSGMesh12MeshInternal13MultiMeshInfo7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @fileId.SET
    def _setFileId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::MultiMeshInfo::fileId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fileId', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::MultiMeshInfo::fileId
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal13MultiMeshInfo6fileId', value,
      )

    @fileVersion.SET
    def _setFileVersion(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::MultiMeshInfo::fileVersion'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fileVersion', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::MultiMeshInfo::fileVersion
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal13MultiMeshInfo11fileVersion',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MultiMeshInfo:
      """
      Gives a new QSSGMesh::MeshInternal::MultiMeshInfo made by Qt's copy
      constructor: a C++ QSSGMesh::MeshInternal::MultiMeshInfo of its own,
      which Python owns, holding what this one holds.
      """
      return MeshInternal.MultiMeshInfo(self)

    def __deepcopy__(self, memo: dict) -> MultiMeshInfo:
      """As '__copy__': C++ copies a QSSGMesh::MeshInternal::MultiMeshInfo whole."""
      return MeshInternal.MultiMeshInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::MultiMeshInfo::MultiMeshInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-multimeshinfo.html
      """
      #  QSSGMesh::MeshInternal::MultiMeshInfo::MultiMeshInfo()
      self._noteCreation(
          MeshInternal.MultiMeshInfo, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: MeshInternal.MultiMeshInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::MultiMeshInfo::MultiMeshInfo(const
      QSSGMesh::MeshInternal::MultiMeshInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-multimeshinfo.html

      Parameters
      ----------

      other : MeshInternal.MultiMeshInfo
        Passed on as a value: Qt reads the C++
        QSSGMesh::MeshInternal::MultiMeshInfo, which stays Python's own.
      """
      #  QSSGMesh::MeshInternal::MultiMeshInfo::MultiMeshInfo(const
      #      QSSGMesh::MeshInternal::MultiMeshInfo &other)
      self._noteCreation(
          MeshInternal.MultiMeshInfo, lambda: Rituals.callFrom(
              'QtQuick3DUtils',
              'ritual_ZN8QSSGMesh12MeshInternal13MultiMeshInfoC1ERKS1_',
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

  class Subset(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMesh::MeshInternal::Subset: a plain Python
    object standing in front of one C++ QSSGMesh::MeshInternal::Subset.

    C++ hands a QSSGMesh::MeshInternal::Subset around as a copy, so every C++
    QSSGMesh::MeshInternal::Subset behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSSGMesh::MeshInternal::Subset that has a ritual
    and that Python can call so far, 1 name in all: 'toMeshSubset'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMesh::MeshInternal::Subset that Python can read are attributes, 7 in
    all: 'rawNameUtf16', 'nameLength', 'bounds', 'offset', 'count',
    'lightmapSizeHint', 'lodCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMesh::MeshInternal::Subset::~Subset()': the destructor:
      Python removes its C++ QSSGMesh::MeshInternal::Subset by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGMesh::MeshInternal::Subset is created at the first use, not
      by 'QSSGMesh::MeshInternal::Subset(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMesh::MeshInternal::Subset back gives a copy
      the ritual made for Python, in a new cute
      QSSGMesh::MeshInternal::Subset.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMesh::MeshInternal::Subset'

    #  Qt's '~QSSGMesh::MeshInternal::Subset()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGMesh::MeshInternal::Subset behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QSSGMesh12MeshInternal6SubsetD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMesh::MeshInternal::Subset, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    rawNameUtf16 = Field()
    nameLength = Field()
    bounds = Field()
    offset = Field()
    count = Field()
    lightmapSizeHint = Field()
    lodCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rawNameUtf16.GET
    def _getRawNameUtf16(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGMesh::MeshInternal::Subset::rawNameUtf16' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGMesh::MeshInternal::Subset. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QSSGMesh::MeshInternal::Subset::rawNameUtf16
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset12rawNameUtf16',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @nameLength.GET
    def _getNameLength(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::nameLength'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::Subset::nameLength
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset10nameLength',
      )

    @bounds.GET
    def _getBounds(self) -> QSSGMesh.Mesh.SubsetBounds:
      """
      Reads Qt's data member 'QSSGMesh::Mesh::SubsetBounds
      QSSGMesh::MeshInternal::Subset::bounds' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGMesh::MeshInternal::Subset. It keeps this object alive while it is
      held.
      """
      #  reads the data member Mesh::SubsetBounds
      #      QSSGMesh::MeshInternal::Subset::bounds
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset6bounds',
      )
      return QSSGMesh.Mesh.SubsetBounds._cuteInside(address, self)

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::offset'.
      """
      #  reads the data member quint32 QSSGMesh::MeshInternal::Subset::offset
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset6offset',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGMesh::MeshInternal::Subset::count'.
      """
      #  reads the data member quint32 QSSGMesh::MeshInternal::Subset::count
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset5count',
      )

    @lightmapSizeHint.GET
    def _getLightmapSizeHint(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGMesh::MeshInternal::Subset::lightmapSizeHint' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGMesh::MeshInternal::Subset. It keeps this object alive
      while it is held.
      """
      #  reads the data member QSize
      #      QSSGMesh::MeshInternal::Subset::lightmapSizeHint
      address = self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset16lightmapSizeHint',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @lodCount.GET
    def _getLodCount(self) -> int:
      """
      Reads Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::lodCount'.
      """
      #  reads the data member quint32
      #      QSSGMesh::MeshInternal::Subset::lodCount
      return self.uglySide.call(
          'ritual_get_8QSSGMesh12MeshInternal6Subset8lodCount',
      )

    def toMeshSubset(self) -> QSSGMesh.Mesh.Subset:
      """
      Calls Qt's 'Mesh::Subset QSSGMesh::MeshInternal::Subset::toMeshSubset()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-subset.html#toMeshSubset

      Returns
      -------

      QSSGMesh.Mesh.Subset
        A new cute QSSGMesh::Mesh::Subset around the copy Qt gave back.
        Python owns it.
      """
      #  Mesh::Subset QSSGMesh::MeshInternal::Subset::toMeshSubset() const
      address = self.uglySide.call(
          'ritual_ZNK8QSSGMesh12MeshInternal6Subset12toMeshSubsetEv',
      )
      return QSSGMesh.Mesh.Subset._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rawNameUtf16.SET
    def _setRawNameUtf16(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGMesh::MeshInternal::Subset::rawNameUtf16'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('rawNameUtf16', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGMesh::MeshInternal::Subset::rawNameUtf16
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset12rawNameUtf16',
          self._valueOf(value),
      )

    @nameLength.SET
    def _setNameLength(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::nameLength'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nameLength', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::Subset::nameLength
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset10nameLength', value,
      )

    @bounds.SET
    def _setBounds(self, value: QSSGMesh.Mesh.SubsetBounds) -> None:
      """
      Writes Qt's data member 'QSSGMesh::Mesh::SubsetBounds
      QSSGMesh::MeshInternal::Subset::bounds'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSSGMesh.Mesh.SubsetBounds):
        raise TypeException('bounds', value, QSSGMesh.Mesh.SubsetBounds)
      #  writes the data member Mesh::SubsetBounds
      #      QSSGMesh::MeshInternal::Subset::bounds
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset6bounds',
          self._valueOf(value),
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::offset'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::Subset::offset
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset6offset', value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::count'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member quint32 QSSGMesh::MeshInternal::Subset::count
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset5count', value,
      )

    @lightmapSizeHint.SET
    def _setLightmapSizeHint(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGMesh::MeshInternal::Subset::lightmapSizeHint'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('lightmapSizeHint', value, QSize)
      #  writes the data member QSize
      #      QSSGMesh::MeshInternal::Subset::lightmapSizeHint
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset16lightmapSizeHint',
          self._valueOf(value),
      )

    @lodCount.SET
    def _setLodCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QSSGMesh::MeshInternal::Subset::lodCount'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lodCount', value, int)
      #  writes the data member quint32
      #      QSSGMesh::MeshInternal::Subset::lodCount
      self.uglySide.call(
          'ritual_set_8QSSGMesh12MeshInternal6Subset8lodCount', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Subset:
      """
      Gives a new QSSGMesh::MeshInternal::Subset made by Qt's copy
      constructor: a C++ QSSGMesh::MeshInternal::Subset of its own, which
      Python owns, holding what this one holds.
      """
      return MeshInternal.Subset(self)

    def __deepcopy__(self, memo: dict) -> Subset:
      """As '__copy__': C++ copies a QSSGMesh::MeshInternal::Subset whole."""
      return MeshInternal.Subset(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::Subset::Subset()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-subset.html#Subset
      """
      #  QSSGMesh::MeshInternal::Subset::Subset()
      self._noteCreation(MeshInternal.Subset, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN8QSSGMesh12MeshInternal6SubsetC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: MeshInternal.Subset) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMesh::MeshInternal::Subset::Subset(const
      QSSGMesh::MeshInternal::Subset &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmesh-meshinternal-subset.html#Subset

      Parameters
      ----------

      other : MeshInternal.Subset
        Passed on as a value: Qt reads the C++
        QSSGMesh::MeshInternal::Subset, which stays Python's own.
      """
      #  QSSGMesh::MeshInternal::Subset::Subset(const
      #      QSSGMesh::MeshInternal::Subset &other)
      self._noteCreation(MeshInternal.Subset, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN8QSSGMesh12MeshInternal6SubsetC1ERKS1_',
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
  @overload(QIODevice)
  @overload(NoneType)
  def readFileHeader(device: Optional[QIODevice]) -> MultiMeshInfo:
    """
    Calls Qt's 'MultiMeshInfo
    QSSGMesh::MeshInternal::readFileHeader(QIODevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#readFileHeader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    MultiMeshInfo
      A new cute QSSGMesh::MeshInternal::MultiMeshInfo around the copy Qt
      gave back. Python owns it.
    """
    #  MultiMeshInfo QSSGMesh::MeshInternal::readFileHeader(QIODevice
    #      *device)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal14readFileHeaderEP9QIODevice',
        CuteMixin._addressOf(device),
    )
    return QSSGMesh.MeshInternal.MultiMeshInfo._cuteOwning(address)

  @staticmethod
  @overload(QIODevice, MultiMeshInfo)
  @overload(NoneType, MultiMeshInfo)
  def writeFileHeader(
      device: Optional[QIODevice],
      meshFileInfo: MultiMeshInfo,
  ) -> None:
    """
    Calls Qt's 'void QSSGMesh::MeshInternal::writeFileHeader(QIODevice
    *device, const MultiMeshInfo &meshFileInfo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#writeFileHeader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    meshFileInfo : MultiMeshInfo
      Passed on as a value: Qt reads the C++
      QSSGMesh::MeshInternal::MultiMeshInfo, which stays Python's own.
    """
    #  void QSSGMesh::MeshInternal::writeFileHeader(QIODevice *device, const
    #      MultiMeshInfo &meshFileInfo)
    Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal15writeFileHeaderEP9QIODeviceRKNS0'
        '_13MultiMeshInfoE',
        CuteMixin._addressOf(device), CuteMixin._valueOf(meshFileInfo),
    )

  @staticmethod
  @overload(QIODevice, int, WAIT['QSSGMesh.Mesh'], MeshDataHeader)
  @overload(QIODevice, int, WAIT['QSSGMesh.Mesh'], NoneType)
  @overload(QIODevice, int, NoneType, MeshDataHeader)
  @overload(QIODevice, int, NoneType, NoneType)
  @overload(NoneType, int, WAIT['QSSGMesh.Mesh'], MeshDataHeader)
  @overload(NoneType, int, WAIT['QSSGMesh.Mesh'], NoneType)
  @overload(NoneType, int, NoneType, MeshDataHeader)
  @overload(NoneType, int, NoneType, NoneType)
  def readMeshData(
      device: Optional[QIODevice],
      offset: int,
      mesh: Optional[QSSGMesh.Mesh],
      header: Optional[MeshDataHeader],
  ) -> int:
    """
    Calls Qt's 'quint64 QSSGMesh::MeshInternal::readMeshData(QIODevice
    *device, quint64 offset, Mesh *mesh, MeshDataHeader *header)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#readMeshData

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    mesh : Optional[QSSGMesh.Mesh]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    header : Optional[MeshDataHeader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  quint64 QSSGMesh::MeshInternal::readMeshData(QIODevice *device,
    #      quint64 offset, Mesh *mesh, MeshDataHeader *header)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal12readMeshDataEP9QIODeviceyPNS_4Me'
        'shEPNS0_14MeshDataHeaderE',
        CuteMixin._addressOf(device), offset, CuteMixin._addressOf(mesh),
        CuteMixin._addressOf(header),
    )

  @staticmethod
  @overload(QIODevice, MeshDataHeader)
  @overload(NoneType, MeshDataHeader)
  def writeMeshHeader(
      device: Optional[QIODevice],
      header: MeshDataHeader,
  ) -> None:
    """
    Calls Qt's 'void QSSGMesh::MeshInternal::writeMeshHeader(QIODevice
    *device, const MeshDataHeader &header)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#writeMeshHeader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    header : MeshDataHeader
      Passed on as a value: Qt reads the C++
      QSSGMesh::MeshInternal::MeshDataHeader, which stays Python's own.
    """
    #  void QSSGMesh::MeshInternal::writeMeshHeader(QIODevice *device, const
    #      MeshDataHeader &header)
    Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal15writeMeshHeaderEP9QIODeviceRKNS0'
        '_14MeshDataHeaderE',
        CuteMixin._addressOf(device), CuteMixin._valueOf(header),
    )

  @staticmethod
  @overload(QIODevice, WAIT['QSSGMesh.Mesh'])
  @overload(NoneType, WAIT['QSSGMesh.Mesh'])
  def writeMeshData(device: Optional[QIODevice], mesh: QSSGMesh.Mesh) -> int:
    """
    Calls Qt's 'quint64 QSSGMesh::MeshInternal::writeMeshData(QIODevice
    *device, const Mesh &mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#writeMeshData

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mesh : QSSGMesh.Mesh
      Passed on as a value: Qt reads the C++ QSSGMesh::Mesh, which stays
      Python's own.
    """
    #  quint64 QSSGMesh::MeshInternal::writeMeshData(QIODevice *device, const
    #      Mesh &mesh)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal13writeMeshDataEP9QIODeviceRKNS_4M'
        'eshE',
        CuteMixin._addressOf(device), CuteMixin._valueOf(mesh),
    )

  @staticmethod
  @overload(QSSGRenderComponentType)
  def byteSizeForComponentType(
      componentType: QSSGRenderComponentType,
  ) -> int:
    """
    Calls Qt's 'quint32
    QSSGMesh::MeshInternal::byteSizeForComponentType(Mesh::ComponentType
    componentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html

    Parameters
    ----------

    componentType : QSSGRenderComponentType
      Passed on as its number.
    """
    #  quint32 QSSGMesh::MeshInternal::byteSizeForComponentType(Mesh::
    #      ComponentType componentType)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal24byteSizeForComponentTypeE23QSSGR'
        'enderComponentType',
        componentType.value,
    )

  @staticmethod
  def getPositionAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getPositionAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getPositionAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getPositionAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal19getPositionAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getNormalAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getNormalAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getNormalAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getNormalAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal17getNormalAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getUV0AttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getUV0AttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getUV0AttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getUV0AttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal14getUV0AttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getUV1AttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getUV1AttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getUV1AttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getUV1AttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal14getUV1AttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getLightmapUVAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getLightmapUVAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getLightmapUVAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getLightmapUVAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal21getLightmapUVAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getTexTanAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getTexTanAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getTexTanAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getTexTanAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal17getTexTanAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getTexBinormalAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGMesh::MeshInternal::getTexBinormalAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getTexBinormalAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getTexBinormalAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal22getTexBinormalAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getColorAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getColorAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getColorAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getColorAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal16getColorAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getJointAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getJointAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getJointAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getJointAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal16getJointAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def getWeightAttrName() -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGMesh::MeshInternal::getWeightAttrName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#getWeightAttrName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGMesh::MeshInternal::getWeightAttrName()
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal17getWeightAttrNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(
      QSSGMesh.Mesh.VertexBufferEntry, QByteArray, int, QByteArray,
      QSSGRenderComponentType, int, int,
  )
  def calculateSubsetBounds(
      entry: QSSGMesh.Mesh.VertexBufferEntry,
      vertexBufferData: QByteArray,
      vertexBufferStride: int,
      indexBufferData: QByteArray,
      indexComponentType: QSSGRenderComponentType,
      subsetCount: int,
      subsetOffset: int,
  ) -> QSSGBounds3:
    """
    Calls Qt's 'QSSGBounds3
    QSSGMesh::MeshInternal::calculateSubsetBounds(const
    Mesh::VertexBufferEntry &entry, const QByteArray &vertexBufferData,
    quint32 vertexBufferStride, const QByteArray &indexBufferData,
    Mesh::ComponentType indexComponentType, quint32 subsetCount, quint32
    subsetOffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#calculateSubsetBounds

    Parameters
    ----------

    entry : QSSGMesh.Mesh.VertexBufferEntry
      Passed on as a value: Qt reads the C++
      QSSGMesh::Mesh::VertexBufferEntry, which stays Python's own.

    vertexBufferData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    vertexBufferStride : int
      Passed on as it is.

    indexBufferData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    indexComponentType : QSSGRenderComponentType
      Passed on as its number.

    subsetCount : int
      Passed on as it is.

    subsetOffset : int
      Passed on as it is.

    Returns
    -------

    QSSGBounds3
      A new cute QSSGBounds3 around the copy Qt gave back. Python owns it.
    """
    #  QSSGBounds3 QSSGMesh::MeshInternal::calculateSubsetBounds(const
    #      Mesh::VertexBufferEntry &entry, const QByteArray
    #      &vertexBufferData, quint32 vertexBufferStride, const QByteArray
    #      &indexBufferData, Mesh::ComponentType indexComponentType, quint32
    #      subsetCount, quint32 subsetOffset)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN8QSSGMesh12MeshInternal21calculateSubsetBoundsERKNS_4Mesh'
        '17VertexBufferEntryERK10QByteArrayjS7_23QSSGRenderComponentTypejj',
        CuteMixin._valueOf(entry), CuteMixin._valueOf(vertexBufferData),
        vertexBufferStride, CuteMixin._valueOf(indexBufferData),
        indexComponentType.value, subsetCount, subsetOffset,
    )
    from . import QSSGBounds3
    return QSSGBounds3._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMesh::MeshInternal'

  #  Qt's '~QSSGMesh::MeshInternal()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGMesh::MeshInternal behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QSSGMesh12MeshInternalD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MeshInternal:
    """
    Gives a new QSSGMesh::MeshInternal made by Qt's copy constructor: a C++
    QSSGMesh::MeshInternal of its own, which Python owns, holding what this
    one holds.
    """
    return MeshInternal(self)

  def __deepcopy__(self, memo: dict) -> MeshInternal:
    """As '__copy__': C++ copies a QSSGMesh::MeshInternal whole."""
    return MeshInternal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGMesh::MeshInternal::MeshInternal()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#MeshInternal
    """
    #  QSSGMesh::MeshInternal::MeshInternal()
    self._noteCreation(MeshInternal, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh12MeshInternalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MeshInternal) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMesh::MeshInternal::MeshInternal(const QSSGMesh::MeshInternal
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmesh-meshinternal.html#MeshInternal

    Parameters
    ----------

    other : MeshInternal
      Passed on as a value: Qt reads the C++ QSSGMesh::MeshInternal, which
      stays Python's own.
    """
    #  QSSGMesh::MeshInternal::MeshInternal(const QSSGMesh::MeshInternal
    #      &other)
    self._noteCreation(MeshInternal, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN8QSSGMesh12MeshInternalC1ERKS0_',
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
