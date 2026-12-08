"""
CylinderGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/cylindergeometry_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CylinderGeometry to be private: it declares the class in a header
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


class CylinderGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CylinderGeometry: a plain Python object standing in
  front of one C++ CylinderGeometry.

  What exists
  -----------

  Every function of Qt's CylinderGeometry that has a ritual and that Python
  can call so far, 24 names in all: 'metaObject', 'tr', 'radius',
  'setRadius', 'length', 'setLength', 'rings', 'setRings', 'segments',
  'setSegments', 'asynchronous', 'setAsynchronous', 'status',
  'doUpdateGeometry', 'requestFinished', 'radiusChanged', 'lengthChanged',
  'ringsChanged', 'segmentsChanged', 'asynchronousChanged', 'statusChanged',
  'scheduleGeometryUpdate', 'updateGeometry', 'generateCylinderGeometry'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  CylinderGeometry that Python can read are attributes, 8 in all: 'm_radius',
  'm_length', 'm_rings', 'm_segments', 'm_asynchronous', 'm_status',
  'm_geometryUpdateRequested', 'm_pendingAsyncUpdate'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *CylinderGeometry::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int CylinderGeometry::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'CylinderGeometry::~CylinderGeometry()': the destructor: Python
    never removes a C++ CylinderGeometry.
  - Qt's 'void CylinderGeometry::generateCylinderGeometryAsync(
    QPromise<CylinderGeometry::GeometryData> &promise, float radius, float
    length, int rings, int segments)': names
    'QPromise<CylinderGeometry::GeometryData>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 31 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ CylinderGeometry is created at the first use, not by
    'CylinderGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ CylinderGeometry.
  - Qt tells when it has removed the C++ CylinderGeometry. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's CylinderGeometry that has no cute function yet,
    'generateCylinderGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside CylinderGeometry, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'CylinderGeometry::Status' of Qt, with the 4 names Qt gives in
    it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside CylinderGeometry, each a class in here as
  #  in C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's CylinderGeometry::GeometryData: a plain Python
    object standing in front of one C++ CylinderGeometry::GeometryData.

    C++ hands a CylinderGeometry::GeometryData around as a copy, so every C++
    CylinderGeometry::GeometryData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's CylinderGeometry::GeometryData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    CylinderGeometry::GeometryData that Python can read are attributes, 4 in
    all: 'vertexData', 'indexData', 'boundsMin', 'boundsMax'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'CylinderGeometry::GeometryData::~GeometryData()': the destructor:
      Python removes its C++ CylinderGeometry::GeometryData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ CylinderGeometry::GeometryData is created at the first use, not
      by 'CylinderGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a CylinderGeometry::GeometryData back gives a copy
      the ritual made for Python, in a new cute
      CylinderGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'CylinderGeometry::GeometryData'

    #  Qt's '~CylinderGeometry::GeometryData()'. Naming it makes this a value
    #  class: Python owns every C++ CylinderGeometry::GeometryData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16CylinderGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's CylinderGeometry::GeometryData, each read and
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
      CylinderGeometry::GeometryData::vertexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CylinderGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      CylinderGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_16CylinderGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      CylinderGeometry::GeometryData::indexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CylinderGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      CylinderGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_16CylinderGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      CylinderGeometry::GeometryData::boundsMin' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CylinderGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      CylinderGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_16CylinderGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      CylinderGeometry::GeometryData::boundsMax' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CylinderGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      CylinderGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_16CylinderGeometry12GeometryData9boundsMax',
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
      CylinderGeometry::GeometryData::vertexData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      CylinderGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_16CylinderGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      CylinderGeometry::GeometryData::indexData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      CylinderGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_16CylinderGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      CylinderGeometry::GeometryData::boundsMin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      CylinderGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_16CylinderGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      CylinderGeometry::GeometryData::boundsMax'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      CylinderGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_16CylinderGeometry12GeometryData9boundsMax',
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
      Gives a new CylinderGeometry::GeometryData made by Qt's copy
      constructor: a C++ CylinderGeometry::GeometryData of its own, which
      Python owns, holding what this one holds.
      """
      return CylinderGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a CylinderGeometry::GeometryData whole."""
      return CylinderGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'CylinderGeometry::GeometryData::GeometryData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/cylindergeometry-geometrydata.html#GeometryData
      """
      #  CylinderGeometry::GeometryData::GeometryData()
      self._noteCreation(
          CylinderGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN16CylinderGeometry12GeometryDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: CylinderGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'CylinderGeometry::GeometryData::GeometryData(const
      CylinderGeometry::GeometryData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/cylindergeometry-geometrydata.html#GeometryData

      Parameters
      ----------

      other : CylinderGeometry.GeometryData
        Passed on as a value: Qt reads the C++
        CylinderGeometry::GeometryData, which stays Python's own.
      """
      #  CylinderGeometry::GeometryData::GeometryData(const
      #      CylinderGeometry::GeometryData &other)
      self._noteCreation(
          CylinderGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN16CylinderGeometry12GeometryDataC1ERKS0_',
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
    Calls Qt's 'QString CylinderGeometry::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#tr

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
    #  QString CylinderGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN16CylinderGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(float, float, int, int)
  def generateCylinderGeometry(
      radius: float,
      length: float,
      rings: int,
      slices: int,
  ) -> GeometryData:
    """
    Calls Qt's 'CylinderGeometry::GeometryData
    CylinderGeometry::generateCylinderGeometry(float radius, float length,
    int rings, int slices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#generateCylinderGeometry

    Parameters
    ----------

    radius : float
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
      A new cute CylinderGeometry::GeometryData around the copy Qt gave back.
      Python owns it.
    """
    #  CylinderGeometry::GeometryData
    #      CylinderGeometry::generateCylinderGeometry(float radius, float
    #      length, int rings, int slices)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN16CylinderGeometry24generateCylinderGeometryEffii',
        radius, length, rings, slices,
    )
    return CylinderGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CylinderGeometry'
  #  The signals Qt declares in CylinderGeometry, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'radiusChanged', 'lengthChanged', 'ringsChanged', 'segmentsChanged',
      'asynchronousChanged', 'statusChanged',
  )

  #  A C++ CylinderGeometry Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_CylinderGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CylinderGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_radius = Field()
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

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'float CylinderGeometry::m_radius'.
    """
    #  reads the data member float CylinderGeometry::m_radius
    return self.uglySide.call('ritual_get_16CylinderGeometry8m_radius')

  @m_length.GET
  def _getM_length(self) -> float:
    """
    Reads Qt's data member 'float CylinderGeometry::m_length'.
    """
    #  reads the data member float CylinderGeometry::m_length
    return self.uglySide.call('ritual_get_16CylinderGeometry8m_length')

  @m_rings.GET
  def _getM_rings(self) -> int:
    """
    Reads Qt's data member 'int CylinderGeometry::m_rings'.
    """
    #  reads the data member int CylinderGeometry::m_rings
    return self.uglySide.call('ritual_get_16CylinderGeometry7m_rings')

  @m_segments.GET
  def _getM_segments(self) -> int:
    """
    Reads Qt's data member 'int CylinderGeometry::m_segments'.
    """
    #  reads the data member int CylinderGeometry::m_segments
    return self.uglySide.call('ritual_get_16CylinderGeometry10m_segments')

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool CylinderGeometry::m_asynchronous'.
    """
    #  reads the data member bool CylinderGeometry::m_asynchronous
    return self.uglySide.call(
        'ritual_get_16CylinderGeometry14m_asynchronous',
    )

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'CylinderGeometry::Status
    CylinderGeometry::m_status'.
    """
    #  reads the data member Status CylinderGeometry::m_status
    return CylinderGeometry.Status(self.uglySide.call(
        'ritual_get_16CylinderGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    CylinderGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool CylinderGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_16CylinderGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool CylinderGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool CylinderGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_16CylinderGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *CylinderGeometry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *CylinderGeometry::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16CylinderGeometry10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def radius(self) -> float:
    """
    Calls Qt's 'float CylinderGeometry::radius() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#radius
    """
    #  float CylinderGeometry::radius() const
    return self.uglySide.call('ritual_ZNK16CylinderGeometry6radiusEv')

  def length(self) -> float:
    """
    Calls Qt's 'float CylinderGeometry::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#length
    """
    #  float CylinderGeometry::length() const
    return self.uglySide.call('ritual_ZNK16CylinderGeometry6lengthEv')

  def rings(self) -> int:
    """
    Calls Qt's 'int CylinderGeometry::rings() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#rings
    """
    #  int CylinderGeometry::rings() const
    return self.uglySide.call('ritual_ZNK16CylinderGeometry5ringsEv')

  def segments(self) -> int:
    """
    Calls Qt's 'int CylinderGeometry::segments() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#segments
    """
    #  int CylinderGeometry::segments() const
    return self.uglySide.call('ritual_ZNK16CylinderGeometry8segmentsEv')

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool CylinderGeometry::asynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#asynchronous
    """
    #  bool CylinderGeometry::asynchronous() const
    return self.uglySide.call('ritual_ZNK16CylinderGeometry12asynchronousEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status CylinderGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status CylinderGeometry::status() const
    return CylinderGeometry.Status(self.uglySide.call(
        'ritual_ZNK16CylinderGeometry6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'float CylinderGeometry::m_radius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member float CylinderGeometry::m_radius
    self.uglySide.call('ritual_set_16CylinderGeometry8m_radius', value)

  @m_length.SET
  def _setM_length(self, value: float) -> None:
    """
    Writes Qt's data member 'float CylinderGeometry::m_length'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_length', value, int, float)
    #  writes the data member float CylinderGeometry::m_length
    self.uglySide.call('ritual_set_16CylinderGeometry8m_length', value)

  @m_rings.SET
  def _setM_rings(self, value: int) -> None:
    """
    Writes Qt's data member 'int CylinderGeometry::m_rings'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rings', value, int)
    #  writes the data member int CylinderGeometry::m_rings
    self.uglySide.call('ritual_set_16CylinderGeometry7m_rings', value)

  @m_segments.SET
  def _setM_segments(self, value: int) -> None:
    """
    Writes Qt's data member 'int CylinderGeometry::m_segments'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_segments', value, int)
    #  writes the data member int CylinderGeometry::m_segments
    self.uglySide.call('ritual_set_16CylinderGeometry10m_segments', value)

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CylinderGeometry::m_asynchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool CylinderGeometry::m_asynchronous
    self.uglySide.call(
        'ritual_set_16CylinderGeometry14m_asynchronous', value,
    )

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'CylinderGeometry::Status
    CylinderGeometry::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, CylinderGeometry.Status):
      raise TypeException('m_status', value, CylinderGeometry.Status)
    #  writes the data member Status CylinderGeometry::m_status
    self.uglySide.call('ritual_set_16CylinderGeometry8m_status', value.value)

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    CylinderGeometry::m_geometryUpdateRequested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool
    #      CylinderGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_16CylinderGeometry25m_geometryUpdateRequested', value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CylinderGeometry::m_pendingAsyncUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool CylinderGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_16CylinderGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(float)
  def setRadius(self, newRadius: float) -> None:
    """
    Calls Qt's 'void CylinderGeometry::setRadius(float newRadius)'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#setRadius

    Parameters
    ----------

    newRadius : float
      Passed on as it is.
    """
    #  void CylinderGeometry::setRadius(float newRadius)
    self.uglySide.call('ritual_ZN16CylinderGeometry9setRadiusEf', newRadius)

  @overload(float)
  def setLength(self, newLength: float) -> None:
    """
    Calls Qt's 'void CylinderGeometry::setLength(float newLength)'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#setLength

    Parameters
    ----------

    newLength : float
      Passed on as it is.
    """
    #  void CylinderGeometry::setLength(float newLength)
    self.uglySide.call('ritual_ZN16CylinderGeometry9setLengthEf', newLength)

  @overload(int)
  def setRings(self, newRings: int) -> None:
    """
    Calls Qt's 'void CylinderGeometry::setRings(int newRings)'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#setRings

    Parameters
    ----------

    newRings : int
      Passed on as it is.
    """
    #  void CylinderGeometry::setRings(int newRings)
    self.uglySide.call('ritual_ZN16CylinderGeometry8setRingsEi', newRings)

  @overload(int)
  def setSegments(self, newSegments: int) -> None:
    """
    Calls Qt's 'void CylinderGeometry::setSegments(int newSegments)'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#setSegments

    Parameters
    ----------

    newSegments : int
      Passed on as it is.
    """
    #  void CylinderGeometry::setSegments(int newSegments)
    self.uglySide.call(
        'ritual_ZN16CylinderGeometry11setSegmentsEi', newSegments,
    )

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void CylinderGeometry::setAsynchronous(bool
    newAsynchronous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void CylinderGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN16CylinderGeometry15setAsynchronousEb', newAsynchronous,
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
    'CylinderGeometry::CylinderGeometry(QQuick3DObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#CylinderGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  CylinderGeometry::CylinderGeometry(QQuick3DObject *parent)
    self._noteCreation(CylinderGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN16CylinderGeometryC1EP14QQuick3DObject',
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
    Calls Qt's 'void CylinderGeometry::doUpdateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#doUpdateGeometry
    """
    #  void CylinderGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN16CylinderGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::requestFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#requestFinished
    """
    #  void CylinderGeometry::requestFinished()
    self.uglySide.call('ritual_ZN16CylinderGeometry15requestFinishedEv')

  def radiusChanged(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::radiusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#radiusChanged
    """
    #  void CylinderGeometry::radiusChanged()
    self.uglySide.call('ritual_ZN16CylinderGeometry13radiusChangedEv')

  def lengthChanged(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::lengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#lengthChanged
    """
    #  void CylinderGeometry::lengthChanged()
    self.uglySide.call('ritual_ZN16CylinderGeometry13lengthChangedEv')

  def ringsChanged(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::ringsChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/cylindergeometry.html#ringsChanged
    """
    #  void CylinderGeometry::ringsChanged()
    self.uglySide.call('ritual_ZN16CylinderGeometry12ringsChangedEv')

  def segmentsChanged(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::segmentsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#segmentsChanged
    """
    #  void CylinderGeometry::segmentsChanged()
    self.uglySide.call('ritual_ZN16CylinderGeometry15segmentsChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#asynchronousChanged
    """
    #  void CylinderGeometry::asynchronousChanged()
    self.uglySide.call('ritual_ZN16CylinderGeometry19asynchronousChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::statusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#statusChanged
    """
    #  void CylinderGeometry::statusChanged()
    self.uglySide.call('ritual_ZN16CylinderGeometry13statusChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void CylinderGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#scheduleGeometryUpdate
    """
    #  void CylinderGeometry::scheduleGeometryUpdate()
    self.uglySide.call(
        'ritual_ZN16CylinderGeometry22scheduleGeometryUpdateEv',
    )

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void CylinderGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cylindergeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++ CylinderGeometry::GeometryData,
      which stays Python's own.
    """
    #  void CylinderGeometry::updateGeometry(const GeometryData
    #      &geometryData)
    self.uglySide.call(
        'ritual_ZN16CylinderGeometry14updateGeometryERKNS_12GeometryDataE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generateCylinderGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void CylinderGeometry::generateCylinderGeometryAsync(
    QPromise<CylinderGeometry::GeometryData> &promise, float radius, float
    length, int rings, int segments)': names
    'QPromise<CylinderGeometry::GeometryData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'CylinderGeometry.generateCylinderGeometryAsync' has no cute "
        "function yet. Qt's 'void "
        "CylinderGeometry::generateCylinderGeometryAsync(QPromise<CylinderGe"
        "ometry::GeometryData> &promise, float radius, float length, int "
        "rings, int segments)': names "
        "'QPromise<CylinderGeometry::GeometryData>', which has no cute "
        "class yet.")
