"""
CuboidGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/cuboidgeometry_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means CuboidGeometry to be private: it declares the class in a header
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

  from ..QtCore import QMetaObject, QSize
  from ..QtQuick3D import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DObject = WAIT['QQuick3DObject']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CuboidGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CuboidGeometry: a plain Python object standing in
  front of one C++ CuboidGeometry.

  What exists
  -----------

  Every function of Qt's CuboidGeometry that has a ritual and that Python can
  call so far, 30 names in all: 'metaObject', 'tr', 'xExtent', 'setXExtent',
  'yExtent', 'setYExtent', 'zExtent', 'setZExtent', 'yzMeshResolution',
  'setYzMeshResolution', 'xzMeshResolution', 'setXzMeshResolution',
  'xyMeshResolution', 'setXyMeshResolution', 'asynchronous',
  'setAsynchronous', 'status', 'doUpdateGeometry', 'requestFinished',
  'xExtentChanged', 'yExtentChanged', 'zExtentChanged',
  'yzMeshResolutionChanged', 'xzMeshResolutionChanged',
  'xyMeshResolutionChanged', 'asynchronousChanged', 'statusChanged',
  'scheduleGeometryUpdate', 'updateGeometry', 'generateCuboidGeometry'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  CuboidGeometry that Python can read are attributes, 10 in all: 'm_xExtent',
  'm_yExtent', 'm_zExtent', 'm_yzMeshResolution', 'm_xzMeshResolution',
  'm_xyMeshResolution', 'm_asynchronous', 'm_status',
  'm_geometryUpdateRequested', 'm_pendingAsyncUpdate'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *CuboidGeometry::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int CuboidGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'CuboidGeometry::~CuboidGeometry()': the destructor: Python never
    removes a C++ CuboidGeometry.
  - Qt's 'void
    CuboidGeometry::generateCuboidGeometryAsync(QPromise<CuboidGeometry::
    GeometryData> &promise, float xExtent, float yExtent, float zExtent,
    QSize yzMeshResolution, QSize xzMeshResolution, QSize xyMeshResolution)':
    names 'QPromise<CuboidGeometry::GeometryData>', which has no cute class
    yet.

  What has no ritual
  ------------------

  2 of the 37 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ CuboidGeometry is created at the first use, not by
    'CuboidGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ CuboidGeometry.
  - Qt tells when it has removed the C++ CuboidGeometry. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's CuboidGeometry that has no cute function yet,
    'generateCuboidGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside CuboidGeometry, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'CuboidGeometry::Status' of Qt, with the 4 names Qt gives in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside CuboidGeometry, each a class in here as in
  #  C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's CuboidGeometry::GeometryData: a plain Python object
    standing in front of one C++ CuboidGeometry::GeometryData.

    C++ hands a CuboidGeometry::GeometryData around as a copy, so every C++
    CuboidGeometry::GeometryData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's CuboidGeometry::GeometryData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    CuboidGeometry::GeometryData that Python can read are attributes, 4 in
    all: 'vertexData', 'indexData', 'boundsMin', 'boundsMax'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'CuboidGeometry::GeometryData::~GeometryData()': the destructor:
      Python removes its C++ CuboidGeometry::GeometryData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ CuboidGeometry::GeometryData is created at the first use, not
      by 'CuboidGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a CuboidGeometry::GeometryData back gives a copy the
      ritual made for Python, in a new cute CuboidGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'CuboidGeometry::GeometryData'

    #  Qt's '~CuboidGeometry::GeometryData()'. Naming it makes this a value
    #  class: Python owns every C++ CuboidGeometry::GeometryData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14CuboidGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's CuboidGeometry::GeometryData, each read and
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
      CuboidGeometry::GeometryData::vertexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      CuboidGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      CuboidGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_14CuboidGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      CuboidGeometry::GeometryData::indexData' in place: what it gives stands
      for the member itself, and a change made through it changes this
      CuboidGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      CuboidGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_14CuboidGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      CuboidGeometry::GeometryData::boundsMin' in place: what it gives stands
      for the member itself, and a change made through it changes this
      CuboidGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      CuboidGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_14CuboidGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      CuboidGeometry::GeometryData::boundsMax' in place: what it gives stands
      for the member itself, and a change made through it changes this
      CuboidGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      CuboidGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_14CuboidGeometry12GeometryData9boundsMax',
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
      CuboidGeometry::GeometryData::vertexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      CuboidGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_14CuboidGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      CuboidGeometry::GeometryData::indexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      CuboidGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_14CuboidGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      CuboidGeometry::GeometryData::boundsMin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      CuboidGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_14CuboidGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      CuboidGeometry::GeometryData::boundsMax'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      CuboidGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_14CuboidGeometry12GeometryData9boundsMax',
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
      Gives a new CuboidGeometry::GeometryData made by Qt's copy constructor:
      a C++ CuboidGeometry::GeometryData of its own, which Python owns,
      holding what this one holds.
      """
      return CuboidGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a CuboidGeometry::GeometryData whole."""
      return CuboidGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'CuboidGeometry::GeometryData::GeometryData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/cuboidgeometry-geometrydata.html#GeometryData
      """
      #  CuboidGeometry::GeometryData::GeometryData()
      self._noteCreation(
          CuboidGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN14CuboidGeometry12GeometryDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: CuboidGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'CuboidGeometry::GeometryData::GeometryData(const
      CuboidGeometry::GeometryData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/cuboidgeometry-geometrydata.html#GeometryData

      Parameters
      ----------

      other : CuboidGeometry.GeometryData
        Passed on as a value: Qt reads the C++ CuboidGeometry::GeometryData,
        which stays Python's own.
      """
      #  CuboidGeometry::GeometryData::GeometryData(const
      #      CuboidGeometry::GeometryData &other)
      self._noteCreation(
          CuboidGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN14CuboidGeometry12GeometryDataC1ERKS0_',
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
    Calls Qt's 'QString CuboidGeometry::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#tr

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
    #  QString CuboidGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN14CuboidGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(float, float, float, QSize, QSize, QSize)
  def generateCuboidGeometry(
      xExtent: float,
      yExtent: float,
      zExtent: float,
      yzMeshResolution: QSize,
      xzMeshResolution: QSize,
      xyMeshResolution: QSize,
  ) -> GeometryData:
    """
    Calls Qt's 'CuboidGeometry::GeometryData
    CuboidGeometry::generateCuboidGeometry(float xExtent, float yExtent,
    float zExtent, QSize yzMeshResolution, QSize xzMeshResolution, QSize
    xyMeshResolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#generateCuboidGeometry

    Parameters
    ----------

    xExtent : float
      Passed on as it is.

    yExtent : float
      Passed on as it is.

    zExtent : float
      Passed on as it is.

    yzMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    xzMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    xyMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    GeometryData
      A new cute CuboidGeometry::GeometryData around the copy Qt gave back.
      Python owns it.
    """
    #  CuboidGeometry::GeometryData
    #      CuboidGeometry::generateCuboidGeometry(float xExtent, float
    #      yExtent, float zExtent, QSize yzMeshResolution, QSize
    #      xzMeshResolution, QSize xyMeshResolution)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN14CuboidGeometry22generateCuboidGeometryEfff5QSizeS0_S0_',
        xExtent, yExtent, zExtent, CuteMixin._valueOf(yzMeshResolution),
        CuteMixin._valueOf(xzMeshResolution),
        CuteMixin._valueOf(xyMeshResolution),
    )
    return CuboidGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CuboidGeometry'
  #  The signals Qt declares in CuboidGeometry, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'xExtentChanged', 'yExtentChanged', 'zExtentChanged',
      'yzMeshResolutionChanged', 'xzMeshResolutionChanged',
      'xyMeshResolutionChanged', 'asynchronousChanged', 'statusChanged',
  )

  #  A C++ CuboidGeometry Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_CuboidGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CuboidGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_xExtent = Field()
  m_yExtent = Field()
  m_zExtent = Field()
  m_yzMeshResolution = Field()
  m_xzMeshResolution = Field()
  m_xyMeshResolution = Field()
  m_asynchronous = Field()
  m_status = Field()
  m_geometryUpdateRequested = Field()
  m_pendingAsyncUpdate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_xExtent.GET
  def _getM_xExtent(self) -> float:
    """
    Reads Qt's data member 'float CuboidGeometry::m_xExtent'.
    """
    #  reads the data member float CuboidGeometry::m_xExtent
    return self.uglySide.call('ritual_get_14CuboidGeometry9m_xExtent')

  @m_yExtent.GET
  def _getM_yExtent(self) -> float:
    """
    Reads Qt's data member 'float CuboidGeometry::m_yExtent'.
    """
    #  reads the data member float CuboidGeometry::m_yExtent
    return self.uglySide.call('ritual_get_14CuboidGeometry9m_yExtent')

  @m_zExtent.GET
  def _getM_zExtent(self) -> float:
    """
    Reads Qt's data member 'float CuboidGeometry::m_zExtent'.
    """
    #  reads the data member float CuboidGeometry::m_zExtent
    return self.uglySide.call('ritual_get_14CuboidGeometry9m_zExtent')

  @m_yzMeshResolution.GET
  def _getM_yzMeshResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize CuboidGeometry::m_yzMeshResolution' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CuboidGeometry. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize CuboidGeometry::m_yzMeshResolution
    address = self.uglySide.call(
        'ritual_get_14CuboidGeometry18m_yzMeshResolution',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_xzMeshResolution.GET
  def _getM_xzMeshResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize CuboidGeometry::m_xzMeshResolution' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CuboidGeometry. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize CuboidGeometry::m_xzMeshResolution
    address = self.uglySide.call(
        'ritual_get_14CuboidGeometry18m_xzMeshResolution',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_xyMeshResolution.GET
  def _getM_xyMeshResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize CuboidGeometry::m_xyMeshResolution' in
    place: what it gives stands for the member itself, and a change made
    through it changes this CuboidGeometry. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize CuboidGeometry::m_xyMeshResolution
    address = self.uglySide.call(
        'ritual_get_14CuboidGeometry18m_xyMeshResolution',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool CuboidGeometry::m_asynchronous'.
    """
    #  reads the data member bool CuboidGeometry::m_asynchronous
    return self.uglySide.call('ritual_get_14CuboidGeometry14m_asynchronous')

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'CuboidGeometry::Status CuboidGeometry::m_status'.
    """
    #  reads the data member Status CuboidGeometry::m_status
    return CuboidGeometry.Status(self.uglySide.call(
        'ritual_get_14CuboidGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool CuboidGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool CuboidGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_14CuboidGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool CuboidGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool CuboidGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_14CuboidGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *CuboidGeometry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *CuboidGeometry::metaObject() const
    address = self.uglySide.call('ritual_ZNK14CuboidGeometry10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def xExtent(self) -> float:
    """
    Calls Qt's 'float CuboidGeometry::xExtent() const'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#xExtent
    """
    #  float CuboidGeometry::xExtent() const
    return self.uglySide.call('ritual_ZNK14CuboidGeometry7xExtentEv')

  def yExtent(self) -> float:
    """
    Calls Qt's 'float CuboidGeometry::yExtent() const'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#yExtent
    """
    #  float CuboidGeometry::yExtent() const
    return self.uglySide.call('ritual_ZNK14CuboidGeometry7yExtentEv')

  def zExtent(self) -> float:
    """
    Calls Qt's 'float CuboidGeometry::zExtent() const'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#zExtent
    """
    #  float CuboidGeometry::zExtent() const
    return self.uglySide.call('ritual_ZNK14CuboidGeometry7zExtentEv')

  def yzMeshResolution(self) -> QSize:
    """
    Calls Qt's 'QSize CuboidGeometry::yzMeshResolution() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#yzMeshResolution

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize CuboidGeometry::yzMeshResolution() const
    address = self.uglySide.call(
        'ritual_ZNK14CuboidGeometry16yzMeshResolutionEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def xzMeshResolution(self) -> QSize:
    """
    Calls Qt's 'QSize CuboidGeometry::xzMeshResolution() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#xzMeshResolution

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize CuboidGeometry::xzMeshResolution() const
    address = self.uglySide.call(
        'ritual_ZNK14CuboidGeometry16xzMeshResolutionEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def xyMeshResolution(self) -> QSize:
    """
    Calls Qt's 'QSize CuboidGeometry::xyMeshResolution() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#xyMeshResolution

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize CuboidGeometry::xyMeshResolution() const
    address = self.uglySide.call(
        'ritual_ZNK14CuboidGeometry16xyMeshResolutionEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool CuboidGeometry::asynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#asynchronous
    """
    #  bool CuboidGeometry::asynchronous() const
    return self.uglySide.call('ritual_ZNK14CuboidGeometry12asynchronousEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status CuboidGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status CuboidGeometry::status() const
    return CuboidGeometry.Status(self.uglySide.call(
        'ritual_ZNK14CuboidGeometry6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_xExtent.SET
  def _setM_xExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'float CuboidGeometry::m_xExtent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xExtent', value, int, float)
    #  writes the data member float CuboidGeometry::m_xExtent
    self.uglySide.call('ritual_set_14CuboidGeometry9m_xExtent', value)

  @m_yExtent.SET
  def _setM_yExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'float CuboidGeometry::m_yExtent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_yExtent', value, int, float)
    #  writes the data member float CuboidGeometry::m_yExtent
    self.uglySide.call('ritual_set_14CuboidGeometry9m_yExtent', value)

  @m_zExtent.SET
  def _setM_zExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'float CuboidGeometry::m_zExtent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zExtent', value, int, float)
    #  writes the data member float CuboidGeometry::m_zExtent
    self.uglySide.call('ritual_set_14CuboidGeometry9m_zExtent', value)

  @m_yzMeshResolution.SET
  def _setM_yzMeshResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize CuboidGeometry::m_yzMeshResolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_yzMeshResolution', value, QSize)
    #  writes the data member QSize CuboidGeometry::m_yzMeshResolution
    self.uglySide.call(
        'ritual_set_14CuboidGeometry18m_yzMeshResolution',
        self._valueOf(value),
    )

  @m_xzMeshResolution.SET
  def _setM_xzMeshResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize CuboidGeometry::m_xzMeshResolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_xzMeshResolution', value, QSize)
    #  writes the data member QSize CuboidGeometry::m_xzMeshResolution
    self.uglySide.call(
        'ritual_set_14CuboidGeometry18m_xzMeshResolution',
        self._valueOf(value),
    )

  @m_xyMeshResolution.SET
  def _setM_xyMeshResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize CuboidGeometry::m_xyMeshResolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_xyMeshResolution', value, QSize)
    #  writes the data member QSize CuboidGeometry::m_xyMeshResolution
    self.uglySide.call(
        'ritual_set_14CuboidGeometry18m_xyMeshResolution',
        self._valueOf(value),
    )

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CuboidGeometry::m_asynchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool CuboidGeometry::m_asynchronous
    self.uglySide.call('ritual_set_14CuboidGeometry14m_asynchronous', value)

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'CuboidGeometry::Status
    CuboidGeometry::m_status'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, CuboidGeometry.Status):
      raise TypeException('m_status', value, CuboidGeometry.Status)
    #  writes the data member Status CuboidGeometry::m_status
    self.uglySide.call('ritual_set_14CuboidGeometry8m_status', value.value)

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CuboidGeometry::m_geometryUpdateRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool CuboidGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_14CuboidGeometry25m_geometryUpdateRequested', value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool CuboidGeometry::m_pendingAsyncUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool CuboidGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_14CuboidGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(float)
  def setXExtent(self, newXExtent: float) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setXExtent(float newXExtent)'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#setXExtent

    Parameters
    ----------

    newXExtent : float
      Passed on as it is.
    """
    #  void CuboidGeometry::setXExtent(float newXExtent)
    self.uglySide.call('ritual_ZN14CuboidGeometry10setXExtentEf', newXExtent)

  @overload(float)
  def setYExtent(self, newYExtent: float) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setYExtent(float newYExtent)'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#setYExtent

    Parameters
    ----------

    newYExtent : float
      Passed on as it is.
    """
    #  void CuboidGeometry::setYExtent(float newYExtent)
    self.uglySide.call('ritual_ZN14CuboidGeometry10setYExtentEf', newYExtent)

  @overload(float)
  def setZExtent(self, newZExtent: float) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setZExtent(float newZExtent)'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#setZExtent

    Parameters
    ----------

    newZExtent : float
      Passed on as it is.
    """
    #  void CuboidGeometry::setZExtent(float newZExtent)
    self.uglySide.call('ritual_ZN14CuboidGeometry10setZExtentEf', newZExtent)

  @overload(QSize)
  def setYzMeshResolution(self, newYzMeshResolution: QSize) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setYzMeshResolution(const QSize
    &newYzMeshResolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#setYzMeshResolution

    Parameters
    ----------

    newYzMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void CuboidGeometry::setYzMeshResolution(const QSize
    #      &newYzMeshResolution)
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry19setYzMeshResolutionERK5QSize',
        self._valueOf(newYzMeshResolution),
    )

  @overload(QSize)
  def setXzMeshResolution(self, newXzMeshResolution: QSize) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setXzMeshResolution(const QSize
    &newXzMeshResolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#setXzMeshResolution

    Parameters
    ----------

    newXzMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void CuboidGeometry::setXzMeshResolution(const QSize
    #      &newXzMeshResolution)
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry19setXzMeshResolutionERK5QSize',
        self._valueOf(newXzMeshResolution),
    )

  @overload(QSize)
  def setXyMeshResolution(self, newXyMeshResolution: QSize) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setXyMeshResolution(const QSize
    &newXyMeshResolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#setXyMeshResolution

    Parameters
    ----------

    newXyMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void CuboidGeometry::setXyMeshResolution(const QSize
    #      &newXyMeshResolution)
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry19setXyMeshResolutionERK5QSize',
        self._valueOf(newXyMeshResolution),
    )

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void CuboidGeometry::setAsynchronous(bool newAsynchronous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void CuboidGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry15setAsynchronousEb', newAsynchronous,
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
    'CuboidGeometry::CuboidGeometry(QQuick3DObject *parent)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#CuboidGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  CuboidGeometry::CuboidGeometry(QQuick3DObject *parent)
    self._noteCreation(CuboidGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN14CuboidGeometryC1EP14QQuick3DObject',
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
    Calls Qt's 'void CuboidGeometry::doUpdateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#doUpdateGeometry
    """
    #  void CuboidGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN14CuboidGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::requestFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#requestFinished
    """
    #  void CuboidGeometry::requestFinished()
    self.uglySide.call('ritual_ZN14CuboidGeometry15requestFinishedEv')

  def xExtentChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::xExtentChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#xExtentChanged
    """
    #  void CuboidGeometry::xExtentChanged()
    self.uglySide.call('ritual_ZN14CuboidGeometry14xExtentChangedEv')

  def yExtentChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::yExtentChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#yExtentChanged
    """
    #  void CuboidGeometry::yExtentChanged()
    self.uglySide.call('ritual_ZN14CuboidGeometry14yExtentChangedEv')

  def zExtentChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::zExtentChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#zExtentChanged
    """
    #  void CuboidGeometry::zExtentChanged()
    self.uglySide.call('ritual_ZN14CuboidGeometry14zExtentChangedEv')

  def yzMeshResolutionChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::yzMeshResolutionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#yzMeshResolutionChanged
    """
    #  void CuboidGeometry::yzMeshResolutionChanged()
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry23yzMeshResolutionChangedEv',
    )

  def xzMeshResolutionChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::xzMeshResolutionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#xzMeshResolutionChanged
    """
    #  void CuboidGeometry::xzMeshResolutionChanged()
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry23xzMeshResolutionChangedEv',
    )

  def xyMeshResolutionChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::xyMeshResolutionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#xyMeshResolutionChanged
    """
    #  void CuboidGeometry::xyMeshResolutionChanged()
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry23xyMeshResolutionChangedEv',
    )

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#asynchronousChanged
    """
    #  void CuboidGeometry::asynchronousChanged()
    self.uglySide.call('ritual_ZN14CuboidGeometry19asynchronousChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::statusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#statusChanged
    """
    #  void CuboidGeometry::statusChanged()
    self.uglySide.call('ritual_ZN14CuboidGeometry13statusChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void CuboidGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/cuboidgeometry.html#scheduleGeometryUpdate
    """
    #  void CuboidGeometry::scheduleGeometryUpdate()
    self.uglySide.call('ritual_ZN14CuboidGeometry22scheduleGeometryUpdateEv')

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void CuboidGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words: https://doc.qt.io/qt-6/cuboidgeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++ CuboidGeometry::GeometryData,
      which stays Python's own.
    """
    #  void CuboidGeometry::updateGeometry(const GeometryData &geometryData)
    self.uglySide.call(
        'ritual_ZN14CuboidGeometry14updateGeometryERKNS_12GeometryDataE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generateCuboidGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void
    CuboidGeometry::generateCuboidGeometryAsync(QPromise<CuboidGeometry::
    GeometryData> &promise, float xExtent, float yExtent, float zExtent,
    QSize yzMeshResolution, QSize xzMeshResolution, QSize xyMeshResolution)':
    names 'QPromise<CuboidGeometry::GeometryData>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'CuboidGeometry.generateCuboidGeometryAsync' has no cute function "
        "yet. Qt's 'void "
        "CuboidGeometry::generateCuboidGeometryAsync(QPromise<CuboidGeometry"
        "::GeometryData> &promise, float xExtent, float yExtent, float "
        "zExtent, QSize yzMeshResolution, QSize xzMeshResolution, QSize "
        "xyMeshResolution)': names "
        "'QPromise<CuboidGeometry::GeometryData>', which has no cute class "
        "yet.")
