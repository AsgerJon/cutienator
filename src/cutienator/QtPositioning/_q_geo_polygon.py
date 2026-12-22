"""
QGeoPolygon binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/qgeopolygon.h, Qt 6.12.0. Changes made here are lost, save
#  '__rlshift__', written by hand on 2026-12-17, and 'length', 'hole',
#  'holePath', written by hand on 2026-12-18, and '__implicit_from__',
#  written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QGeoShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QVariant
  from . import QGeoCoordinate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QVariant = WAIT['QVariant']


class QGeoPolygon(QGeoShape):
  """
  The cute side of Qt's QGeoPolygon: a plain Python object standing in front
  of one C++ QGeoPolygon.

  It is built on the cute 'QGeoShape', as Qt's QGeoPolygon is built on Qt's
  QGeoShape, and has everything that class has.

  C++ hands a QGeoPolygon around as a copy, so every C++ QGeoPolygon behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoPolygon that has a ritual and that Python can
  call so far, 19 names in all: 'setPerimeter', 'perimeter', 'addHole',
  'hole', 'holePath', 'removeHole', 'holesCount', 'translate', 'translated',
  'length', 'size', 'addCoordinate', 'insertCoordinate', 'replaceCoordinate',
  'coordinateAt', 'containsCoordinate', 'removeCoordinate', 'toString',
  '__rlshift__'. It can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoPolygon::~QGeoPolygon()': the destructor: Python removes its
    C++ QGeoPolygon by it, and has no other use for it.
  - Qt's 'QGeoPolygon &QGeoPolygon::operator=(const QGeoPolygon &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDataStream &operator>>(QDataStream &stream, QGeoPolygon
    &polygon)': an operator between other classes, written inside this one.

  What has no ritual
  ------------------

  5 of the 33 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QGeoPolygon is created by 'QGeoPolygon(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoPolygon back gives a copy the ritual made for
    Python, in a new cute QGeoPolygon.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPolygon'

  #  What C++ makes a QGeoPolygon of, unasked, where a QGeoPolygon is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QGeoPolygon is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = (
      'QGeoShape', 'list', 'tuple', 'QList<QGeoCoordinate>',
  )

  #  Qt's '~QGeoPolygon()'. Naming it makes this a value class: Python owns
  #  every C++ QGeoPolygon behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QGeoPolygonD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def perimeter(self) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'const QList<QGeoCoordinate> &QGeoPolygon::perimeter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#perimeter

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QGeoCoordinate> &QGeoPolygon::perimeter() const
    address = self.uglySide.call('ritual_ZNK11QGeoPolygon9perimeterEv')
    from . import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  @overload(int)
  def hole(self, index: int) -> QList[QVariant]:
    """
    Calls Qt's 'const QVariantList QGeoPolygon::hole(qsizetype index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#hole

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such hole, where C++ reads memory that is not its own.
    """
    #  const QVariantList QGeoPolygon::hole(qsizetype index) const
    self._placeAt(index, self.holesCount())
    address = self.uglySide.call('ritual_ZNK11QGeoPolygon4holeEx', index)
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  @overload(int)
  def holePath(self, index: int) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'const QList<QGeoCoordinate> QGeoPolygon::holePath(qsizetype
    index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#holePath

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such hole, where C++ reads memory that is not its own.
    """
    #  const QList<QGeoCoordinate> QGeoPolygon::holePath(qsizetype index)
    #      const
    self._placeAt(index, self.holesCount())
    address = self.uglySide.call('ritual_ZNK11QGeoPolygon8holePathEx', index)
    from . import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  def holesCount(self) -> int:
    """
    Calls Qt's 'qsizetype QGeoPolygon::holesCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#holesCount
    """
    #  qsizetype QGeoPolygon::holesCount() const
    return self.uglySide.call('ritual_ZNK11QGeoPolygon10holesCountEv')

  @overload(float, float)
  def translated(
      self,
      degreesLatitude: float,
      degreesLongitude: float,
  ) -> QGeoPolygon:
    """
    Calls Qt's 'QGeoPolygon QGeoPolygon::translated(double degreesLatitude,
    double degreesLongitude) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#translated

    Parameters
    ----------

    degreesLatitude : float
      Passed on as it is.

    degreesLongitude : float
      Passed on as it is.

    Returns
    -------

    QGeoPolygon
      A new cute QGeoPolygon around the copy Qt gave back. Python owns it.
    """
    #  QGeoPolygon QGeoPolygon::translated(double degreesLatitude, double
    #      degreesLongitude) const
    address = self.uglySide.call(
        'ritual_ZNK11QGeoPolygon10translatedEdd',
        degreesLatitude, degreesLongitude,
    )
    return QGeoPolygon._cuteOwning(address)

  @overload()
  @overload(int)
  @overload(int, int)
  def length(self, indexFrom: int = 0, indexTo: int = -1) -> float:
    """
    Calls Qt's 'double QGeoPolygon::length(qsizetype indexFrom, qsizetype
    indexTo) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#length

    Parameters
    ----------

    indexFrom : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    indexTo : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Raises
    ------

    IndexError
      'indexFrom' is below 0, where C++ reads before its path.
    """
    #  double QGeoPolygon::length(qsizetype indexFrom, qsizetype indexTo)
    #      const
    if indexFrom < 0:
      infoSpec = """There is no point %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % indexFrom).split()))
    return self.uglySide.call(
        'ritual_ZNK11QGeoPolygon6lengthExx', indexFrom, indexTo,
    )

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QGeoPolygon::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#size
    """
    #  qsizetype QGeoPolygon::size() const
    return self.uglySide.call('ritual_ZNK11QGeoPolygon4sizeEv')

  @overload(int)
  def coordinateAt(self, index: int) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoPolygon::coordinateAt(qsizetype index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#coordinateAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoPolygon::coordinateAt(qsizetype index) const
    address = self.uglySide.call(
        'ritual_ZNK11QGeoPolygon12coordinateAtEx', index,
    )
    from . import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(QGeoCoordinate)
  def containsCoordinate(self, coordinate: QGeoCoordinate) -> bool:
    """
    Calls Qt's 'bool QGeoPolygon::containsCoordinate(const QGeoCoordinate
    &coordinate) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygon.html#containsCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  bool QGeoPolygon::containsCoordinate(const QGeoCoordinate &coordinate)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QGeoPolygon18containsCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString QGeoPolygon::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGeoPolygon::toString() const
    return self.uglySide.call('ritual_ZNK11QGeoPolygon8toStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QGeoCoordinate])
  def setPerimeter(self, path: QList[QGeoCoordinate]) -> None:
    """
    Calls Qt's 'void QGeoPolygon::setPerimeter(const QList<QGeoCoordinate>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#setPerimeter

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoPolygon::setPerimeter(const QList<QGeoCoordinate> &path)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon12setPerimeterERK5QListI14QGeoCoordinateE',
        self._valueOf(path),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoPolygon:
    """
    Gives a new QGeoPolygon made by Qt's copy constructor: a C++ QGeoPolygon
    of its own, which Python owns, holding what this one holds.
    """
    return QGeoPolygon(self)

  def __deepcopy__(self, memo: dict) -> QGeoPolygon:
    """As '__copy__': C++ copies a QGeoPolygon whole."""
    return QGeoPolygon(self)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const
    QGeoPolygon &polygon)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#operator<<

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &stream, const QGeoPolygon
    #      &polygon)
    address = Rituals.callFrom(
        'QtPositioning', 'ritual_ZlsR11QDataStreamRK11QGeoPolygon',
        self._addressOf(stream), self._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGeoPolygon::QGeoPolygon()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#QGeoPolygon
    """
    #  QGeoPolygon::QGeoPolygon()
    self._noteCreation(QGeoPolygon, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN11QGeoPolygonC1Ev',
    ))

  @overload(QList[QGeoCoordinate])
  def __init__(self, path: QList[QGeoCoordinate]) -> None:
    """
    Calls Qt's 'QGeoPolygon::QGeoPolygon(const QList<QGeoCoordinate> &path)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#QGeoPolygon

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QGeoPolygon::QGeoPolygon(const QList<QGeoCoordinate> &path)
    self._noteCreation(QGeoPolygon, lambda: Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN11QGeoPolygonC1ERK5QListI14QGeoCoordinateE',
        self._valueOf(path),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QGeoPolygon) -> None:
    """
    Calls Qt's 'QGeoPolygon::QGeoPolygon(const QGeoPolygon &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#QGeoPolygon

    Parameters
    ----------

    other : QGeoPolygon
      Passed on as a value: Qt reads the C++ QGeoPolygon, which stays
      Python's own.
    """
    #  QGeoPolygon::QGeoPolygon(const QGeoPolygon &other)
    self._noteCreation(QGeoPolygon, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN11QGeoPolygonC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QGeoShape)
  def __init__(self, other: QGeoShape) -> None:
    """
    Calls Qt's 'QGeoPolygon::QGeoPolygon(const QGeoShape &other)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#QGeoPolygon

    Parameters
    ----------

    other : QGeoShape
      Passed on as a value: Qt reads the C++ QGeoShape, which stays Python's
      own.
    """
    #  QGeoPolygon::QGeoPolygon(const QGeoShape &other)
    self._noteCreation(QGeoPolygon, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN11QGeoPolygonC1ERK9QGeoShape',
        self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(QVariant)
  def addHole(self, holePath: QVariant) -> None:
    """
    Calls Qt's 'void QGeoPolygon::addHole(const QVariant &holePath)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#addHole

    Parameters
    ----------

    holePath : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QGeoPolygon::addHole(const QVariant &holePath)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon7addHoleERK8QVariant',
        self._valueOf(holePath),
    )

  @overload(QList[QGeoCoordinate])
  def addHole(self, holePath: QList[QGeoCoordinate]) -> None:
    """
    Calls Qt's 'void QGeoPolygon::addHole(const QList<QGeoCoordinate>
    &holePath)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#addHole

    Parameters
    ----------

    holePath : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoPolygon::addHole(const QList<QGeoCoordinate> &holePath)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon7addHoleERK5QListI14QGeoCoordinateE',
        self._valueOf(holePath),
    )

  @overload(int)
  def removeHole(self, index: int) -> None:
    """
    Calls Qt's 'void QGeoPolygon::removeHole(qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#removeHole

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QGeoPolygon::removeHole(qsizetype index)
    self.uglySide.call('ritual_ZN11QGeoPolygon10removeHoleEx', index)

  @overload(float, float)
  def translate(
      self,
      degreesLatitude: float,
      degreesLongitude: float,
  ) -> None:
    """
    Calls Qt's 'void QGeoPolygon::translate(double degreesLatitude, double
    degreesLongitude)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#translate

    Parameters
    ----------

    degreesLatitude : float
      Passed on as it is.

    degreesLongitude : float
      Passed on as it is.
    """
    #  void QGeoPolygon::translate(double degreesLatitude, double
    #      degreesLongitude)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon9translateEdd',
        degreesLatitude, degreesLongitude,
    )

  @overload(QGeoCoordinate)
  def addCoordinate(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPolygon::addCoordinate(const QGeoCoordinate
    &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#addCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPolygon::addCoordinate(const QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon13addCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  @overload(int, QGeoCoordinate)
  def insertCoordinate(self, index: int, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPolygon::insertCoordinate(qsizetype index, const
    QGeoCoordinate &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#insertCoordinate

    Parameters
    ----------

    index : int
      Passed on as it is.

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPolygon::insertCoordinate(qsizetype index, const
    #      QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon16insertCoordinateExRK14QGeoCoordinate',
        index, self._valueOf(coordinate),
    )

  @overload(int, QGeoCoordinate)
  def replaceCoordinate(
      self,
      index: int,
      coordinate: QGeoCoordinate,
  ) -> None:
    """
    Calls Qt's 'void QGeoPolygon::replaceCoordinate(qsizetype index, const
    QGeoCoordinate &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#replaceCoordinate

    Parameters
    ----------

    index : int
      Passed on as it is.

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPolygon::replaceCoordinate(qsizetype index, const
    #      QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon17replaceCoordinateExRK14QGeoCoordinate',
        index, self._valueOf(coordinate),
    )

  @overload(QGeoCoordinate)
  def removeCoordinate(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPolygon::removeCoordinate(const QGeoCoordinate
    &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#removeCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPolygon::removeCoordinate(const QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN11QGeoPolygon16removeCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  @overload(int)
  def removeCoordinate(self, index: int) -> None:
    """
    Calls Qt's 'void QGeoPolygon::removeCoordinate(qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygon.html#removeCoordinate

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QGeoPolygon::removeCoordinate(qsizetype index)
    self.uglySide.call('ritual_ZN11QGeoPolygon16removeCoordinateEx', index)
