"""
PlaneGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/planegeometry_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means PlaneGeometry to be private: it declares the class in a header it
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


class PlaneGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's PlaneGeometry: a plain Python object standing in
  front of one C++ PlaneGeometry.

  What exists
  -----------

  Every function of Qt's PlaneGeometry that has a ritual and that Python can
  call so far, 30 names in all: 'metaObject', 'tr', 'width', 'setWidth',
  'height', 'setHeight', 'meshResolution', 'setMeshResolution', 'plane',
  'setPlane', 'mirrored', 'setMirrored', 'asynchronous', 'setAsynchronous',
  'status', 'reversed', 'setReversed', 'doUpdateGeometry', 'requestFinished',
  'widthChanged', 'heightChanged', 'meshResolutionChanged', 'planeChanged',
  'mirroredChanged', 'asynchronousChanged', 'statusChanged',
  'reversedChanged', 'scheduleGeometryUpdate', 'updateGeometry',
  'generatePlaneGeometry'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's PlaneGeometry that Python can read are
  attributes, 10 in all: 'm_width', 'm_height', 'm_meshResolution',
  'm_plane', 'm_reversed', 'm_mirrored', 'm_asynchronous', 'm_status',
  'm_geometryUpdateRequested', 'm_pendingAsyncUpdate'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *PlaneGeometry::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int PlaneGeometry::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'PlaneGeometry::~PlaneGeometry()': the destructor: Python never
    removes a C++ PlaneGeometry.
  - Qt's 'void
    PlaneGeometry::generatePlaneGeometryAsync(QPromise<PlaneGeometry::
    GeometryData> &promise, float width, float height, QSize meshResolution,
    Plane plane, bool reversed, bool mirrored)': names
    'QPromise<PlaneGeometry::GeometryData>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 37 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ PlaneGeometry is created at the first use, not by
    'PlaneGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ PlaneGeometry.
  - Qt tells when it has removed the C++ PlaneGeometry. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's PlaneGeometry that has no cute function yet,
    'generatePlaneGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside PlaneGeometry, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Plane(CuteNum):
    """
    The enum 'PlaneGeometry::Plane' of Qt, with the 3 names Qt gives in it.
    """

    XY = Kee[int](0)
    XZ = Kee[int](1)
    ZY = Kee[int](2)

  class Status(CuteNum):
    """
    The enum 'PlaneGeometry::Status' of Qt, with the 4 names Qt gives in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside PlaneGeometry, each a class in here as in
  #  C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's PlaneGeometry::GeometryData: a plain Python object
    standing in front of one C++ PlaneGeometry::GeometryData.

    C++ hands a PlaneGeometry::GeometryData around as a copy, so every C++
    PlaneGeometry::GeometryData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's PlaneGeometry::GeometryData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    PlaneGeometry::GeometryData that Python can read are attributes, 4 in
    all: 'vertexData', 'indexData', 'boundsMin', 'boundsMax'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'PlaneGeometry::GeometryData::~GeometryData()': the destructor:
      Python removes its C++ PlaneGeometry::GeometryData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ PlaneGeometry::GeometryData is created at the first use, not by
      'PlaneGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a PlaneGeometry::GeometryData back gives a copy the
      ritual made for Python, in a new cute PlaneGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'PlaneGeometry::GeometryData'

    #  Qt's '~PlaneGeometry::GeometryData()'. Naming it makes this a value
    #  class: Python owns every C++ PlaneGeometry::GeometryData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13PlaneGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's PlaneGeometry::GeometryData, each read and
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
      PlaneGeometry::GeometryData::vertexData' in place: what it gives stands
      for the member itself, and a change made through it changes this
      PlaneGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      PlaneGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_13PlaneGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      PlaneGeometry::GeometryData::indexData' in place: what it gives stands
      for the member itself, and a change made through it changes this
      PlaneGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      PlaneGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_13PlaneGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      PlaneGeometry::GeometryData::boundsMin' in place: what it gives stands
      for the member itself, and a change made through it changes this
      PlaneGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      PlaneGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_13PlaneGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      PlaneGeometry::GeometryData::boundsMax' in place: what it gives stands
      for the member itself, and a change made through it changes this
      PlaneGeometry::GeometryData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      PlaneGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_13PlaneGeometry12GeometryData9boundsMax',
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
      PlaneGeometry::GeometryData::vertexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      PlaneGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_13PlaneGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      PlaneGeometry::GeometryData::indexData'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      PlaneGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_13PlaneGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      PlaneGeometry::GeometryData::boundsMin'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      PlaneGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_13PlaneGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      PlaneGeometry::GeometryData::boundsMax'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      PlaneGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_13PlaneGeometry12GeometryData9boundsMax',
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
      Gives a new PlaneGeometry::GeometryData made by Qt's copy constructor:
      a C++ PlaneGeometry::GeometryData of its own, which Python owns,
      holding what this one holds.
      """
      return PlaneGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a PlaneGeometry::GeometryData whole."""
      return PlaneGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'PlaneGeometry::GeometryData::GeometryData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/planegeometry-geometrydata.html#GeometryData
      """
      #  PlaneGeometry::GeometryData::GeometryData()
      self._noteCreation(
          PlaneGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN13PlaneGeometry12GeometryDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: PlaneGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'PlaneGeometry::GeometryData::GeometryData(const
      PlaneGeometry::GeometryData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/planegeometry-geometrydata.html#GeometryData

      Parameters
      ----------

      other : PlaneGeometry.GeometryData
        Passed on as a value: Qt reads the C++ PlaneGeometry::GeometryData,
        which stays Python's own.
      """
      #  PlaneGeometry::GeometryData::GeometryData(const
      #      PlaneGeometry::GeometryData &other)
      self._noteCreation(
          PlaneGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN13PlaneGeometry12GeometryDataC1ERKS0_',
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
    Calls Qt's 'QString PlaneGeometry::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#tr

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
    #  QString PlaneGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN13PlaneGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(float, float, QSize, Plane, bool, bool)
  def generatePlaneGeometry(
      width: float,
      height: float,
      meshResolution: QSize,
      plane: Plane,
      reversed: bool,
      mirrored: bool,
  ) -> GeometryData:
    """
    Calls Qt's 'PlaneGeometry::GeometryData
    PlaneGeometry::generatePlaneGeometry(float width, float height, QSize
    meshResolution, Plane plane, bool reversed, bool mirrored)'.

    Qt's own words:
    https://doc.qt.io/qt-6/planegeometry.html#generatePlaneGeometry

    Parameters
    ----------

    width : float
      Passed on as it is.

    height : float
      Passed on as it is.

    meshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    plane : Plane
      Passed on as its number.

    reversed : bool
      Passed on as it is.

    mirrored : bool
      Passed on as it is.

    Returns
    -------

    GeometryData
      A new cute PlaneGeometry::GeometryData around the copy Qt gave back.
      Python owns it.
    """
    #  PlaneGeometry::GeometryData PlaneGeometry::generatePlaneGeometry(float
    #      width, float height, QSize meshResolution, Plane plane, bool
    #      reversed, bool mirrored)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN13PlaneGeometry21generatePlaneGeometryEff5QSizeNS_5PlaneE'
        'bb',
        width, height, CuteMixin._valueOf(meshResolution), plane.value,
        reversed, mirrored,
    )
    return PlaneGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'PlaneGeometry'
  #  The signals Qt declares in PlaneGeometry, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'widthChanged', 'heightChanged', 'meshResolutionChanged',
      'planeChanged', 'mirroredChanged', 'asynchronousChanged',
      'statusChanged', 'reversedChanged',
  )

  #  A C++ PlaneGeometry Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_PlaneGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's PlaneGeometry, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_width = Field()
  m_height = Field()
  m_meshResolution = Field()
  m_plane = Field()
  m_reversed = Field()
  m_mirrored = Field()
  m_asynchronous = Field()
  m_status = Field()
  m_geometryUpdateRequested = Field()
  m_pendingAsyncUpdate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_width.GET
  def _getM_width(self) -> float:
    """
    Reads Qt's data member 'float PlaneGeometry::m_width'.
    """
    #  reads the data member float PlaneGeometry::m_width
    return self.uglySide.call('ritual_get_13PlaneGeometry7m_width')

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'float PlaneGeometry::m_height'.
    """
    #  reads the data member float PlaneGeometry::m_height
    return self.uglySide.call('ritual_get_13PlaneGeometry8m_height')

  @m_meshResolution.GET
  def _getM_meshResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize PlaneGeometry::m_meshResolution' in place:
    what it gives stands for the member itself, and a change made through it
    changes this PlaneGeometry. It keeps this object alive while it is held.
    """
    #  reads the data member QSize PlaneGeometry::m_meshResolution
    address = self.uglySide.call(
        'ritual_get_13PlaneGeometry16m_meshResolution',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_plane.GET
  def _getM_plane(self) -> Plane:
    """
    Reads Qt's data member 'PlaneGeometry::Plane PlaneGeometry::m_plane'.
    """
    #  reads the data member Plane PlaneGeometry::m_plane
    return PlaneGeometry.Plane(self.uglySide.call(
        'ritual_get_13PlaneGeometry7m_plane',
    ))

  @m_reversed.GET
  def _getM_reversed(self) -> bool:
    """
    Reads Qt's data member 'bool PlaneGeometry::m_reversed'.
    """
    #  reads the data member bool PlaneGeometry::m_reversed
    return self.uglySide.call('ritual_get_13PlaneGeometry10m_reversed')

  @m_mirrored.GET
  def _getM_mirrored(self) -> bool:
    """
    Reads Qt's data member 'bool PlaneGeometry::m_mirrored'.
    """
    #  reads the data member bool PlaneGeometry::m_mirrored
    return self.uglySide.call('ritual_get_13PlaneGeometry10m_mirrored')

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool PlaneGeometry::m_asynchronous'.
    """
    #  reads the data member bool PlaneGeometry::m_asynchronous
    return self.uglySide.call('ritual_get_13PlaneGeometry14m_asynchronous')

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'PlaneGeometry::Status PlaneGeometry::m_status'.
    """
    #  reads the data member Status PlaneGeometry::m_status
    return PlaneGeometry.Status(self.uglySide.call(
        'ritual_get_13PlaneGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool PlaneGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool PlaneGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_13PlaneGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool PlaneGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool PlaneGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_13PlaneGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *PlaneGeometry::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *PlaneGeometry::metaObject() const
    address = self.uglySide.call('ritual_ZNK13PlaneGeometry10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def width(self) -> float:
    """
    Calls Qt's 'float PlaneGeometry::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#width
    """
    #  float PlaneGeometry::width() const
    return self.uglySide.call('ritual_ZNK13PlaneGeometry5widthEv')

  def height(self) -> float:
    """
    Calls Qt's 'float PlaneGeometry::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#height
    """
    #  float PlaneGeometry::height() const
    return self.uglySide.call('ritual_ZNK13PlaneGeometry6heightEv')

  def meshResolution(self) -> QSize:
    """
    Calls Qt's 'QSize PlaneGeometry::meshResolution() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#meshResolution

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize PlaneGeometry::meshResolution() const
    address = self.uglySide.call(
        'ritual_ZNK13PlaneGeometry14meshResolutionEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def plane(self) -> Plane:
    """
    Calls Qt's 'Plane PlaneGeometry::plane() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#plane

    Returns
    -------

    Plane
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Plane(number)' gives.
    """
    #  Plane PlaneGeometry::plane() const
    return PlaneGeometry.Plane(self.uglySide.call(
        'ritual_ZNK13PlaneGeometry5planeEv',
    ))

  def mirrored(self) -> bool:
    """
    Calls Qt's 'bool PlaneGeometry::mirrored() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#mirrored
    """
    #  bool PlaneGeometry::mirrored() const
    return self.uglySide.call('ritual_ZNK13PlaneGeometry8mirroredEv')

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool PlaneGeometry::asynchronous() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#asynchronous
    """
    #  bool PlaneGeometry::asynchronous() const
    return self.uglySide.call('ritual_ZNK13PlaneGeometry12asynchronousEv')

  def status(self) -> Status:
    """
    Calls Qt's 'Status PlaneGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status PlaneGeometry::status() const
    return PlaneGeometry.Status(self.uglySide.call(
        'ritual_ZNK13PlaneGeometry6statusEv',
    ))

  def reversed(self) -> bool:
    """
    Calls Qt's 'bool PlaneGeometry::reversed() const'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#reversed
    """
    #  bool PlaneGeometry::reversed() const
    return self.uglySide.call('ritual_ZNK13PlaneGeometry8reversedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_width.SET
  def _setM_width(self, value: float) -> None:
    """
    Writes Qt's data member 'float PlaneGeometry::m_width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_width', value, int, float)
    #  writes the data member float PlaneGeometry::m_width
    self.uglySide.call('ritual_set_13PlaneGeometry7m_width', value)

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'float PlaneGeometry::m_height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member float PlaneGeometry::m_height
    self.uglySide.call('ritual_set_13PlaneGeometry8m_height', value)

  @m_meshResolution.SET
  def _setM_meshResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize PlaneGeometry::m_meshResolution'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_meshResolution', value, QSize)
    #  writes the data member QSize PlaneGeometry::m_meshResolution
    self.uglySide.call(
        'ritual_set_13PlaneGeometry16m_meshResolution', self._valueOf(value),
    )

  @m_plane.SET
  def _setM_plane(self, value: Plane) -> None:
    """
    Writes Qt's data member 'PlaneGeometry::Plane PlaneGeometry::m_plane'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, PlaneGeometry.Plane):
      raise TypeException('m_plane', value, PlaneGeometry.Plane)
    #  writes the data member Plane PlaneGeometry::m_plane
    self.uglySide.call('ritual_set_13PlaneGeometry7m_plane', value.value)

  @m_reversed.SET
  def _setM_reversed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PlaneGeometry::m_reversed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reversed', value, bool)
    #  writes the data member bool PlaneGeometry::m_reversed
    self.uglySide.call('ritual_set_13PlaneGeometry10m_reversed', value)

  @m_mirrored.SET
  def _setM_mirrored(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PlaneGeometry::m_mirrored'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrored', value, bool)
    #  writes the data member bool PlaneGeometry::m_mirrored
    self.uglySide.call('ritual_set_13PlaneGeometry10m_mirrored', value)

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PlaneGeometry::m_asynchronous'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool PlaneGeometry::m_asynchronous
    self.uglySide.call('ritual_set_13PlaneGeometry14m_asynchronous', value)

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'PlaneGeometry::Status PlaneGeometry::m_status'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, PlaneGeometry.Status):
      raise TypeException('m_status', value, PlaneGeometry.Status)
    #  writes the data member Status PlaneGeometry::m_status
    self.uglySide.call('ritual_set_13PlaneGeometry8m_status', value.value)

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PlaneGeometry::m_geometryUpdateRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool PlaneGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_13PlaneGeometry25m_geometryUpdateRequested', value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool PlaneGeometry::m_pendingAsyncUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool PlaneGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_13PlaneGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(float)
  def setWidth(self, newWidth: float) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setWidth(float newWidth)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#setWidth

    Parameters
    ----------

    newWidth : float
      Passed on as it is.
    """
    #  void PlaneGeometry::setWidth(float newWidth)
    self.uglySide.call('ritual_ZN13PlaneGeometry8setWidthEf', newWidth)

  @overload(float)
  def setHeight(self, newHeight: float) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setHeight(float newHeight)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#setHeight

    Parameters
    ----------

    newHeight : float
      Passed on as it is.
    """
    #  void PlaneGeometry::setHeight(float newHeight)
    self.uglySide.call('ritual_ZN13PlaneGeometry9setHeightEf', newHeight)

  @overload(QSize)
  def setMeshResolution(self, newMeshResolution: QSize) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setMeshResolution(const QSize
    &newMeshResolution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/planegeometry.html#setMeshResolution

    Parameters
    ----------

    newMeshResolution : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void PlaneGeometry::setMeshResolution(const QSize &newMeshResolution)
    self.uglySide.call(
        'ritual_ZN13PlaneGeometry17setMeshResolutionERK5QSize',
        self._valueOf(newMeshResolution),
    )

  @overload(Plane)
  def setPlane(self, newPlane: Plane) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setPlane(Plane newPlane)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#setPlane

    Parameters
    ----------

    newPlane : Plane
      Passed on as its number.
    """
    #  void PlaneGeometry::setPlane(Plane newPlane)
    self.uglySide.call(
        'ritual_ZN13PlaneGeometry8setPlaneENS_5PlaneE', newPlane.value,
    )

  @overload(bool)
  def setMirrored(self, newMirrored: bool) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setMirrored(bool newMirrored)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#setMirrored

    Parameters
    ----------

    newMirrored : bool
      Passed on as it is.
    """
    #  void PlaneGeometry::setMirrored(bool newMirrored)
    self.uglySide.call(
        'ritual_ZN13PlaneGeometry11setMirroredEb', newMirrored,
    )

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setAsynchronous(bool newAsynchronous)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void PlaneGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN13PlaneGeometry15setAsynchronousEb', newAsynchronous,
    )

  @overload(bool)
  def setReversed(self, newReversed: bool) -> None:
    """
    Calls Qt's 'void PlaneGeometry::setReversed(bool newReversed)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#setReversed

    Parameters
    ----------

    newReversed : bool
      Passed on as it is.
    """
    #  void PlaneGeometry::setReversed(bool newReversed)
    self.uglySide.call(
        'ritual_ZN13PlaneGeometry11setReversedEb', newReversed,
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
    'PlaneGeometry::PlaneGeometry(QQuick3DObject *parent)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#PlaneGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  PlaneGeometry::PlaneGeometry(QQuick3DObject *parent)
    self._noteCreation(PlaneGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN13PlaneGeometryC1EP14QQuick3DObject',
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
    Calls Qt's 'void PlaneGeometry::doUpdateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/planegeometry.html#doUpdateGeometry
    """
    #  void PlaneGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN13PlaneGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::requestFinished()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#requestFinished
    """
    #  void PlaneGeometry::requestFinished()
    self.uglySide.call('ritual_ZN13PlaneGeometry15requestFinishedEv')

  def widthChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::widthChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#widthChanged
    """
    #  void PlaneGeometry::widthChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry12widthChangedEv')

  def heightChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::heightChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#heightChanged
    """
    #  void PlaneGeometry::heightChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry13heightChangedEv')

  def meshResolutionChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::meshResolutionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/planegeometry.html#meshResolutionChanged
    """
    #  void PlaneGeometry::meshResolutionChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry21meshResolutionChangedEv')

  def planeChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::planeChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#planeChanged
    """
    #  void PlaneGeometry::planeChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry12planeChangedEv')

  def mirroredChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::mirroredChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#mirroredChanged
    """
    #  void PlaneGeometry::mirroredChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry15mirroredChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/planegeometry.html#asynchronousChanged
    """
    #  void PlaneGeometry::asynchronousChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry19asynchronousChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::statusChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#statusChanged
    """
    #  void PlaneGeometry::statusChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry13statusChangedEv')

  def reversedChanged(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::reversedChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#reversedChanged
    """
    #  void PlaneGeometry::reversedChanged()
    self.uglySide.call('ritual_ZN13PlaneGeometry15reversedChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void PlaneGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/planegeometry.html#scheduleGeometryUpdate
    """
    #  void PlaneGeometry::scheduleGeometryUpdate()
    self.uglySide.call('ritual_ZN13PlaneGeometry22scheduleGeometryUpdateEv')

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void PlaneGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words: https://doc.qt.io/qt-6/planegeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++ PlaneGeometry::GeometryData,
      which stays Python's own.
    """
    #  void PlaneGeometry::updateGeometry(const GeometryData &geometryData)
    self.uglySide.call(
        'ritual_ZN13PlaneGeometry14updateGeometryERKNS_12GeometryDataE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generatePlaneGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void
    PlaneGeometry::generatePlaneGeometryAsync(QPromise<PlaneGeometry::
    GeometryData> &promise, float width, float height, QSize meshResolution,
    Plane plane, bool reversed, bool mirrored)': names
    'QPromise<PlaneGeometry::GeometryData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'PlaneGeometry.generatePlaneGeometryAsync' has no cute function "
        "yet. Qt's 'void "
        "PlaneGeometry::generatePlaneGeometryAsync(QPromise<PlaneGeometry::G"
        "eometryData> &promise, float width, float height, QSize "
        "meshResolution, Plane plane, bool reversed, bool mirrored)': names "
        "'QPromise<PlaneGeometry::GeometryData>', which has no cute class "
        "yet.")
