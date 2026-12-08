"""
ExtrudedTextGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/extrudedtextgeometry_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ExtrudedTextGeometry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from ..QtGui import QFont
  from ..QtQuick3D import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QQuick3DObject = WAIT['QQuick3DObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ExtrudedTextGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ExtrudedTextGeometry: a plain Python object standing
  in front of one C++ ExtrudedTextGeometry.

  What exists
  -----------

  Every function of Qt's ExtrudedTextGeometry that has a ritual and that
  Python can call so far, 24 names in all: 'metaObject', 'tr', 'text',
  'setText', 'font', 'setFont', 'depth', 'setDepth', 'scale', 'setScale',
  'asynchronous', 'setAsynchronous', 'status', 'doUpdateGeometry',
  'requestFinished', 'textChanged', 'fontChanged', 'depthChanged',
  'scaleChanged', 'asynchronousChanged', 'statusChanged',
  'scheduleGeometryUpdate', 'updateGeometry', 'generateExtrudedTextGeometry'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's ExtrudedTextGeometry that Python can read are attributes, 8 in all:
  'm_text', 'm_font', 'm_depth', 'm_scale', 'm_asynchronous', 'm_status',
  'm_geometryUpdateRequested', 'm_pendingAsyncUpdate'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ExtrudedTextGeometry::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int ExtrudedTextGeometry::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'ExtrudedTextGeometry::~ExtrudedTextGeometry()': the destructor:
    Python never removes a C++ ExtrudedTextGeometry.
  - Qt's 'void ExtrudedTextGeometry::generateExtrudedTextGeometryAsync(
    QPromise<ExtrudedTextGeometry::GeometryData> &promise, const QString
    &text, const QFont &font, float depth, float scale)': names
    'QPromise<ExtrudedTextGeometry::GeometryData>', which has no cute class
    yet.

  What has no ritual
  ------------------

  2 of the 31 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ExtrudedTextGeometry is created at the first use, not by
    'ExtrudedTextGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ExtrudedTextGeometry.
  - Qt tells when it has removed the C++ ExtrudedTextGeometry. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's ExtrudedTextGeometry that has no cute function yet,
    'generateExtrudedTextGeometryAsync', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside ExtrudedTextGeometry, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'ExtrudedTextGeometry::Status' of Qt, with the 4 names Qt gives
    in it.
    """

    Null = Kee[int](0)
    Ready = Kee[int](1)
    Loading = Kee[int](2)
    Error = Kee[int](3)

  #  The classes Qt writes inside ExtrudedTextGeometry, each a class in here
  #  as in C++.

  class GeometryData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's ExtrudedTextGeometry::GeometryData: a plain Python
    object standing in front of one C++ ExtrudedTextGeometry::GeometryData.

    C++ hands a ExtrudedTextGeometry::GeometryData around as a copy, so every
    C++ ExtrudedTextGeometry::GeometryData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's ExtrudedTextGeometry::GeometryData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    ExtrudedTextGeometry::GeometryData that Python can read are attributes, 4
    in all: 'vertexData', 'indexData', 'boundsMin', 'boundsMax'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ExtrudedTextGeometry::GeometryData::~GeometryData()': the
      destructor: Python removes its C++ ExtrudedTextGeometry::GeometryData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ ExtrudedTextGeometry::GeometryData is created at the first use,
      not by 'ExtrudedTextGeometry::GeometryData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a ExtrudedTextGeometry::GeometryData back gives a
      copy the ritual made for Python, in a new cute
      ExtrudedTextGeometry::GeometryData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'ExtrudedTextGeometry::GeometryData'

    #  Qt's '~ExtrudedTextGeometry::GeometryData()'. Naming it makes this a
    #  value class: Python owns every C++ ExtrudedTextGeometry::GeometryData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20ExtrudedTextGeometry12GeometryDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's ExtrudedTextGeometry::GeometryData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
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
      ExtrudedTextGeometry::GeometryData::vertexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      ExtrudedTextGeometry::GeometryData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      ExtrudedTextGeometry::GeometryData::vertexData
      address = self.uglySide.call(
          'ritual_get_20ExtrudedTextGeometry12GeometryData10vertexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @indexData.GET
    def _getIndexData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      ExtrudedTextGeometry::GeometryData::indexData' in place: what it gives
      stands for the member itself, and a change made through it changes this
      ExtrudedTextGeometry::GeometryData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      ExtrudedTextGeometry::GeometryData::indexData
      address = self.uglySide.call(
          'ritual_get_20ExtrudedTextGeometry12GeometryData9indexData',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      ExtrudedTextGeometry::GeometryData::boundsMin' in place: what it gives
      stands for the member itself, and a change made through it changes this
      ExtrudedTextGeometry::GeometryData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      ExtrudedTextGeometry::GeometryData::boundsMin
      address = self.uglySide.call(
          'ritual_get_20ExtrudedTextGeometry12GeometryData9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      ExtrudedTextGeometry::GeometryData::boundsMax' in place: what it gives
      stands for the member itself, and a change made through it changes this
      ExtrudedTextGeometry::GeometryData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVector3D
      #      ExtrudedTextGeometry::GeometryData::boundsMax
      address = self.uglySide.call(
          'ritual_get_20ExtrudedTextGeometry12GeometryData9boundsMax',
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
      ExtrudedTextGeometry::GeometryData::vertexData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('vertexData', value, QByteArray)
      #  writes the data member QByteArray
      #      ExtrudedTextGeometry::GeometryData::vertexData
      self.uglySide.call(
          'ritual_set_20ExtrudedTextGeometry12GeometryData10vertexData',
          self._valueOf(value),
      )

    @indexData.SET
    def _setIndexData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      ExtrudedTextGeometry::GeometryData::indexData'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('indexData', value, QByteArray)
      #  writes the data member QByteArray
      #      ExtrudedTextGeometry::GeometryData::indexData
      self.uglySide.call(
          'ritual_set_20ExtrudedTextGeometry12GeometryData9indexData',
          self._valueOf(value),
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      ExtrudedTextGeometry::GeometryData::boundsMin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      ExtrudedTextGeometry::GeometryData::boundsMin
      self.uglySide.call(
          'ritual_set_20ExtrudedTextGeometry12GeometryData9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      ExtrudedTextGeometry::GeometryData::boundsMax'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      ExtrudedTextGeometry::GeometryData::boundsMax
      self.uglySide.call(
          'ritual_set_20ExtrudedTextGeometry12GeometryData9boundsMax',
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
      Gives a new ExtrudedTextGeometry::GeometryData made by Qt's copy
      constructor: a C++ ExtrudedTextGeometry::GeometryData of its own, which
      Python owns, holding what this one holds.
      """
      return ExtrudedTextGeometry.GeometryData(self)

    def __deepcopy__(self, memo: dict) -> GeometryData:
      """As '__copy__': C++ copies a ExtrudedTextGeometry::GeometryData whole."""
      return ExtrudedTextGeometry.GeometryData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'ExtrudedTextGeometry::GeometryData::GeometryData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/extrudedtextgeometry-geometrydata.html
      """
      #  ExtrudedTextGeometry::GeometryData::GeometryData()
      self._noteCreation(
          ExtrudedTextGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN20ExtrudedTextGeometry12GeometryDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: ExtrudedTextGeometry.GeometryData) -> None:
      """
      Notes what was given, for Qt's
      'ExtrudedTextGeometry::GeometryData::GeometryData(const
      ExtrudedTextGeometry::GeometryData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/extrudedtextgeometry-geometrydata.html

      Parameters
      ----------

      other : ExtrudedTextGeometry.GeometryData
        Passed on as a value: Qt reads the C++
        ExtrudedTextGeometry::GeometryData, which stays Python's own.
      """
      #  ExtrudedTextGeometry::GeometryData::GeometryData(const
      #      ExtrudedTextGeometry::GeometryData &other)
      self._noteCreation(
          ExtrudedTextGeometry.GeometryData, lambda: Rituals.callFrom(
              'QtQuick3DHelpers',
              'ritual_ZN20ExtrudedTextGeometry12GeometryDataC1ERKS0_',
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
    Calls Qt's 'QString ExtrudedTextGeometry::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#tr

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
    #  QString ExtrudedTextGeometry::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN20ExtrudedTextGeometry2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str, QFont, float, float)
  def generateExtrudedTextGeometry(
      text: str,
      font: QFont,
      depth: float,
      scale: float,
  ) -> GeometryData:
    """
    Calls Qt's 'ExtrudedTextGeometry::GeometryData
    ExtrudedTextGeometry::generateExtrudedTextGeometry(const QString &text,
    const QFont &font, float depth, float scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    depth : float
      Passed on as it is.

    scale : float
      Passed on as it is.

    Returns
    -------

    GeometryData
      A new cute ExtrudedTextGeometry::GeometryData around the copy Qt gave
      back. Python owns it.
    """
    #  ExtrudedTextGeometry::GeometryData
    #      ExtrudedTextGeometry::generateExtrudedTextGeometry(const QString
    #      &text, const QFont &font, float depth, float scale)
    address = Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN20ExtrudedTextGeometry28generateExtrudedTextGeometryERK7Q'
        'StringRK5QFontff',
        text, CuteMixin._valueOf(font), depth, scale,
    )
    return ExtrudedTextGeometry.GeometryData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ExtrudedTextGeometry'
  #  The signals Qt declares in ExtrudedTextGeometry, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'textChanged', 'fontChanged', 'depthChanged', 'scaleChanged',
      'asynchronousChanged', 'statusChanged',
  )

  #  A C++ ExtrudedTextGeometry Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ExtrudedTextGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ExtrudedTextGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_text = Field()
  m_font = Field()
  m_depth = Field()
  m_scale = Field()
  m_asynchronous = Field()
  m_status = Field()
  m_geometryUpdateRequested = Field()
  m_pendingAsyncUpdate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString ExtrudedTextGeometry::m_text'.
    """
    #  reads the data member QString ExtrudedTextGeometry::m_text
    return self.uglySide.call('ritual_get_20ExtrudedTextGeometry6m_text')

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont ExtrudedTextGeometry::m_font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this ExtrudedTextGeometry. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont ExtrudedTextGeometry::m_font
    address = self.uglySide.call('ritual_get_20ExtrudedTextGeometry6m_font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_depth.GET
  def _getM_depth(self) -> float:
    """
    Reads Qt's data member 'float ExtrudedTextGeometry::m_depth'.
    """
    #  reads the data member float ExtrudedTextGeometry::m_depth
    return self.uglySide.call('ritual_get_20ExtrudedTextGeometry7m_depth')

  @m_scale.GET
  def _getM_scale(self) -> float:
    """
    Reads Qt's data member 'float ExtrudedTextGeometry::m_scale'.
    """
    #  reads the data member float ExtrudedTextGeometry::m_scale
    return self.uglySide.call('ritual_get_20ExtrudedTextGeometry7m_scale')

  @m_asynchronous.GET
  def _getM_asynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool ExtrudedTextGeometry::m_asynchronous'.
    """
    #  reads the data member bool ExtrudedTextGeometry::m_asynchronous
    return self.uglySide.call(
        'ritual_get_20ExtrudedTextGeometry14m_asynchronous',
    )

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'ExtrudedTextGeometry::Status
    ExtrudedTextGeometry::m_status'.
    """
    #  reads the data member Status ExtrudedTextGeometry::m_status
    return ExtrudedTextGeometry.Status(self.uglySide.call(
        'ritual_get_20ExtrudedTextGeometry8m_status',
    ))

  @m_geometryUpdateRequested.GET
  def _getM_geometryUpdateRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    ExtrudedTextGeometry::m_geometryUpdateRequested'.
    """
    #  reads the data member bool
    #      ExtrudedTextGeometry::m_geometryUpdateRequested
    return self.uglySide.call(
        'ritual_get_20ExtrudedTextGeometry25m_geometryUpdateRequested',
    )

  @m_pendingAsyncUpdate.GET
  def _getM_pendingAsyncUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool ExtrudedTextGeometry::m_pendingAsyncUpdate'.
    """
    #  reads the data member bool ExtrudedTextGeometry::m_pendingAsyncUpdate
    return self.uglySide.call(
        'ritual_get_20ExtrudedTextGeometry20m_pendingAsyncUpdate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ExtrudedTextGeometry::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ExtrudedTextGeometry::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20ExtrudedTextGeometry10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString ExtrudedTextGeometry::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString ExtrudedTextGeometry::text() const
    return self.uglySide.call('ritual_ZNK20ExtrudedTextGeometry4textEv')

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont ExtrudedTextGeometry::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont ExtrudedTextGeometry::font() const
    address = self.uglySide.call('ritual_ZNK20ExtrudedTextGeometry4fontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def depth(self) -> float:
    """
    Calls Qt's 'float ExtrudedTextGeometry::depth() const'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#depth
    """
    #  float ExtrudedTextGeometry::depth() const
    return self.uglySide.call('ritual_ZNK20ExtrudedTextGeometry5depthEv')

  def scale(self) -> float:
    """
    Calls Qt's 'float ExtrudedTextGeometry::scale() const'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#scale
    """
    #  float ExtrudedTextGeometry::scale() const
    return self.uglySide.call('ritual_ZNK20ExtrudedTextGeometry5scaleEv')

  def asynchronous(self) -> bool:
    """
    Calls Qt's 'bool ExtrudedTextGeometry::asynchronous() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#asynchronous
    """
    #  bool ExtrudedTextGeometry::asynchronous() const
    return self.uglySide.call(
        'ritual_ZNK20ExtrudedTextGeometry12asynchronousEv',
    )

  def status(self) -> Status:
    """
    Calls Qt's 'Status ExtrudedTextGeometry::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status ExtrudedTextGeometry::status() const
    return ExtrudedTextGeometry.Status(self.uglySide.call(
        'ritual_ZNK20ExtrudedTextGeometry6statusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ExtrudedTextGeometry::m_text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString ExtrudedTextGeometry::m_text
    self.uglySide.call('ritual_set_20ExtrudedTextGeometry6m_text', value)

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont ExtrudedTextGeometry::m_font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont ExtrudedTextGeometry::m_font
    self.uglySide.call(
        'ritual_set_20ExtrudedTextGeometry6m_font', self._valueOf(value),
    )

  @m_depth.SET
  def _setM_depth(self, value: float) -> None:
    """
    Writes Qt's data member 'float ExtrudedTextGeometry::m_depth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_depth', value, int, float)
    #  writes the data member float ExtrudedTextGeometry::m_depth
    self.uglySide.call('ritual_set_20ExtrudedTextGeometry7m_depth', value)

  @m_scale.SET
  def _setM_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'float ExtrudedTextGeometry::m_scale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scale', value, int, float)
    #  writes the data member float ExtrudedTextGeometry::m_scale
    self.uglySide.call('ritual_set_20ExtrudedTextGeometry7m_scale', value)

  @m_asynchronous.SET
  def _setM_asynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ExtrudedTextGeometry::m_asynchronous'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_asynchronous', value, bool)
    #  writes the data member bool ExtrudedTextGeometry::m_asynchronous
    self.uglySide.call(
        'ritual_set_20ExtrudedTextGeometry14m_asynchronous', value,
    )

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'ExtrudedTextGeometry::Status
    ExtrudedTextGeometry::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, ExtrudedTextGeometry.Status):
      raise TypeException('m_status', value, ExtrudedTextGeometry.Status)
    #  writes the data member Status ExtrudedTextGeometry::m_status
    self.uglySide.call(
        'ritual_set_20ExtrudedTextGeometry8m_status', value.value,
    )

  @m_geometryUpdateRequested.SET
  def _setM_geometryUpdateRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ExtrudedTextGeometry::m_geometryUpdateRequested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryUpdateRequested', value, bool)
    #  writes the data member bool
    #      ExtrudedTextGeometry::m_geometryUpdateRequested
    self.uglySide.call(
        'ritual_set_20ExtrudedTextGeometry25m_geometryUpdateRequested',
        value,
    )

  @m_pendingAsyncUpdate.SET
  def _setM_pendingAsyncUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ExtrudedTextGeometry::m_pendingAsyncUpdate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pendingAsyncUpdate', value, bool)
    #  writes the data member bool ExtrudedTextGeometry::m_pendingAsyncUpdate
    self.uglySide.call(
        'ritual_set_20ExtrudedTextGeometry20m_pendingAsyncUpdate', value,
    )

  @overload(str)
  def setText(self, newText: str) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::setText(const QString &newText)'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#setText

    Parameters
    ----------

    newText : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void ExtrudedTextGeometry::setText(const QString &newText)
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry7setTextERK7QString', newText,
    )

  @overload(QFont)
  def setFont(self, newFont: QFont) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::setFont(const QFont &newFont)'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#setFont

    Parameters
    ----------

    newFont : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void ExtrudedTextGeometry::setFont(const QFont &newFont)
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry7setFontERK5QFont',
        self._valueOf(newFont),
    )

  @overload(float)
  def setDepth(self, newDepth: float) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::setDepth(float newDepth)'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#setDepth

    Parameters
    ----------

    newDepth : float
      Passed on as it is.
    """
    #  void ExtrudedTextGeometry::setDepth(float newDepth)
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry8setDepthEf', newDepth,
    )

  @overload(float)
  def setScale(self, newScale: float) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::setScale(float newScale)'.

    Qt's own words: https://doc.qt.io/qt-6/extrudedtextgeometry.html#setScale

    Parameters
    ----------

    newScale : float
      Passed on as it is.
    """
    #  void ExtrudedTextGeometry::setScale(float newScale)
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry8setScaleEf', newScale,
    )

  @overload(bool)
  def setAsynchronous(self, newAsynchronous: bool) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::setAsynchronous(bool
    newAsynchronous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#setAsynchronous

    Parameters
    ----------

    newAsynchronous : bool
      Passed on as it is.
    """
    #  void ExtrudedTextGeometry::setAsynchronous(bool newAsynchronous)
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry15setAsynchronousEb',
        newAsynchronous,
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
    'ExtrudedTextGeometry::ExtrudedTextGeometry(QQuick3DObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#ExtrudedTextGeometry

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  ExtrudedTextGeometry::ExtrudedTextGeometry(QQuick3DObject *parent)
    self._noteCreation(ExtrudedTextGeometry, lambda: Rituals.callFrom(
        'QtQuick3DHelpers',
        'ritual_ZN20ExtrudedTextGeometryC1EP14QQuick3DObject',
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
    Calls Qt's 'void ExtrudedTextGeometry::doUpdateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#doUpdateGeometry
    """
    #  void ExtrudedTextGeometry::doUpdateGeometry()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry16doUpdateGeometryEv')

  def requestFinished(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::requestFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#requestFinished
    """
    #  void ExtrudedTextGeometry::requestFinished()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry15requestFinishedEv')

  def textChanged(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::textChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#textChanged
    """
    #  void ExtrudedTextGeometry::textChanged()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry11textChangedEv')

  def fontChanged(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::fontChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#fontChanged
    """
    #  void ExtrudedTextGeometry::fontChanged()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry11fontChangedEv')

  def depthChanged(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::depthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#depthChanged
    """
    #  void ExtrudedTextGeometry::depthChanged()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry12depthChangedEv')

  def scaleChanged(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::scaleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#scaleChanged
    """
    #  void ExtrudedTextGeometry::scaleChanged()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry12scaleChangedEv')

  def asynchronousChanged(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::asynchronousChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#asynchronousChanged
    """
    #  void ExtrudedTextGeometry::asynchronousChanged()
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry19asynchronousChangedEv',
    )

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::statusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#statusChanged
    """
    #  void ExtrudedTextGeometry::statusChanged()
    self.uglySide.call('ritual_ZN20ExtrudedTextGeometry13statusChangedEv')

  def scheduleGeometryUpdate(self) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::scheduleGeometryUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#scheduleGeometryUpdate
    """
    #  void ExtrudedTextGeometry::scheduleGeometryUpdate()
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry22scheduleGeometryUpdateEv',
    )

  @overload(GeometryData)
  def updateGeometry(self, geometryData: GeometryData) -> None:
    """
    Calls Qt's 'void ExtrudedTextGeometry::updateGeometry(const GeometryData
    &geometryData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/extrudedtextgeometry.html#updateGeometry

    Parameters
    ----------

    geometryData : GeometryData
      Passed on as a value: Qt reads the C++
      ExtrudedTextGeometry::GeometryData, which stays Python's own.
    """
    #  void ExtrudedTextGeometry::updateGeometry(const GeometryData
    #      &geometryData)
    self.uglySide.call(
        'ritual_ZN20ExtrudedTextGeometry14updateGeometryERKNS_12GeometryDat'
        'aE',
        self._valueOf(geometryData),
    )

  @staticmethod
  def generateExtrudedTextGeometryAsync(*__, **_) -> Never:
    """
    Qt's 'void ExtrudedTextGeometry::generateExtrudedTextGeometryAsync(
    QPromise<ExtrudedTextGeometry::GeometryData> &promise, const QString
    &text, const QFont &font, float depth, float scale)': names
    'QPromise<ExtrudedTextGeometry::GeometryData>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'ExtrudedTextGeometry.generateExtrudedTextGeometryAsync' has no "
        "cute function yet. Qt's 'void "
        "ExtrudedTextGeometry::generateExtrudedTextGeometryAsync(QPromise<Ex"
        "trudedTextGeometry::GeometryData> &promise, const QString &text, "
        "const QFont &font, float depth, float scale)': names "
        "'QPromise<ExtrudedTextGeometry::GeometryData>', which has no cute "
        "class yet.")
