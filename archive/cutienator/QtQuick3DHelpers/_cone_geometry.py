"""
ConeGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/conegeometry_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means ConeGeometry to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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


class ConeGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ConeGeometry: a plain Python object standing in front
  of one C++ ConeGeometry.

  What exists
  -----------

  Every function of Qt's ConeGeometry that has a ritual and that Python can
  call so far, 27 names in all: 'metaObject', 'tr', 'topRadius',
  'setTopRadius', 'bottomRadius', 'setBottomRadius', 'length', 'setLength',
  'rings', 'setRings', 'segments', 'setSegments', 'asynchronous',
  'setAsynchronous', 'status', 'doUpdateGeometry', 'requestFinished',
  'topRadiusChanged', 'bottomRadiusChanged', 'lengthChanged', 'ringsChanged',
  'segmentsChanged', 'asynchronousChanged', 'statusChanged',
  'scheduleGeometryUpdate', 'updateGeometry', 'generateConeGeometry'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  ConeGeometry that Python can read are attributes, 9 in all: 'm_topRadius',
  'm_bottomRadius', 'm_length', 'm_rings', 'm_segments', 'm_asynchronous',
  'm_status', 'm_geometryUpdateRequested', 'm_pendingAsyncUpdate'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ConeGeometry::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int ConeGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'ConeGeometry::~ConeGeometry()': the destructor: Python never
    removes a C++ ConeGeometry.
  - Qt's 'void
    ConeGeometry::generateConeGeometryAsync(QPromise<ConeGeometry::
    GeometryData> &promise, float topRadius, float bottomRadius, float
    length, int rings, int segments)': names
    'QPromise<ConeGeometry::GeometryData>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ConeGeometry is created at the first use, not by
    'ConeGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ConeGeometry.
  - Qt tells when it has removed the C++ ConeGeometry. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's ConeGeometry that has no cute function yet,
    'generateConeGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside ConeGeometry, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'ConeGeometry::Status' of Qt, with the 4 names Qt gives in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside ConeGeometry, each a class in here as in
  #  C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's ConeGeometry::GeometryData: a plain Python object
    standing in front of one C++ ConeGeometry::GeometryData.

    C++ hands a ConeGeometry::GeometryData around as a copy, so every C++
    ConeGeometry::GeometryData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's ConeGeometry::GeometryData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    ConeGeometry::GeometryData that Python can read are attributes, 4 in all:
    'vertexData', 'indexData', 'boundsMin', 'boundsMax'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ConeGeometry::GeometryData::~GeometryData()': the destructor:
      Python removes its C++ ConeGeometry::GeometryData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ ConeGeometry::GeometryData is created at the first use, not by
      'ConeGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a ConeGeometry::GeometryData back gives a copy the
      ritual made for Python, in a new cute ConeGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'ConeGeometry::GeometryData'

    #  Qt's '~ConeGeometry::GeometryData()'. Naming it makes this a value
    #  class: Python owns every C++ ConeGeometry::GeometryData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12ConeGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's ConeGeometry::GeometryData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    vertexData = Field()
    indexData = Field()
    boundsMin = Field()
    boundsMax = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vertexData.GET
    def _getVertexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      ConeGeometry::GeometryData::vertexData' in place: what it gives stands
      for the member itself, and a change made through it changes this
      ConeGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      ConeGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_12ConeGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      ConeGeometry::GeometryData::indexData' in place: what it gives stands
      for the member itself, and a change made through it changes this
      ConeGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      ConeGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_12ConeGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      ConeGeometry::GeometryData::boundsMin' in place: what it gives stands
      for the member itself, and a change made through it changes this
      ConeGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      ConeGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_12ConeGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      ConeGeometry::GeometryData::boundsMax' in place: what it gives stands
      for the member itself, and a change made through it changes this
      ConeGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      ConeGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_12ConeGeometry12GeometryData9boundsMax',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vertexData.SET
    def _setVertexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      ConeGeometry::GeometryData::vertexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      ConeGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_12ConeGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      ConeGeometry::GeometryData::indexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      ConeGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_12ConeGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      ConeGeometry::GeometryData::boundsMin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      ConeGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_12ConeGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      ConeGeometry::GeometryData::boundsMax'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      ConeGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_12ConeGeometry12GeometryData9boundsMax',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GeometryData:
      """
      Gives a new ConeGeometry::GeometryData made by Qt's copy constructor: a
      C++ ConeGeometry::GeometryData of its own, which Python owns, holding
      what this one holds.
      """
      return ConeGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a ConeGeometry::GeometryData whole."""
      return ConeGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'ConeGeometry::GeometryData::GeometryData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/conegeometry-geometrydata.html#GeometryData
      """
      #  ConeGeometry::GeometryData::GeometryData()
      self._noteCreation(ConeGeometry.GeometryData, lambda: Rituals.callFrom(
          'QtQuick3DHelpers', 'ritual_ZN12ConeGeometry12GeometryDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: ConeGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'ConeGeometry::GeometryData::GeometryData(const
      ConeGeometry::GeometryData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/conegeometry-geometrydata.html#GeometryData

      Parameters
      ----------

      other : ConeGeometry.GeometryData
        Passed on as a value: Qt reads the C++ ConeGeometry::GeometryData,
        which stays Python's own.
      """
      #  ConeGeometry::GeometryData::GeometryData(const
      #      ConeGeometry::GeometryData &other)
      self._noteCreation(ConeGeometry.GeometryData, lambda: Rituals.callFrom(
          'QtQuick3DHelpers',
          'ritual_ZN12ConeGeometry12GeometryDataC1ERKS0_',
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
    Calls Qt's 'QString ConeGeometry::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#tr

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
    #  QString ConeGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN12ConeGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(float, float, float, int, int)
  def generateConeGeometry(
      topRadius: float,
      bottomRadius: float,
      length: float,
      rings: int,
      slices: int,
  ) -> GeometryData:
    """
    Calls Qt's 'ConeGeometry::GeometryData
    ConeGeometry::generateConeGeometry(float topRadius, float bottomRadius,
    float length, int rings, int slices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/conegeometry.html#generateConeGeometry

    Parameters
    ----------

    topRadius : float
      Passed on as it is.

    bottomRadius : float
      Passed on as it is.

    length : float
      Passed on as it is.

    rings : int
      Passed on as it is.

    slices : int
      Passed on as it is.

    Returns
    -------

    GeometryData
      A new cute ConeGeometry::GeometryData around the copy Qt gave back.
      Python owns it.
    """
    #  ConeGeometry::GeometryData ConeGeometry::generateConeGeometry(float
    #      topRadius, float bottomRadius, float length, int rings, int
    #      slices)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN12ConeGeometry20generateConeGeometryEfffii',
        topRadius, bottomRadius, length, rings, slices,
    )
    return ConeGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ConeGeometry'
  #  The signals Qt declares in ConeGeometry, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'topRadiusChanged', 'bottomRadiusChanged', 'lengthChanged',
      'ringsChanged', 'segmentsChanged', 'asynchronousChanged',
      'statusChanged',
  )

  #  A C++ ConeGeometry Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ConeGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ConeGeometry, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_topRadius = Field()
  m_bottomRadius = Field()
  m_length = Field()
  m_rings = Field()
  m_segments = Field()
  m_asynchronous = Field()
  m_status = Field()
  m_geometryUpdateRequested = Field()
  m_pendingAsyncUpdate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_topRadius.GET
  def _getM_topRadius(self) -> float:
    """
    Reads Qt's data member 'float ConeGeometry::m_topRadius'.
    """
    #  reads the data member float ConeGeometry::m_topRadius
    return self.uglySide.call('ritual_get_12ConeGeometry11m_topRadius')

  @m_bottomRadius.GET
  def _getM_bottomRadius(self) -> float:
    """
    Reads Qt's data member 'float ConeGeometry::m_bottomRadius'.
    """
    #  reads the data member float ConeGeometry::m_bottomRadius
    return self.uglySide.call('ritual_get_12ConeGeometry14m_bottomRadius')

  @m_length.GET
  def _getM_length(self) -> float:
    """
    Reads Qt's data member 'float ConeGeometry::m_length'.
    """
    #  reads the data member float ConeGeometry::m_length
    return self.uglySide.call('ritual_get_12ConeGeometry8m_length')

  @m_rings.GET
  def _getM_rings(self) -> int:
    """
    Reads Qt's data member 'int ConeGeometry::m_rings'.
    """
    #  reads the data member int ConeGeometry::m_rings
    return self.uglySide.call('ritual_get_12ConeGeometry7m_rings')

  @m_segments.GET
  def _getM_segments(self) -> int:
    """
    Reads Qt's data member 'int ConeGeometry::m_segments'.
    """
    #  reads the data member int ConeGeometry::m_segments
    return self.uglySide.call('ritual_get_12ConeGeometry10m_segments')

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool ConeGeometry::m_asynchronous'.
    """
    #  reads the data member bool ConeGeometry::m_asynchronous
    return self.uglySide.call('ritual_get_12ConeGeometry14m_asynchronous')

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'ConeGeometry::Status ConeGeometry::m_status'.
    """
    #  reads the data member Status ConeGeometry::m_status
    return ConeGeometry.Status(self.uglySide.call(
        'ritual_get_12ConeGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool ConeGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool ConeGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_12ConeGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool ConeGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool ConeGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_12ConeGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ConeGeometry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ConeGeometry::metaObject() const
    address = self.uglySide.call('ritual_ZNK12ConeGeometry10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def topRadius(self) -> float:
    """
    Calls Qt's 'float ConeGeometry::topRadius() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#topRadius
    """
    #  float ConeGeometry::topRadius() const
    return self.uglySide.call('ritual_ZNK12ConeGeometry9topRadiusEv')

  def bottomRadius(self) -> float:
    """
    Calls Qt's 'float ConeGeometry::bottomRadius() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#bottomRadius
    """
    #  float ConeGeometry::bottomRadius() const
    return self.uglySide.call('ritual_ZNK12ConeGeometry12bottomRadiusEv')

  def length(self) -> float:
    """
    Calls Qt's 'float ConeGeometry::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#length
    """
    #  float ConeGeometry::length() const
    return self.uglySide.call('ritual_ZNK12ConeGeometry6lengthEv')

  def rings(self) -> int:
    """
    Calls Qt's 'int ConeGeometry::rings() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#rings
    """
    #  int ConeGeometry::rings() const
    return self.uglySide.call('ritual_ZNK12ConeGeometry5ringsEv')

  def segments(self) -> int:
    """
    Calls Qt's 'int ConeGeometry::segments() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#segments
    """
    #  int ConeGeometry::segments() const
    return self.uglySide.call('ritual_ZNK12ConeGeometry8segmentsEv')

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool ConeGeometry::asynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#asynchronous
    """
    #  bool ConeGeometry::asynchronous() const
    return self.uglySide.call('ritual_ZNK12ConeGeometry12asynchronousEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status ConeGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status ConeGeometry::status() const
    return ConeGeometry.Status(self.uglySide.call(
        'ritual_ZNK12ConeGeometry6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_topRadius.SET
  def _setM_topRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float ConeGeometry::m_topRadius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topRadius', value, int, float)
    #  writes the data member float ConeGeometry::m_topRadius
    self.uglySide.call('ritual_set_12ConeGeometry11m_topRadius', value)

  @m_bottomRadius.SET
  def _setM_bottomRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float ConeGeometry::m_bottomRadius'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomRadius', value, int, float)
    #  writes the data member float ConeGeometry::m_bottomRadius
    self.uglySide.call('ritual_set_12ConeGeometry14m_bottomRadius', value)

  @m_length.SET
  def _setM_length(self, value: float) -> None:
    """
    Writes Qt's data member 'float ConeGeometry::m_length'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_length', value, int, float)
    #  writes the data member float ConeGeometry::m_length
    self.uglySide.call('ritual_set_12ConeGeometry8m_length', value)

  @m_rings.SET
  def _setM_rings(self, value: int) -> None:
    """
    Writes Qt's data member 'int ConeGeometry::m_rings'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rings', value, int)
    #  writes the data member int ConeGeometry::m_rings
    self.uglySide.call('ritual_set_12ConeGeometry7m_rings', value)

  @m_segments.SET
  def _setM_segments(self, value: int) -> None:
    """
    Writes Qt's data member 'int ConeGeometry::m_segments'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_segments', value, int)
    #  writes the data member int ConeGeometry::m_segments
    self.uglySide.call('ritual_set_12ConeGeometry10m_segments', value)

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ConeGeometry::m_asynchronous'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool ConeGeometry::m_asynchronous
    self.uglySide.call('ritual_set_12ConeGeometry14m_asynchronous', value)

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'ConeGeometry::Status ConeGeometry::m_status'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ConeGeometry.Status):
      raise TypeException('m_status', value, ConeGeometry.Status)
    #  writes the data member Status ConeGeometry::m_status
    self.uglySide.call('ritual_set_12ConeGeometry8m_status', value.value)

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ConeGeometry::m_geometryUpdateRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool ConeGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_12ConeGeometry25m_geometryUpdateRequested', value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ConeGeometry::m_pendingAsyncUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool ConeGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_12ConeGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(float)
  def setTopRadius(self, newTopRadius: float) -> None:
    """
    Calls Qt's 'void ConeGeometry::setTopRadius(float newTopRadius)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#setTopRadius

    Parameters
    ----------

    newTopRadius : float
      Passed on as it is.
    """
    #  void ConeGeometry::setTopRadius(float newTopRadius)
    self.uglySide.call(
        'ritual_ZN12ConeGeometry12setTopRadiusEf', newTopRadius,
    )

  @overload(float)
  def setBottomRadius(self, newBottomRadius: float) -> None:
    """
    Calls Qt's 'void ConeGeometry::setBottomRadius(float newBottomRadius)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#setBottomRadius

    Parameters
    ----------

    newBottomRadius : float
      Passed on as it is.
    """
    #  void ConeGeometry::setBottomRadius(float newBottomRadius)
    self.uglySide.call(
        'ritual_ZN12ConeGeometry15setBottomRadiusEf', newBottomRadius,
    )

  @overload(float)
  def setLength(self, newLength: float) -> None:
    """
    Calls Qt's 'void ConeGeometry::setLength(float newLength)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#setLength

    Parameters
    ----------

    newLength : float
      Passed on as it is.
    """
    #  void ConeGeometry::setLength(float newLength)
    self.uglySide.call('ritual_ZN12ConeGeometry9setLengthEf', newLength)

  @overload(int)
  def setRings(self, newRings: int) -> None:
    """
    Calls Qt's 'void ConeGeometry::setRings(int newRings)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#setRings

    Parameters
    ----------

    newRings : int
      Passed on as it is.
    """
    #  void ConeGeometry::setRings(int newRings)
    self.uglySide.call('ritual_ZN12ConeGeometry8setRingsEi', newRings)

  @overload(int)
  def setSegments(self, newSegments: int) -> None:
    """
    Calls Qt's 'void ConeGeometry::setSegments(int newSegments)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#setSegments

    Parameters
    ----------

    newSegments : int
      Passed on as it is.
    """
    #  void ConeGeometry::setSegments(int newSegments)
    self.uglySide.call('ritual_ZN12ConeGeometry11setSegmentsEi', newSegments)

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void ConeGeometry::setAsynchronous(bool newAsynchronous)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void ConeGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN12ConeGeometry15setAsynchronousEb', newAsynchronous,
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
    Notes what was given, for Qt's 'ConeGeometry::ConeGeometry(QQuick3DObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#ConeGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  ConeGeometry::ConeGeometry(QQuick3DObject *parent)
    self._noteCreation(ConeGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN12ConeGeometryC1EP14QQuick3DObject',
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
    Calls Qt's 'void ConeGeometry::doUpdateGeometry()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#doUpdateGeometry
    """
    #  void ConeGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN12ConeGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::requestFinished()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#requestFinished
    """
    #  void ConeGeometry::requestFinished()
    self.uglySide.call('ritual_ZN12ConeGeometry15requestFinishedEv')

  def topRadiusChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::topRadiusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#topRadiusChanged
    """
    #  void ConeGeometry::topRadiusChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry16topRadiusChangedEv')

  def bottomRadiusChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::bottomRadiusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/conegeometry.html#bottomRadiusChanged
    """
    #  void ConeGeometry::bottomRadiusChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry19bottomRadiusChangedEv')

  def lengthChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::lengthChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#lengthChanged
    """
    #  void ConeGeometry::lengthChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry13lengthChangedEv')

  def ringsChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::ringsChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#ringsChanged
    """
    #  void ConeGeometry::ringsChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry12ringsChangedEv')

  def segmentsChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::segmentsChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#segmentsChanged
    """
    #  void ConeGeometry::segmentsChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry15segmentsChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/conegeometry.html#asynchronousChanged
    """
    #  void ConeGeometry::asynchronousChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry19asynchronousChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::statusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#statusChanged
    """
    #  void ConeGeometry::statusChanged()
    self.uglySide.call('ritual_ZN12ConeGeometry13statusChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void ConeGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/conegeometry.html#scheduleGeometryUpdate
    """
    #  void ConeGeometry::scheduleGeometryUpdate()
    self.uglySide.call('ritual_ZN12ConeGeometry22scheduleGeometryUpdateEv')

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void ConeGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words: https://doc.qt.io/qt-6/conegeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++ ConeGeometry::GeometryData,
      which stays Python's own.
    """
    #  void ConeGeometry::updateGeometry(const GeometryData &geometryData)
    self.uglySide.call(
        'ritual_ZN12ConeGeometry14updateGeometryERKNS_12GeometryDataE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generateConeGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void
    ConeGeometry::generateConeGeometryAsync(QPromise<ConeGeometry::
    GeometryData> &promise, float topRadius, float bottomRadius, float
    length, int rings, int segments)': names
    'QPromise<ConeGeometry::GeometryData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'ConeGeometry.generateConeGeometryAsync' has no cute function yet. "
        "Qt's 'void "
        "ConeGeometry::generateConeGeometryAsync(QPromise<ConeGeometry::Geom"
        "etryData> &promise, float topRadius, float bottomRadius, float "
        "length, int rings, int segments)': names "
        "'QPromise<ConeGeometry::GeometryData>', which has no cute class "
        "yet.")
