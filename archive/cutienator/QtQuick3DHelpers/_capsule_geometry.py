"""
CapsuleGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/capsulegeometry_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CapsuleGeometry to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtQuick3D import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DObject = WAIT['QQuick3DObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CapsuleGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CapsuleGeometry: a plain Python object standing in
  front of one C++ CapsuleGeometry.

  What exists
  -----------

  Every function of Qt's CapsuleGeometry that has a ritual and that Python
  can call so far, 36 names in all: 'metaObject', 'tr', 'enableNormals',
  'setEnableNormals', 'enableUV', 'setEnableUV', 'longitudes',
  'setLongitudes', 'latitudes', 'setLatitudes', 'rings', 'setRings',
  'height', 'setHeight', 'diameter', 'setDiameter', 'uvProfile',
  'setUVProfile', 'asynchronous', 'setAsynchronous', 'status',
  'doUpdateGeometry', 'requestFinished', 'enableNormalsChanged',
  'enableUVChanged', 'longitudesChanged', 'latitudesChanged', 'ringsChanged',
  'heightChanged', 'diameterChanged', 'uvProfileChanged',
  'asynchronousChanged', 'statusChanged', 'scheduleGeometryUpdate',
  'updateGeometry', 'generateCapsuleGeometry'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's CapsuleGeometry that Python
  can read are attributes, 12 in all: 'm_enableNormals', 'm_enableUV',
  'm_longitudes', 'm_latitudes', 'm_rings', 'm_height', 'm_diameter',
  'm_uvProfile', 'm_asynchronous', 'm_status', 'm_geometryUpdateRequested',
  'm_pendingAsyncUpdate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *CapsuleGeometry::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int CapsuleGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'CapsuleGeometry::~CapsuleGeometry()': the destructor: Python never
    removes a C++ CapsuleGeometry.
  - Qt's 'void
    CapsuleGeometry::generateCapsuleGeometryAsync(QPromise<CapsuleGeometry::
    GeometryData> &promise, bool enableNormals, bool enableUV, int
    longitudes, int latitudes, int rings, float height, float diameter,
    UVProfile uvProfile)': names 'QPromise<CapsuleGeometry::GeometryData>',
    which has no cute class yet.

  What has no ritual
  ------------------

  3 of the 44 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ CapsuleGeometry is created at the first use, not by
    'CapsuleGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ CapsuleGeometry.
  - Qt tells when it has removed the C++ CapsuleGeometry. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's CapsuleGeometry that has no cute function yet,
    'generateCapsuleGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside CapsuleGeometry, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'CapsuleGeometry::Status' of Qt, with the 4 names Qt gives in
    it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  class UVProfile(CuteNum):
    """
    The enum 'CapsuleGeometry::UVProfile' of Qt, with the 3 names Qt gives in
    it.
    """

    Fixed = Kee[int](0)
    Aspect = Kee[int](1)
    Uniform = Kee[int](2)

  #  The classes Qt writes inside CapsuleGeometry, each a class in here as in
  #  C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's CapsuleGeometry::GeometryData: a plain Python
    object standing in front of one C++ CapsuleGeometry::GeometryData.

    C++ hands a CapsuleGeometry::GeometryData around as a copy, so every C++
    CapsuleGeometry::GeometryData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's CapsuleGeometry::GeometryData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    CapsuleGeometry::GeometryData that Python can read are attributes, 9 in
    all: 'vertexData', 'indexData', 'boundsMin', 'boundsMax', 'stride',
    'strideNormal', 'strideUV', 'enableNormals', 'enableUV'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'CapsuleGeometry::GeometryData::~GeometryData()': the destructor:
      Python removes its C++ CapsuleGeometry::GeometryData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ CapsuleGeometry::GeometryData is created at the first use, not
      by 'CapsuleGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a CapsuleGeometry::GeometryData back gives a copy the
      ritual made for Python, in a new cute CapsuleGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'CapsuleGeometry::GeometryData'

    #  Qt's '~CapsuleGeometry::GeometryData()'. Naming it makes this a value
    #  class: Python owns every C++ CapsuleGeometry::GeometryData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15CapsuleGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's CapsuleGeometry::GeometryData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    vertexData = Field()
    indexData = Field()
    boundsMin = Field()
    boundsMax = Field()
    stride = Field()
    strideNormal = Field()
    strideUV = Field()
    enableNormals = Field()
    enableUV = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vertexData.GET
    def _getVertexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      CapsuleGeometry::GeometryData::vertexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CapsuleGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      CapsuleGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      CapsuleGeometry::GeometryData::indexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CapsuleGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      CapsuleGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      CapsuleGeometry::GeometryData::boundsMin' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CapsuleGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      CapsuleGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      CapsuleGeometry::GeometryData::boundsMax' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CapsuleGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      CapsuleGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData9boundsMax',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @stride.GET
    def _getStride(self) -> int:
      """
      Reads Qt's data member 'uint32_t
      CapsuleGeometry::GeometryData::stride'.
      """
      #  reads the data member uint32_t CapsuleGeometry::GeometryData::stride
      return self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData6stride',
      )

    @strideNormal.GET
    def _getStrideNormal(self) -> int:
      """
      Reads Qt's data member 'uint32_t
      CapsuleGeometry::GeometryData::strideNormal'.
      """
      #  reads the data member uint32_t
      #      CapsuleGeometry::GeometryData::strideNormal
      return self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData12strideNormal',
      )

    @strideUV.GET
    def _getStrideUV(self) -> int:
      """
      Reads Qt's data member 'uint32_t
      CapsuleGeometry::GeometryData::strideUV'.
      """
      #  reads the data member uint32_t
      #      CapsuleGeometry::GeometryData::strideUV
      return self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData8strideUV',
      )

    @enableNormals.GET
    def _getEnableNormals(self) -> bool:
      """
      Reads Qt's data member 'bool
      CapsuleGeometry::GeometryData::enableNormals'.
      """
      #  reads the data member bool
      #      CapsuleGeometry::GeometryData::enableNormals
      return self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData13enableNormals',
      )

    @enableUV.GET
    def _getEnableUV(self) -> bool:
      """
      Reads Qt's data member 'bool CapsuleGeometry::GeometryData::enableUV'.
      """
      #  reads the data member bool CapsuleGeometry::GeometryData::enableUV
      return self.uglySide.call(
          'ritual_get_15CapsuleGeometry12GeometryData8enableUV',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vertexData.SET
    def _setVertexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      CapsuleGeometry::GeometryData::vertexData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      CapsuleGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      CapsuleGeometry::GeometryData::indexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      CapsuleGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      CapsuleGeometry::GeometryData::boundsMin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      CapsuleGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      CapsuleGeometry::GeometryData::boundsMax'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      CapsuleGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData9boundsMax',
          self._valueOf(value),
      )

    @stride.SET
    def _setStride(self, value: int) -> None:
      """
      Writes Qt's data member 'uint32_t
      CapsuleGeometry::GeometryData::stride'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stride', value, int)
      #  writes the data member uint32_t
      #      CapsuleGeometry::GeometryData::stride
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData6stride', value,
      )

    @strideNormal.SET
    def _setStrideNormal(self, value: int) -> None:
      """
      Writes Qt's data member 'uint32_t
      CapsuleGeometry::GeometryData::strideNormal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('strideNormal', value, int)
      #  writes the data member uint32_t
      #      CapsuleGeometry::GeometryData::strideNormal
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData12strideNormal', value,
      )

    @strideUV.SET
    def _setStrideUV(self, value: int) -> None:
      """
      Writes Qt's data member 'uint32_t
      CapsuleGeometry::GeometryData::strideUV'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('strideUV', value, int)
      #  writes the data member uint32_t
      #      CapsuleGeometry::GeometryData::strideUV
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData8strideUV', value,
      )

    @enableNormals.SET
    def _setEnableNormals(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      CapsuleGeometry::GeometryData::enableNormals'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('enableNormals', value, bool)
      #  writes the data member bool
      #      CapsuleGeometry::GeometryData::enableNormals
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData13enableNormals', value,
      )

    @enableUV.SET
    def _setEnableUV(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool CapsuleGeometry::GeometryData::enableUV'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('enableUV', value, bool)
      #  writes the data member bool CapsuleGeometry::GeometryData::enableUV
      self.uglySide.call(
          'ritual_set_15CapsuleGeometry12GeometryData8enableUV', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GeometryData:
      """
      Gives a new CapsuleGeometry::GeometryData made by Qt's copy
      constructor: a C++ CapsuleGeometry::GeometryData of its own, which
      Python owns, holding what this one holds.
      """
      return CapsuleGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a CapsuleGeometry::GeometryData whole."""
      return CapsuleGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'CapsuleGeometry::GeometryData::GeometryData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/capsulegeometry-geometrydata.html#GeometryData
      """
      #  CapsuleGeometry::GeometryData::GeometryData()
      self._noteCreation(
          CapsuleGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN15CapsuleGeometry12GeometryDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: CapsuleGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'CapsuleGeometry::GeometryData::GeometryData(const
      CapsuleGeometry::GeometryData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/capsulegeometry-geometrydata.html#GeometryData

      Parameters
      ----------

      other : CapsuleGeometry.GeometryData
        Passed on as a value: Qt reads the C++ CapsuleGeometry::GeometryData,
        which stays Python's own.
      """
      #  CapsuleGeometry::GeometryData::GeometryData(const
      #      CapsuleGeometry::GeometryData &other)
      self._noteCreation(
          CapsuleGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN15CapsuleGeometry12GeometryDataC1ERKS0_',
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
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString CapsuleGeometry::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString CapsuleGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN15CapsuleGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(bool, bool, int, int, int, float, float, UVProfile)
  def generateCapsuleGeometry(
      enableNormals: bool,
      enableUV: bool,
      longitudes: int,
      latitudes: int,
      rings: int,
      height: float,
      diameter: float,
      uvProfile: UVProfile,
  ) -> GeometryData:
    """
    Calls Qt's 'CapsuleGeometry::GeometryData
    CapsuleGeometry::generateCapsuleGeometry(bool enableNormals, bool
    enableUV, int longitudes, int latitudes, int rings, float height, float
    diameter, UVProfile uvProfile)'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#generateCapsuleGeometry

    Parameters
    ----------

    enableNormals : bool
      Passed on as it is.

    enableUV : bool
      Passed on as it is.

    longitudes : int
      Passed on as it is.

    latitudes : int
      Passed on as it is.

    rings : int
      Passed on as it is.

    height : float
      Passed on as it is.

    diameter : float
      Passed on as it is.

    uvProfile : UVProfile
      Passed on as its number.

    Returns
    -------

    GeometryData
      A new cute CapsuleGeometry::GeometryData around the copy Qt gave back.
      Python owns it.
    """
    #  CapsuleGeometry::GeometryData
    #      CapsuleGeometry::generateCapsuleGeometry(bool enableNormals, bool
    #      enableUV, int longitudes, int latitudes, int rings, float height,
    #      float diameter, UVProfile uvProfile)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN15CapsuleGeometry23generateCapsuleGeometryEbbiiiffNS_9UVP'
        'rofileE',
        enableNormals, enableUV, longitudes, latitudes, rings, height,
        diameter, uvProfile.value,
    )
    return CapsuleGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CapsuleGeometry'
  #  The signals Qt declares in CapsuleGeometry, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'enableNormalsChanged', 'enableUVChanged', 'longitudesChanged',
      'latitudesChanged', 'ringsChanged', 'heightChanged', 'diameterChanged',
      'uvProfileChanged', 'asynchronousChanged', 'statusChanged',
  )

  #  A C++ CapsuleGeometry Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_CapsuleGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CapsuleGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_enableNormals = Field()
  m_enableUV = Field()
  m_longitudes = Field()
  m_latitudes = Field()
  m_rings = Field()
  m_height = Field()
  m_diameter = Field()
  m_uvProfile = Field()
  m_asynchronous = Field()
  m_status = Field()
  m_geometryUpdateRequested = Field()
  m_pendingAsyncUpdate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enableNormals.GET
  def _getM_enableNormals(self) -> bool:
    """
    Reads Qt's data member 'bool CapsuleGeometry::m_enableNormals'.
    """
    #  reads the data member bool CapsuleGeometry::m_enableNormals
    return self.uglySide.call(
        'ritual_get_15CapsuleGeometry15m_enableNormals',
    )

  @m_enableUV.GET
  def _getM_enableUV(self) -> bool:
    """
    Reads Qt's data member 'bool CapsuleGeometry::m_enableUV'.
    """
    #  reads the data member bool CapsuleGeometry::m_enableUV
    return self.uglySide.call('ritual_get_15CapsuleGeometry10m_enableUV')

  @m_longitudes.GET
  def _getM_longitudes(self) -> int:
    """
    Reads Qt's data member 'int CapsuleGeometry::m_longitudes'.
    """
    #  reads the data member int CapsuleGeometry::m_longitudes
    return self.uglySide.call('ritual_get_15CapsuleGeometry12m_longitudes')

  @m_latitudes.GET
  def _getM_latitudes(self) -> int:
    """
    Reads Qt's data member 'int CapsuleGeometry::m_latitudes'.
    """
    #  reads the data member int CapsuleGeometry::m_latitudes
    return self.uglySide.call('ritual_get_15CapsuleGeometry11m_latitudes')

  @m_rings.GET
  def _getM_rings(self) -> int:
    """
    Reads Qt's data member 'int CapsuleGeometry::m_rings'.
    """
    #  reads the data member int CapsuleGeometry::m_rings
    return self.uglySide.call('ritual_get_15CapsuleGeometry7m_rings')

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'float CapsuleGeometry::m_height'.
    """
    #  reads the data member float CapsuleGeometry::m_height
    return self.uglySide.call('ritual_get_15CapsuleGeometry8m_height')

  @m_diameter.GET
  def _getM_diameter(self) -> float:
    """
    Reads Qt's data member 'float CapsuleGeometry::m_diameter'.
    """
    #  reads the data member float CapsuleGeometry::m_diameter
    return self.uglySide.call('ritual_get_15CapsuleGeometry10m_diameter')

  @m_uvProfile.GET
  def _getM_uvProfile(self) -> UVProfile:
    """
    Reads Qt's data member 'CapsuleGeometry::UVProfile
    CapsuleGeometry::m_uvProfile'.
    """
    #  reads the data member UVProfile CapsuleGeometry::m_uvProfile
    return CapsuleGeometry.UVProfile(self.uglySide.call(
        'ritual_get_15CapsuleGeometry11m_uvProfile',
    ))

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool CapsuleGeometry::m_asynchronous'.
    """
    #  reads the data member bool CapsuleGeometry::m_asynchronous
    return self.uglySide.call('ritual_get_15CapsuleGeometry14m_asynchronous')

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'CapsuleGeometry::Status
    CapsuleGeometry::m_status'.
    """
    #  reads the data member Status CapsuleGeometry::m_status
    return CapsuleGeometry.Status(self.uglySide.call(
        'ritual_get_15CapsuleGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool CapsuleGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool CapsuleGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_15CapsuleGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool CapsuleGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool CapsuleGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_15CapsuleGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *CapsuleGeometry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *CapsuleGeometry::metaObject() const
    address = self.uglySide.call('ritual_ZNK15CapsuleGeometry10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def enableNormals(self) -> bool:
    """
    Calls Qt's 'bool CapsuleGeometry::enableNormals() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#enableNormals
    """
    #  bool CapsuleGeometry::enableNormals() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry13enableNormalsEv')

  def enableUV(self) -> bool:
    """
    Calls Qt's 'bool CapsuleGeometry::enableUV() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#enableUV
    """
    #  bool CapsuleGeometry::enableUV() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry8enableUVEv')

  def longitudes(self) -> int:
    """
    Calls Qt's 'int CapsuleGeometry::longitudes() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#longitudes
    """
    #  int CapsuleGeometry::longitudes() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry10longitudesEv')

  def latitudes(self) -> int:
    """
    Calls Qt's 'int CapsuleGeometry::latitudes() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#latitudes
    """
    #  int CapsuleGeometry::latitudes() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry9latitudesEv')

  def rings(self) -> int:
    """
    Calls Qt's 'int CapsuleGeometry::rings() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#rings
    """
    #  int CapsuleGeometry::rings() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry5ringsEv')

  def height(self) -> float:
    """
    Calls Qt's 'float CapsuleGeometry::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#height
    """
    #  float CapsuleGeometry::height() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry6heightEv')

  def diameter(self) -> float:
    """
    Calls Qt's 'float CapsuleGeometry::diameter() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#diameter
    """
    #  float CapsuleGeometry::diameter() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry8diameterEv')

  def uvProfile(self) -> UVProfile:
    """
    Calls Qt's 'UVProfile CapsuleGeometry::uvProfile() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#uvProfile

    Returns
    -------

    UVProfile
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'UVProfile(number)' gives.
    """
    #  UVProfile CapsuleGeometry::uvProfile() const
    return CapsuleGeometry.UVProfile(self.uglySide.call(
        'ritual_ZNK15CapsuleGeometry9uvProfileEv',
    ))

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool CapsuleGeometry::asynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#asynchronous
    """
    #  bool CapsuleGeometry::asynchronous() const
    return self.uglySide.call('ritual_ZNK15CapsuleGeometry12asynchronousEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status CapsuleGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status CapsuleGeometry::status() const
    return CapsuleGeometry.Status(self.uglySide.call(
        'ritual_ZNK15CapsuleGeometry6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enableNormals.SET
  def _setM_enableNormals(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CapsuleGeometry::m_enableNormals'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enableNormals', value, bool)
    #  writes the data member bool CapsuleGeometry::m_enableNormals
    self.uglySide.call(
        'ritual_set_15CapsuleGeometry15m_enableNormals', value,
    )

  @m_enableUV.SET
  def _setM_enableUV(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CapsuleGeometry::m_enableUV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enableUV', value, bool)
    #  writes the data member bool CapsuleGeometry::m_enableUV
    self.uglySide.call('ritual_set_15CapsuleGeometry10m_enableUV', value)

  @m_longitudes.SET
  def _setM_longitudes(self, value: int) -> None:
    """
    Writes Qt's data member 'int CapsuleGeometry::m_longitudes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longitudes', value, int)
    #  writes the data member int CapsuleGeometry::m_longitudes
    self.uglySide.call('ritual_set_15CapsuleGeometry12m_longitudes', value)

  @m_latitudes.SET
  def _setM_latitudes(self, value: int) -> None:
    """
    Writes Qt's data member 'int CapsuleGeometry::m_latitudes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_latitudes', value, int)
    #  writes the data member int CapsuleGeometry::m_latitudes
    self.uglySide.call('ritual_set_15CapsuleGeometry11m_latitudes', value)

  @m_rings.SET
  def _setM_rings(self, value: int) -> None:
    """
    Writes Qt's data member 'int CapsuleGeometry::m_rings'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rings', value, int)
    #  writes the data member int CapsuleGeometry::m_rings
    self.uglySide.call('ritual_set_15CapsuleGeometry7m_rings', value)

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'float CapsuleGeometry::m_height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member float CapsuleGeometry::m_height
    self.uglySide.call('ritual_set_15CapsuleGeometry8m_height', value)

  @m_diameter.SET
  def _setM_diameter(self, value: float) -> None:
    """
    Writes Qt's data member 'float CapsuleGeometry::m_diameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_diameter', value, int, float)
    #  writes the data member float CapsuleGeometry::m_diameter
    self.uglySide.call('ritual_set_15CapsuleGeometry10m_diameter', value)

  @m_uvProfile.SET
  def _setM_uvProfile(self, value: UVProfile) -> None:
    """
    Writes Qt's data member 'CapsuleGeometry::UVProfile
    CapsuleGeometry::m_uvProfile'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, CapsuleGeometry.UVProfile):
      raise TypeException('m_uvProfile', value, CapsuleGeometry.UVProfile)
    #  writes the data member UVProfile CapsuleGeometry::m_uvProfile
    self.uglySide.call(
        'ritual_set_15CapsuleGeometry11m_uvProfile', value.value,
    )

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CapsuleGeometry::m_asynchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool CapsuleGeometry::m_asynchronous
    self.uglySide.call('ritual_set_15CapsuleGeometry14m_asynchronous', value)

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'CapsuleGeometry::Status
    CapsuleGeometry::m_status'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, CapsuleGeometry.Status):
      raise TypeException('m_status', value, CapsuleGeometry.Status)
    #  writes the data member Status CapsuleGeometry::m_status
    self.uglySide.call('ritual_set_15CapsuleGeometry8m_status', value.value)

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    CapsuleGeometry::m_geometryUpdateRequested'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool CapsuleGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_15CapsuleGeometry25m_geometryUpdateRequested', value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CapsuleGeometry::m_pendingAsyncUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool CapsuleGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_15CapsuleGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(bool)
  def setEnableNormals(self, enable: bool) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setEnableNormals(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#setEnableNormals

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void CapsuleGeometry::setEnableNormals(bool enable)
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry16setEnableNormalsEb', enable,
    )

  @overload(bool)
  def setEnableUV(self, enable: bool) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setEnableUV(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setEnableUV

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void CapsuleGeometry::setEnableUV(bool enable)
    self.uglySide.call('ritual_ZN15CapsuleGeometry11setEnableUVEb', enable)

  @overload(int)
  def setLongitudes(self, longitudes: int) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setLongitudes(int longitudes)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setLongitudes

    Parameters
    ----------

    longitudes : int
      Passed on as it is.
    """
    #  void CapsuleGeometry::setLongitudes(int longitudes)
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry13setLongitudesEi', longitudes,
    )

  @overload(int)
  def setLatitudes(self, latitudes: int) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setLatitudes(int latitudes)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setLatitudes

    Parameters
    ----------

    latitudes : int
      Passed on as it is.
    """
    #  void CapsuleGeometry::setLatitudes(int latitudes)
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry12setLatitudesEi', latitudes,
    )

  @overload(int)
  def setRings(self, rings: int) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setRings(int rings)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setRings

    Parameters
    ----------

    rings : int
      Passed on as it is.
    """
    #  void CapsuleGeometry::setRings(int rings)
    self.uglySide.call('ritual_ZN15CapsuleGeometry8setRingsEi', rings)

  @overload(float)
  def setHeight(self, height: float) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setHeight(float height)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setHeight

    Parameters
    ----------

    height : float
      Passed on as it is.
    """
    #  void CapsuleGeometry::setHeight(float height)
    self.uglySide.call('ritual_ZN15CapsuleGeometry9setHeightEf', height)

  @overload(float)
  def setDiameter(self, diameter: float) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setDiameter(float diameter)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setDiameter

    Parameters
    ----------

    diameter : float
      Passed on as it is.
    """
    #  void CapsuleGeometry::setDiameter(float diameter)
    self.uglySide.call('ritual_ZN15CapsuleGeometry11setDiameterEf', diameter)

  @overload(UVProfile)
  def setUVProfile(self, newUVProfile: UVProfile) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setUVProfile(UVProfile newUVProfile)'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#setUVProfile

    Parameters
    ----------

    newUVProfile : UVProfile
      Passed on as its number.
    """
    #  void CapsuleGeometry::setUVProfile(UVProfile newUVProfile)
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry12setUVProfileENS_9UVProfileE',
        newUVProfile.value,
    )

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::setAsynchronous(bool newAsynchronous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void CapsuleGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry15setAsynchronousEb', newAsynchronous,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'CapsuleGeometry::CapsuleGeometry(QQuick3DObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#CapsuleGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  CapsuleGeometry::CapsuleGeometry(QQuick3DObject *parent)
    self._noteCreation(CapsuleGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN15CapsuleGeometryC1EP14QQuick3DObject',
        self._addressOf(parent),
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

  def doUpdateGeometry(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::doUpdateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#doUpdateGeometry
    """
    #  void CapsuleGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN15CapsuleGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::requestFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#requestFinished
    """
    #  void CapsuleGeometry::requestFinished()
    self.uglySide.call('ritual_ZN15CapsuleGeometry15requestFinishedEv')

  def enableNormalsChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::enableNormalsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#enableNormalsChanged
    """
    #  void CapsuleGeometry::enableNormalsChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry20enableNormalsChangedEv')

  def enableUVChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::enableUVChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#enableUVChanged
    """
    #  void CapsuleGeometry::enableUVChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry15enableUVChangedEv')

  def longitudesChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::longitudesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#longitudesChanged
    """
    #  void CapsuleGeometry::longitudesChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry17longitudesChangedEv')

  def latitudesChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::latitudesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#latitudesChanged
    """
    #  void CapsuleGeometry::latitudesChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry16latitudesChangedEv')

  def ringsChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::ringsChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#ringsChanged
    """
    #  void CapsuleGeometry::ringsChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry12ringsChangedEv')

  def heightChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::heightChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#heightChanged
    """
    #  void CapsuleGeometry::heightChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry13heightChangedEv')

  def diameterChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::diameterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#diameterChanged
    """
    #  void CapsuleGeometry::diameterChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry15diameterChangedEv')

  def uvProfileChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::uvProfileChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#uvProfileChanged
    """
    #  void CapsuleGeometry::uvProfileChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry16uvProfileChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#asynchronousChanged
    """
    #  void CapsuleGeometry::asynchronousChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry19asynchronousChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::statusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/capsulegeometry.html#statusChanged
    """
    #  void CapsuleGeometry::statusChanged()
    self.uglySide.call('ritual_ZN15CapsuleGeometry13statusChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#scheduleGeometryUpdate
    """
    #  void CapsuleGeometry::scheduleGeometryUpdate()
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry22scheduleGeometryUpdateEv',
    )

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void CapsuleGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/capsulegeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++ CapsuleGeometry::GeometryData,
      which stays Python's own.
    """
    #  void CapsuleGeometry::updateGeometry(const GeometryData &geometryData)
    self.uglySide.call(
        'ritual_ZN15CapsuleGeometry14updateGeometryERKNS_12GeometryDataE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generateCapsuleGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void
    CapsuleGeometry::generateCapsuleGeometryAsync(QPromise<CapsuleGeometry::
    GeometryData> &promise, bool enableNormals, bool enableUV, int
    longitudes, int latitudes, int rings, float height, float diameter,
    UVProfile uvProfile)': names 'QPromise<CapsuleGeometry::GeometryData>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'CapsuleGeometry.generateCapsuleGeometryAsync' has no cute "
        "function yet. Qt's 'void "
        "CapsuleGeometry::generateCapsuleGeometryAsync(QPromise<CapsuleGeome"
        "try::GeometryData> &promise, bool enableNormals, bool enableUV, "
        "int longitudes, int latitudes, int rings, float height, float "
        "diameter, UVProfile uvProfile)': names "
        "'QPromise<CapsuleGeometry::GeometryData>', which has no cute class "
        "yet.")
