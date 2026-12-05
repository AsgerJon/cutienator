"""
QGeoMapItemGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeomapitemgeometry_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoMapItemGeometry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF, QRectF
  from ..QtGui import QPainterPath, QVector2D
  from ..QtPositioning import QDoubleVector2D, QGeoCoordinate, QGeoRectangle
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoRectangle = WAIT['QGeoRectangle']
  QPointF = WAIT['QPointF']


class QGeoMapItemGeometry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoMapItemGeometry: a plain Python object standing
  in front of one C++ QGeoMapItemGeometry.

  What exists
  -----------

  Every function of Qt's QGeoMapItemGeometry that has a ritual and that
  Python can call so far, 24 names in all: 'path', 'perimeter',
  'pathMercator', 'isSourceDirty', 'isScreenDirty', 'markSourceDirty',
  'markScreenDirty', 'markFullScreenDirty', 'markClean', 'clearScreen',
  'geoLeftBound', 'sourceBoundingBox', 'screenBoundingBox', 'clearBounds',
  'firstPointOffset', 'origin', 'screenOutline', 'contains', 'vertex',
  'vertices', 'indices', 'isIndexed', 'size', 'clear'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoMapItemGeometry that Python can read are attributes, 13 in all:
  'm_dataChanged', 'sourceDirty_', 'screenDirty_', 'clipToViewport_',
  'preserveGeometry_', 'geoLeftBound_', 'firstPointOffset_',
  'screenOutline_', 'sourceBounds_', 'screenBounds_', 'srcOrigin_',
  'screenVertices_', 'screenIndices_'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoMapItemGeometry::~QGeoMapItemGeometry()': the destructor:
    Python never removes a C++ QGeoMapItemGeometry.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoMapItemGeometry is created at the first use, not by
    'QGeoMapItemGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoMapItemGeometry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoRectangle)
  def path(rect: QGeoRectangle) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'QList<QGeoCoordinate> QGeoMapItemGeometry::path(const
    QGeoRectangle &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#path

    Parameters
    ----------

    rect : QGeoRectangle
      Passed on as a value: Qt reads the C++ QGeoRectangle, which stays
      Python's own.

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoCoordinate> QGeoMapItemGeometry::path(const QGeoRectangle
    #      &rect)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN19QGeoMapItemGeometry4pathERK13QGeoRectangle',
        CuteMixin._valueOf(rect),
    )
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  @staticmethod
  @overload(QGeoRectangle)
  def perimeter(rect: QGeoRectangle) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'QList<QGeoCoordinate> QGeoMapItemGeometry::perimeter(const
    QGeoRectangle &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#perimeter

    Parameters
    ----------

    rect : QGeoRectangle
      Passed on as a value: Qt reads the C++ QGeoRectangle, which stays
      Python's own.

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoCoordinate> QGeoMapItemGeometry::perimeter(const
    #      QGeoRectangle &rect)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN19QGeoMapItemGeometry9perimeterERK13QGeoRectangle',
        CuteMixin._valueOf(rect),
    )
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  @staticmethod
  @overload(QList[QGeoCoordinate])
  def pathMercator(p: QList[QGeoCoordinate]) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'QList<QDoubleVector2D>
    QGeoMapItemGeometry::pathMercator(const QList<QGeoCoordinate> &p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#pathMercator

    Parameters
    ----------

    p : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QDoubleVector2D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QDoubleVector2D> QGeoMapItemGeometry::pathMercator(const
    #      QList<QGeoCoordinate> &p)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN19QGeoMapItemGeometry12pathMercatorERK5QListI14QGeoCoordi'
        'nateE',
        CuteMixin._valueOf(p),
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapItemGeometry'

  #  A C++ QGeoMapItemGeometry Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoMapItemGeometry'

  #  The functions Qt calls itself that QGeoMapItemGeometry is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'contains': (
          ('_ZNK19QGeoMapItemGeometry8containsERK7QPointF',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMapItemGeometry, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dataChanged = Field()
  sourceDirty_ = Field()
  screenDirty_ = Field()
  clipToViewport_ = Field()
  preserveGeometry_ = Field()
  geoLeftBound_ = Field()
  firstPointOffset_ = Field()
  screenOutline_ = Field()
  sourceBounds_ = Field()
  screenBounds_ = Field()
  srcOrigin_ = Field()
  screenVertices_ = Field()
  screenIndices_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dataChanged.GET
  def _getM_dataChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapItemGeometry::m_dataChanged'.
    """
    #  reads the data member bool QGeoMapItemGeometry::m_dataChanged
    return self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry13m_dataChanged',
    )

  @sourceDirty_.GET
  def _getSourceDirty_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapItemGeometry::sourceDirty_'.
    """
    #  reads the data member bool QGeoMapItemGeometry::sourceDirty_
    return self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry12sourceDirty_',
    )

  @screenDirty_.GET
  def _getScreenDirty_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapItemGeometry::screenDirty_'.
    """
    #  reads the data member bool QGeoMapItemGeometry::screenDirty_
    return self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry12screenDirty_',
    )

  @clipToViewport_.GET
  def _getClipToViewport_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapItemGeometry::clipToViewport_'.
    """
    #  reads the data member bool QGeoMapItemGeometry::clipToViewport_
    return self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry15clipToViewport_',
    )

  @preserveGeometry_.GET
  def _getPreserveGeometry_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapItemGeometry::preserveGeometry_'.
    """
    #  reads the data member bool QGeoMapItemGeometry::preserveGeometry_
    return self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry17preserveGeometry_',
    )

  @geoLeftBound_.GET
  def _getGeoLeftBound_(self) -> QGeoCoordinate:
    """
    Reads Qt's data member 'QGeoCoordinate
    QGeoMapItemGeometry::geoLeftBound_' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoMapItemGeometry. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoCoordinate
    #      QGeoMapItemGeometry::geoLeftBound_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry13geoLeftBound_',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteInside(address, self)

  @firstPointOffset_.GET
  def _getFirstPointOffset_(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QGeoMapItemGeometry::firstPointOffset_'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapItemGeometry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QGeoMapItemGeometry::firstPointOffset_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry17firstPointOffset_',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @screenOutline_.GET
  def _getScreenOutline_(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QGeoMapItemGeometry::screenOutline_'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapItemGeometry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPainterPath QGeoMapItemGeometry::screenOutline_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry14screenOutline_',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @sourceBounds_.GET
  def _getSourceBounds_(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGeoMapItemGeometry::sourceBounds_' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapItemGeometry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QGeoMapItemGeometry::sourceBounds_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry13sourceBounds_',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @screenBounds_.GET
  def _getScreenBounds_(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGeoMapItemGeometry::screenBounds_' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapItemGeometry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QGeoMapItemGeometry::screenBounds_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry13screenBounds_',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @srcOrigin_.GET
  def _getSrcOrigin_(self) -> QGeoCoordinate:
    """
    Reads Qt's data member 'QGeoCoordinate QGeoMapItemGeometry::srcOrigin_'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapItemGeometry. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoCoordinate QGeoMapItemGeometry::srcOrigin_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry10srcOrigin_',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteInside(address, self)

  @screenVertices_.GET
  def _getScreenVertices_(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF>
    QGeoMapItemGeometry::screenVertices_' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoMapItemGeometry. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPointF>
    #      QGeoMapItemGeometry::screenVertices_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry15screenVertices_',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @screenIndices_.GET
  def _getScreenIndices_(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32>
    QGeoMapItemGeometry::screenIndices_' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoMapItemGeometry. It keeps this object alive while it is held.
    """
    #  reads the data member QList<quint32>
    #      QGeoMapItemGeometry::screenIndices_
    address = self.uglySide.call(
        'ritual_get_19QGeoMapItemGeometry14screenIndices_',
    )
    return QList['quint32']._cuteInside(address, self)

  def isSourceDirty(self) -> bool:
    """
    Calls Qt's 'bool QGeoMapItemGeometry::isSourceDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#isSourceDirty
    """
    #  bool QGeoMapItemGeometry::isSourceDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry13isSourceDirtyEv',
    )

  def isScreenDirty(self) -> bool:
    """
    Calls Qt's 'bool QGeoMapItemGeometry::isScreenDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#isScreenDirty
    """
    #  bool QGeoMapItemGeometry::isScreenDirty() const
    return self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry13isScreenDirtyEv',
    )

  def sourceBoundingBox(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGeoMapItemGeometry::sourceBoundingBox() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#sourceBoundingBox

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGeoMapItemGeometry::sourceBoundingBox() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry17sourceBoundingBoxEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def screenBoundingBox(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGeoMapItemGeometry::screenBoundingBox() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#screenBoundingBox

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGeoMapItemGeometry::screenBoundingBox() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry17screenBoundingBoxEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def firstPointOffset(self) -> QPointF:
    """
    Calls Qt's 'QPointF QGeoMapItemGeometry::firstPointOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#firstPointOffset

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QGeoMapItemGeometry::firstPointOffset() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry16firstPointOffsetEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def origin(self) -> QGeoCoordinate:
    """
    Calls Qt's 'const QGeoCoordinate &QGeoMapItemGeometry::origin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#origin

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  const QGeoCoordinate &QGeoMapItemGeometry::origin() const
    address = self.uglySide.call('ritual_ZNK19QGeoMapItemGeometry6originEv')
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def screenOutline(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QGeoMapItemGeometry::screenOutline() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#screenOutline

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QGeoMapItemGeometry::screenOutline() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry13screenOutlineEv',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  @overload(QPointF)
  def contains(self, screenPoint: QPointF) -> bool:
    """
    Calls Qt's 'bool QGeoMapItemGeometry::contains(const QPointF
    &screenPoint) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#contains

    Parameters
    ----------

    screenPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QGeoMapItemGeometry::contains(const QPointF &screenPoint) const
    ritual = 'ritual_ZNK19QGeoMapItemGeometry8containsERK7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QGeoMapItemGeometry8containsERK7QPointF'
    return self.uglySide.call(ritual, self._valueOf(screenPoint, 'QPointF'))

  @overload(int)
  def vertex(self, index: int) -> QVector2D:
    """
    Calls Qt's 'QVector2D QGeoMapItemGeometry::vertex(quint32 index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#vertex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D QGeoMapItemGeometry::vertex(quint32 index) const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry6vertexEj', index,
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def vertices(self) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> QGeoMapItemGeometry::vertices() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#vertices

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> QGeoMapItemGeometry::vertices() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoMapItemGeometry8verticesEv',
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  def indices(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> QGeoMapItemGeometry::indices() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#indices

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint32> QGeoMapItemGeometry::indices() const
    address = self.uglySide.call('ritual_ZNK19QGeoMapItemGeometry7indicesEv')
    return QList['quint32']._cuteOwning(address)

  def isIndexed(self) -> bool:
    """
    Calls Qt's 'bool QGeoMapItemGeometry::isIndexed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#isIndexed
    """
    #  bool QGeoMapItemGeometry::isIndexed() const
    return self.uglySide.call('ritual_ZNK19QGeoMapItemGeometry9isIndexedEv')

  def size(self) -> int:
    """
    Calls Qt's 'quint32 QGeoMapItemGeometry::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#size
    """
    #  quint32 QGeoMapItemGeometry::size() const
    return self.uglySide.call('ritual_ZNK19QGeoMapItemGeometry4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dataChanged.SET
  def _setM_dataChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapItemGeometry::m_dataChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dataChanged', value, bool)
    #  writes the data member bool QGeoMapItemGeometry::m_dataChanged
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry13m_dataChanged', value,
    )

  @sourceDirty_.SET
  def _setSourceDirty_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapItemGeometry::sourceDirty_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sourceDirty_', value, bool)
    #  writes the data member bool QGeoMapItemGeometry::sourceDirty_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry12sourceDirty_', value,
    )

  @screenDirty_.SET
  def _setScreenDirty_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapItemGeometry::screenDirty_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('screenDirty_', value, bool)
    #  writes the data member bool QGeoMapItemGeometry::screenDirty_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry12screenDirty_', value,
    )

  @clipToViewport_.SET
  def _setClipToViewport_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapItemGeometry::clipToViewport_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('clipToViewport_', value, bool)
    #  writes the data member bool QGeoMapItemGeometry::clipToViewport_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry15clipToViewport_', value,
    )

  @preserveGeometry_.SET
  def _setPreserveGeometry_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapItemGeometry::preserveGeometry_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preserveGeometry_', value, bool)
    #  writes the data member bool QGeoMapItemGeometry::preserveGeometry_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry17preserveGeometry_', value,
    )

  @geoLeftBound_.SET
  def _setGeoLeftBound_(self, value: QGeoCoordinate) -> None:
    """
    Writes Qt's data member 'QGeoCoordinate
    QGeoMapItemGeometry::geoLeftBound_'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if not isinstance(value, QGeoCoordinate):
      raise TypeException('geoLeftBound_', value, QGeoCoordinate)
    #  writes the data member QGeoCoordinate
    #      QGeoMapItemGeometry::geoLeftBound_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry13geoLeftBound_',
        self._valueOf(value),
    )

  @firstPointOffset_.SET
  def _setFirstPointOffset_(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QGeoMapItemGeometry::firstPointOffset_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('firstPointOffset_', value, QPointF)
    #  writes the data member QPointF QGeoMapItemGeometry::firstPointOffset_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry17firstPointOffset_',
        self._valueOf(value, 'QPointF'),
    )

  @screenOutline_.SET
  def _setScreenOutline_(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath
    QGeoMapItemGeometry::screenOutline_'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('screenOutline_', value, QPainterPath)
    #  writes the data member QPainterPath
    #      QGeoMapItemGeometry::screenOutline_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry14screenOutline_',
        self._valueOf(value),
    )

  @sourceBounds_.SET
  def _setSourceBounds_(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGeoMapItemGeometry::sourceBounds_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('sourceBounds_', value, QRectF)
    #  writes the data member QRectF QGeoMapItemGeometry::sourceBounds_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry13sourceBounds_',
        self._valueOf(value),
    )

  @screenBounds_.SET
  def _setScreenBounds_(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGeoMapItemGeometry::screenBounds_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('screenBounds_', value, QRectF)
    #  writes the data member QRectF QGeoMapItemGeometry::screenBounds_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry13screenBounds_',
        self._valueOf(value),
    )

  @srcOrigin_.SET
  def _setSrcOrigin_(self, value: QGeoCoordinate) -> None:
    """
    Writes Qt's data member 'QGeoCoordinate QGeoMapItemGeometry::srcOrigin_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if not isinstance(value, QGeoCoordinate):
      raise TypeException('srcOrigin_', value, QGeoCoordinate)
    #  writes the data member QGeoCoordinate QGeoMapItemGeometry::srcOrigin_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry10srcOrigin_', self._valueOf(value),
    )

  @screenVertices_.SET
  def _setScreenVertices_(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF>
    QGeoMapItemGeometry::screenVertices_'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('screenVertices_', value, QList[QPointF])
    #  writes the data member QList<QPointF>
    #      QGeoMapItemGeometry::screenVertices_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry15screenVertices_',
        self._valueOf(value),
    )

  @screenIndices_.SET
  def _setScreenIndices_(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32>
    QGeoMapItemGeometry::screenIndices_'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('screenIndices_', value, QList['quint32'])
    #  writes the data member QList<quint32>
    #      QGeoMapItemGeometry::screenIndices_
    self.uglySide.call(
        'ritual_set_19QGeoMapItemGeometry14screenIndices_',
        self._valueOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapItemGeometry::QGeoMapItemGeometry()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#QGeoMapItemGeometry
    """
    #  QGeoMapItemGeometry::QGeoMapItemGeometry()
    self._noteCreation(QGeoMapItemGeometry, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN19QGeoMapItemGeometryC1Ev',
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

  def markSourceDirty(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::markSourceDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#markSourceDirty
    """
    #  void QGeoMapItemGeometry::markSourceDirty()
    self.uglySide.call('ritual_ZN19QGeoMapItemGeometry15markSourceDirtyEv')

  def markScreenDirty(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::markScreenDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#markScreenDirty
    """
    #  void QGeoMapItemGeometry::markScreenDirty()
    self.uglySide.call('ritual_ZN19QGeoMapItemGeometry15markScreenDirtyEv')

  def markFullScreenDirty(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::markFullScreenDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#markFullScreenDirty
    """
    #  void QGeoMapItemGeometry::markFullScreenDirty()
    self.uglySide.call(
        'ritual_ZN19QGeoMapItemGeometry19markFullScreenDirtyEv',
    )

  def markClean(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::markClean()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#markClean
    """
    #  void QGeoMapItemGeometry::markClean()
    self.uglySide.call('ritual_ZN19QGeoMapItemGeometry9markCleanEv')

  def clearScreen(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::clearScreen()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#clearScreen
    """
    #  void QGeoMapItemGeometry::clearScreen()
    self.uglySide.call('ritual_ZN19QGeoMapItemGeometry11clearScreenEv')

  def geoLeftBound(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoMapItemGeometry::geoLeftBound()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#geoLeftBound

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoMapItemGeometry::geoLeftBound()
    address = self.uglySide.call(
        'ritual_ZN19QGeoMapItemGeometry12geoLeftBoundEv',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def clearBounds(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::clearBounds()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapitemgeometry.html#clearBounds
    """
    #  void QGeoMapItemGeometry::clearBounds()
    self.uglySide.call('ritual_ZN19QGeoMapItemGeometry11clearBoundsEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QGeoMapItemGeometry::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapitemgeometry.html#clear
    """
    #  void QGeoMapItemGeometry::clear()
    self.uglySide.call('ritual_ZN19QGeoMapItemGeometry5clearEv')
