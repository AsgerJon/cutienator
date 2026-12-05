"""
SphereGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/spheregeometry_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means SphereGeometry to be private: it declares the class in a header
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


class SphereGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SphereGeometry: a plain Python object standing in
  front of one C++ SphereGeometry.

  What exists
  -----------

  Every function of Qt's SphereGeometry that has a ritual and that Python can
  call so far, 21 names in all: 'metaObject', 'tr', 'radius', 'setRadius',
  'rings', 'setRings', 'segments', 'setSegments', 'asynchronous',
  'setAsynchronous', 'status', 'doUpdateGeometry', 'requestFinished',
  'radiusChanged', 'ringsChanged', 'segmentsChanged', 'asynchronousChanged',
  'statusChanged', 'scheduleGeometryUpdate', 'updateGeometry',
  'generateSphereGeometry'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's SphereGeometry that Python can read
  are attributes, 7 in all: 'm_radius', 'm_rings', 'm_segments',
  'm_asynchronous', 'm_status', 'm_geometryUpdateRequested',
  'm_pendingAsyncUpdate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *SphereGeometry::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int SphereGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'SphereGeometry::~SphereGeometry()': the destructor: Python never
    removes a C++ SphereGeometry.
  - Qt's 'void
    SphereGeometry::generateSphereGeometryAsync(QPromise<SphereGeometry::
    GeometryData> &promise, float radius, int rings, int segments)': names
    'QPromise<SphereGeometry::GeometryData>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ SphereGeometry is created at the first use, not by
    'SphereGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SphereGeometry.
  - Qt tells when it has removed the C++ SphereGeometry. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's SphereGeometry that has no cute function yet,
    'generateSphereGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside SphereGeometry, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'SphereGeometry::Status' of Qt, with the 4 names Qt gives in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside SphereGeometry, each a class in here as in
  #  C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's SphereGeometry::GeometryData: a plain Python object
    standing in front of one C++ SphereGeometry::GeometryData.

    C++ hands a SphereGeometry::GeometryData around as a copy, so every C++
    SphereGeometry::GeometryData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's SphereGeometry::GeometryData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    SphereGeometry::GeometryData that Python can read are attributes, 4 in
    all: 'vertexData', 'indexData', 'boundsMin', 'boundsMax'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'SphereGeometry::GeometryData::~GeometryData()': the destructor:
      Python removes its C++ SphereGeometry::GeometryData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ SphereGeometry::GeometryData is created at the first use, not
      by 'SphereGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a SphereGeometry::GeometryData back gives a copy the
      ritual made for Python, in a new cute SphereGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'SphereGeometry::GeometryData'

    #  Qt's '~SphereGeometry::GeometryData()'. Naming it makes this a value
    #  class: Python owns every C++ SphereGeometry::GeometryData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14SphereGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's SphereGeometry::GeometryData, each read and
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
      SphereGeometry::GeometryData::vertexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      SphereGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      SphereGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_14SphereGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      SphereGeometry::GeometryData::indexData' in place: what it gives stands
      for the member itself, and a change made through it changes this
      SphereGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      SphereGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_14SphereGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      SphereGeometry::GeometryData::boundsMin' in place: what it gives stands
      for the member itself, and a change made through it changes this
      SphereGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      SphereGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_14SphereGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      SphereGeometry::GeometryData::boundsMax' in place: what it gives stands
      for the member itself, and a change made through it changes this
      SphereGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      SphereGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_14SphereGeometry12GeometryData9boundsMax',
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
      SphereGeometry::GeometryData::vertexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      SphereGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_14SphereGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      SphereGeometry::GeometryData::indexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      SphereGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_14SphereGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      SphereGeometry::GeometryData::boundsMin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      SphereGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_14SphereGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      SphereGeometry::GeometryData::boundsMax'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      SphereGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_14SphereGeometry12GeometryData9boundsMax',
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
      Gives a new SphereGeometry::GeometryData made by Qt's copy constructor:
      a C++ SphereGeometry::GeometryData of its own, which Python owns,
      holding what this one holds.
      """
      return SphereGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a SphereGeometry::GeometryData whole."""
      return SphereGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'SphereGeometry::GeometryData::GeometryData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/spheregeometry-geometrydata.html#GeometryData
      """
      #  SphereGeometry::GeometryData::GeometryData()
      self._noteCreation(
          SphereGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN14SphereGeometry12GeometryDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: SphereGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'SphereGeometry::GeometryData::GeometryData(const
      SphereGeometry::GeometryData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/spheregeometry-geometrydata.html#GeometryData

      Parameters
      ----------

      other : SphereGeometry.GeometryData
        Passed on as a value: Qt reads the C++ SphereGeometry::GeometryData,
        which stays Python's own.
      """
      #  SphereGeometry::GeometryData::GeometryData(const
      #      SphereGeometry::GeometryData &other)
      self._noteCreation(
          SphereGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN14SphereGeometry12GeometryDataC1ERKS0_',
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
    Calls Qt's 'QString SphereGeometry::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#tr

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
    #  QString SphereGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN14SphereGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(float, int, int)
  def generateSphereGeometry(
      radius: float,
      rings: int,
      segments: int,
  ) -> GeometryData:
    """
    Calls Qt's 'SphereGeometry::GeometryData
    SphereGeometry::generateSphereGeometry(float radius, int rings, int
    segments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#generateSphereGeometry

    Parameters
    ----------

    radius : float
      Passed on as it is.

    rings : int
      Passed on as it is.

    segments : int
      Passed on as it is.

    Returns
    -------

    GeometryData
      A new cute SphereGeometry::GeometryData around the copy Qt gave back.
      Python owns it.
    """
    #  SphereGeometry::GeometryData
    #      SphereGeometry::generateSphereGeometry(float radius, int rings,
    #      int segments)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN14SphereGeometry22generateSphereGeometryEfii',
        radius, rings, segments,
    )
    return SphereGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SphereGeometry'
  #  The signals Qt declares in SphereGeometry, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'radiusChanged', 'ringsChanged', 'segmentsChanged',
      'asynchronousChanged', 'statusChanged',
  )

  #  A C++ SphereGeometry Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SphereGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SphereGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_radius = Field()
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
    Reads Qt's data member 'float SphereGeometry::m_radius'.
    """
    #  reads the data member float SphereGeometry::m_radius
    return self.uglySide.call('ritual_get_14SphereGeometry8m_radius')

  @m_rings.GET
  def _getM_rings(self) -> int:
    """
    Reads Qt's data member 'int SphereGeometry::m_rings'.
    """
    #  reads the data member int SphereGeometry::m_rings
    return self.uglySide.call('ritual_get_14SphereGeometry7m_rings')

  @m_segments.GET
  def _getM_segments(self) -> int:
    """
    Reads Qt's data member 'int SphereGeometry::m_segments'.
    """
    #  reads the data member int SphereGeometry::m_segments
    return self.uglySide.call('ritual_get_14SphereGeometry10m_segments')

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool SphereGeometry::m_asynchronous'.
    """
    #  reads the data member bool SphereGeometry::m_asynchronous
    return self.uglySide.call('ritual_get_14SphereGeometry14m_asynchronous')

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'SphereGeometry::Status SphereGeometry::m_status'.
    """
    #  reads the data member Status SphereGeometry::m_status
    return SphereGeometry.Status(self.uglySide.call(
        'ritual_get_14SphereGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool SphereGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool SphereGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_14SphereGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool SphereGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool SphereGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_14SphereGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *SphereGeometry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *SphereGeometry::metaObject() const
    address = self.uglySide.call('ritual_ZNK14SphereGeometry10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def radius(self) -> float:
    """
    Calls Qt's 'float SphereGeometry::radius() const'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#radius
    """
    #  float SphereGeometry::radius() const
    return self.uglySide.call('ritual_ZNK14SphereGeometry6radiusEv')

  def rings(self) -> int:
    """
    Calls Qt's 'int SphereGeometry::rings() const'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#rings
    """
    #  int SphereGeometry::rings() const
    return self.uglySide.call('ritual_ZNK14SphereGeometry5ringsEv')

  def segments(self) -> int:
    """
    Calls Qt's 'int SphereGeometry::segments() const'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#segments
    """
    #  int SphereGeometry::segments() const
    return self.uglySide.call('ritual_ZNK14SphereGeometry8segmentsEv')

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool SphereGeometry::asynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#asynchronous
    """
    #  bool SphereGeometry::asynchronous() const
    return self.uglySide.call('ritual_ZNK14SphereGeometry12asynchronousEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status SphereGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status SphereGeometry::status() const
    return SphereGeometry.Status(self.uglySide.call(
        'ritual_ZNK14SphereGeometry6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'float SphereGeometry::m_radius'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member float SphereGeometry::m_radius
    self.uglySide.call('ritual_set_14SphereGeometry8m_radius', value)

  @m_rings.SET
  def _setM_rings(self, value: int) -> None:
    """
    Writes Qt's data member 'int SphereGeometry::m_rings'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rings', value, int)
    #  writes the data member int SphereGeometry::m_rings
    self.uglySide.call('ritual_set_14SphereGeometry7m_rings', value)

  @m_segments.SET
  def _setM_segments(self, value: int) -> None:
    """
    Writes Qt's data member 'int SphereGeometry::m_segments'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_segments', value, int)
    #  writes the data member int SphereGeometry::m_segments
    self.uglySide.call('ritual_set_14SphereGeometry10m_segments', value)

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SphereGeometry::m_asynchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool SphereGeometry::m_asynchronous
    self.uglySide.call('ritual_set_14SphereGeometry14m_asynchronous', value)

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'SphereGeometry::Status
    SphereGeometry::m_status'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, SphereGeometry.Status):
      raise TypeException('m_status', value, SphereGeometry.Status)
    #  writes the data member Status SphereGeometry::m_status
    self.uglySide.call('ritual_set_14SphereGeometry8m_status', value.value)

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SphereGeometry::m_geometryUpdateRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool SphereGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_14SphereGeometry25m_geometryUpdateRequested', value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SphereGeometry::m_pendingAsyncUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool SphereGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_14SphereGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(float)
  def setRadius(self, newRadius: float) -> None:
    """
    Calls Qt's 'void SphereGeometry::setRadius(float newRadius)'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#setRadius

    Parameters
    ----------

    newRadius : float
      Passed on as it is.
    """
    #  void SphereGeometry::setRadius(float newRadius)
    self.uglySide.call('ritual_ZN14SphereGeometry9setRadiusEf', newRadius)

  @overload(int)
  def setRings(self, newRings: int) -> None:
    """
    Calls Qt's 'void SphereGeometry::setRings(int newRings)'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#setRings

    Parameters
    ----------

    newRings : int
      Passed on as it is.
    """
    #  void SphereGeometry::setRings(int newRings)
    self.uglySide.call('ritual_ZN14SphereGeometry8setRingsEi', newRings)

  @overload(int)
  def setSegments(self, newSegments: int) -> None:
    """
    Calls Qt's 'void SphereGeometry::setSegments(int newSegments)'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#setSegments

    Parameters
    ----------

    newSegments : int
      Passed on as it is.
    """
    #  void SphereGeometry::setSegments(int newSegments)
    self.uglySide.call(
        'ritual_ZN14SphereGeometry11setSegmentsEi', newSegments,
    )

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void SphereGeometry::setAsynchronous(bool newAsynchronous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void SphereGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN14SphereGeometry15setAsynchronousEb', newAsynchronous,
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
    'SphereGeometry::SphereGeometry(QQuick3DObject *parent)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#SphereGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  SphereGeometry::SphereGeometry(QQuick3DObject *parent)
    self._noteCreation(SphereGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN14SphereGeometryC1EP14QQuick3DObject',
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
    Calls Qt's 'void SphereGeometry::doUpdateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#doUpdateGeometry
    """
    #  void SphereGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN14SphereGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::requestFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#requestFinished
    """
    #  void SphereGeometry::requestFinished()
    self.uglySide.call('ritual_ZN14SphereGeometry15requestFinishedEv')

  def radiusChanged(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::radiusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#radiusChanged
    """
    #  void SphereGeometry::radiusChanged()
    self.uglySide.call('ritual_ZN14SphereGeometry13radiusChangedEv')

  def ringsChanged(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::ringsChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#ringsChanged
    """
    #  void SphereGeometry::ringsChanged()
    self.uglySide.call('ritual_ZN14SphereGeometry12ringsChangedEv')

  def segmentsChanged(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::segmentsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#segmentsChanged
    """
    #  void SphereGeometry::segmentsChanged()
    self.uglySide.call('ritual_ZN14SphereGeometry15segmentsChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#asynchronousChanged
    """
    #  void SphereGeometry::asynchronousChanged()
    self.uglySide.call('ritual_ZN14SphereGeometry19asynchronousChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::statusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#statusChanged
    """
    #  void SphereGeometry::statusChanged()
    self.uglySide.call('ritual_ZN14SphereGeometry13statusChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void SphereGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/spheregeometry.html#scheduleGeometryUpdate
    """
    #  void SphereGeometry::scheduleGeometryUpdate()
    self.uglySide.call('ritual_ZN14SphereGeometry22scheduleGeometryUpdateEv')

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void SphereGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words: https://doc.qt.io/qt-6/spheregeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++ SphereGeometry::GeometryData,
      which stays Python's own.
    """
    #  void SphereGeometry::updateGeometry(const GeometryData &geometryData)
    self.uglySide.call(
        'ritual_ZN14SphereGeometry14updateGeometryERKNS_12GeometryDataE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generateSphereGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void
    SphereGeometry::generateSphereGeometryAsync(QPromise<SphereGeometry::
    GeometryData> &promise, float radius, int rings, int segments)': names
    'QPromise<SphereGeometry::GeometryData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'SphereGeometry.generateSphereGeometryAsync' has no cute function "
        "yet. Qt's 'void "
        "SphereGeometry::generateSphereGeometryAsync(QPromise<SphereGeometry"
        "::GeometryData> &promise, float radius, int rings, int segments)': "
        "names 'QPromise<SphereGeometry::GeometryData>', which has no cute "
        "class yet.")
