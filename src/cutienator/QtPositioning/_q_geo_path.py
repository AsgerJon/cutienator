"""
QGeoPath binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/qgeopath.h, Qt 6.12.0. Changes made here are lost, save
#  '__rlshift__', written by hand on 2026-12-17, and 'length', written by
#  hand on 2026-12-18, and '__implicit_from__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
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


class QGeoPath(QGeoShape):
  """
  The cute side of Qt's QGeoPath: a plain Python object standing in front of
  one C++ QGeoPath.

  It is built on the cute 'QGeoShape', as Qt's QGeoPath is built on Qt's
  QGeoShape, and has everything that class has.

  C++ hands a QGeoPath around as a copy, so every C++ QGeoPath behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoPath that has a ritual and that Python can call
  so far, 19 names in all: 'setPath', 'path', 'clearPath', 'setVariantPath',
  'variantPath', 'setWidth', 'width', 'translate', 'translated', 'length',
  'size', 'addCoordinate', 'insertCoordinate', 'replaceCoordinate',
  'coordinateAt', 'containsCoordinate', 'removeCoordinate', 'toString',
  '__rlshift__'. It can be made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoPath::~QGeoPath()': the destructor: Python removes its C++
    QGeoPath by it, and has no other use for it.
  - Qt's 'QGeoPath &QGeoPath::operator=(const QGeoPath &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QDataStream &operator>>(QDataStream &stream, QGeoPath &path)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  5 of the 32 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QGeoPath is created by 'QGeoPath(...)' at once where it is handed
    a cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoPath back gives a copy the ritual made for
    Python, in a new cute QGeoPath.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPath'

  #  What C++ makes a QGeoPath of, unasked, where a QGeoPath is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QGeoPath is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = (
      'QGeoShape', 'list', 'tuple', 'QList<QGeoCoordinate>',
  )

  #  Qt's '~QGeoPath()'. Naming it makes this a value class: Python owns
  #  every C++ QGeoPath behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QGeoPathD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def path(self) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'const QList<QGeoCoordinate> &QGeoPath::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#path

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QGeoCoordinate> &QGeoPath::path() const
    address = self.uglySide.call('ritual_ZNK8QGeoPath4pathEv')
    from . import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  def variantPath(self) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList QGeoPath::variantPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#variantPath

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVariantList QGeoPath::variantPath() const
    address = self.uglySide.call('ritual_ZNK8QGeoPath11variantPathEv')
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  def width(self) -> float:
    """
    Calls Qt's 'qreal QGeoPath::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#width
    """
    #  qreal QGeoPath::width() const
    return self.uglySide.call('ritual_ZNK8QGeoPath5widthEv')

  @overload(float, float)
  def translated(
      self,
      degreesLatitude: float,
      degreesLongitude: float,
  ) -> QGeoPath:
    """
    Calls Qt's 'QGeoPath QGeoPath::translated(double degreesLatitude, double
    degreesLongitude) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#translated

    Parameters
    ----------

    degreesLatitude : float
      Passed on as it is.

    degreesLongitude : float
      Passed on as it is.

    Returns
    -------

    QGeoPath
      A new cute QGeoPath around the copy Qt gave back. Python owns it.
    """
    #  QGeoPath QGeoPath::translated(double degreesLatitude, double
    #      degreesLongitude) const
    address = self.uglySide.call(
        'ritual_ZNK8QGeoPath10translatedEdd',
        degreesLatitude, degreesLongitude,
    )
    return QGeoPath._cuteOwning(address)

  @overload()
  @overload(int)
  @overload(int, int)
  def length(self, indexFrom: int = 0, indexTo: int = -1) -> float:
    """
    Calls Qt's 'double QGeoPath::length(qsizetype indexFrom, qsizetype
    indexTo) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#length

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
    #  double QGeoPath::length(qsizetype indexFrom, qsizetype indexTo) const
    if indexFrom < 0:
      infoSpec = """There is no point %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % indexFrom).split()))
    return self.uglySide.call(
        'ritual_ZNK8QGeoPath6lengthExx', indexFrom, indexTo,
    )

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QGeoPath::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#size
    """
    #  qsizetype QGeoPath::size() const
    return self.uglySide.call('ritual_ZNK8QGeoPath4sizeEv')

  @overload(int)
  def coordinateAt(self, index: int) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoPath::coordinateAt(qsizetype index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#coordinateAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoPath::coordinateAt(qsizetype index) const
    address = self.uglySide.call(
        'ritual_ZNK8QGeoPath12coordinateAtEx', index,
    )
    from . import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(QGeoCoordinate)
  def containsCoordinate(self, coordinate: QGeoCoordinate) -> bool:
    """
    Calls Qt's 'bool QGeoPath::containsCoordinate(const QGeoCoordinate
    &coordinate) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#containsCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  bool QGeoPath::containsCoordinate(const QGeoCoordinate &coordinate)
    #      const
    return self.uglySide.call(
        'ritual_ZNK8QGeoPath18containsCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  def toString(self) -> str:
    """
    Calls Qt's 'QString QGeoPath::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGeoPath::toString() const
    return self.uglySide.call('ritual_ZNK8QGeoPath8toStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QGeoCoordinate])
  def setPath(self, path: QList[QGeoCoordinate]) -> None:
    """
    Calls Qt's 'void QGeoPath::setPath(const QList<QGeoCoordinate> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#setPath

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoPath::setPath(const QList<QGeoCoordinate> &path)
    self.uglySide.call(
        'ritual_ZN8QGeoPath7setPathERK5QListI14QGeoCoordinateE',
        self._valueOf(path),
    )

  @overload(QList[QVariant])
  def setVariantPath(self, path: QList[QVariant]) -> None:
    """
    Calls Qt's 'void QGeoPath::setVariantPath(const QVariantList &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#setVariantPath

    Parameters
    ----------

    path : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoPath::setVariantPath(const QVariantList &path)
    self.uglySide.call(
        'ritual_ZN8QGeoPath14setVariantPathERK5QListI8QVariantE',
        self._valueOf(path),
    )

  @overload(float)
  def setWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QGeoPath::setWidth(const qreal &width)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#setWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QGeoPath::setWidth(const qreal &width)
    self.uglySide.call('ritual_ZN8QGeoPath8setWidthERKd', width)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoPath:
    """
    Gives a new QGeoPath made by Qt's copy constructor: a C++ QGeoPath of its
    own, which Python owns, holding what this one holds.
    """
    return QGeoPath(self)

  def __deepcopy__(self, memo: dict) -> QGeoPath:
    """As '__copy__': C++ copies a QGeoPath whole."""
    return QGeoPath(self)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const QGeoPath
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#operator<<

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
    #  QDataStream &operator<<(QDataStream &stream, const QGeoPath &path)
    address = Rituals.callFrom(
        'QtPositioning', 'ritual_ZlsR11QDataStreamRK8QGeoPath',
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
    Notes what was given, for Qt's 'QGeoPath::QGeoPath()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#QGeoPath
    """
    #  QGeoPath::QGeoPath()
    self._noteCreation(QGeoPath, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN8QGeoPathC1Ev',
    ))

  @overload(QList[QGeoCoordinate])
  @overload(QList[QGeoCoordinate], float)
  def __init__(
      self,
      path: QList[QGeoCoordinate],
      width: float = 0.0,
  ) -> None:
    """
    Calls Qt's 'QGeoPath::QGeoPath(const QList<QGeoCoordinate> &path, const
    qreal &width)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#QGeoPath

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    width : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QGeoPath::QGeoPath(const QList<QGeoCoordinate> &path, const qreal
    #      &width)
    self._noteCreation(QGeoPath, lambda: Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN8QGeoPathC1ERK5QListI14QGeoCoordinateERKd',
        self._valueOf(path), width,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QGeoPath) -> None:
    """
    Calls Qt's 'QGeoPath::QGeoPath(const QGeoPath &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#QGeoPath

    Parameters
    ----------

    other : QGeoPath
      Passed on as a value: Qt reads the C++ QGeoPath, which stays Python's
      own.
    """
    #  QGeoPath::QGeoPath(const QGeoPath &other)
    self._noteCreation(QGeoPath, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN8QGeoPathC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QGeoShape)
  def __init__(self, other: QGeoShape) -> None:
    """
    Calls Qt's 'QGeoPath::QGeoPath(const QGeoShape &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#QGeoPath

    Parameters
    ----------

    other : QGeoShape
      Passed on as a value: Qt reads the C++ QGeoShape, which stays Python's
      own.
    """
    #  QGeoPath::QGeoPath(const QGeoShape &other)
    self._noteCreation(QGeoPath, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN8QGeoPathC1ERK9QGeoShape',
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

  def clearPath(self) -> None:
    """
    Calls Qt's 'void QGeoPath::clearPath()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#clearPath
    """
    #  void QGeoPath::clearPath()
    self.uglySide.call('ritual_ZN8QGeoPath9clearPathEv')

  @overload(float, float)
  def translate(
      self,
      degreesLatitude: float,
      degreesLongitude: float,
  ) -> None:
    """
    Calls Qt's 'void QGeoPath::translate(double degreesLatitude, double
    degreesLongitude)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#translate

    Parameters
    ----------

    degreesLatitude : float
      Passed on as it is.

    degreesLongitude : float
      Passed on as it is.
    """
    #  void QGeoPath::translate(double degreesLatitude, double
    #      degreesLongitude)
    self.uglySide.call(
        'ritual_ZN8QGeoPath9translateEdd', degreesLatitude, degreesLongitude,
    )

  @overload(QGeoCoordinate)
  def addCoordinate(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPath::addCoordinate(const QGeoCoordinate
    &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#addCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPath::addCoordinate(const QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN8QGeoPath13addCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  @overload(int, QGeoCoordinate)
  def insertCoordinate(self, index: int, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPath::insertCoordinate(qsizetype index, const
    QGeoCoordinate &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#insertCoordinate

    Parameters
    ----------

    index : int
      Passed on as it is.

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPath::insertCoordinate(qsizetype index, const QGeoCoordinate
    #      &coordinate)
    self.uglySide.call(
        'ritual_ZN8QGeoPath16insertCoordinateExRK14QGeoCoordinate',
        index, self._valueOf(coordinate),
    )

  @overload(int, QGeoCoordinate)
  def replaceCoordinate(
      self,
      index: int,
      coordinate: QGeoCoordinate,
  ) -> None:
    """
    Calls Qt's 'void QGeoPath::replaceCoordinate(qsizetype index, const
    QGeoCoordinate &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#replaceCoordinate

    Parameters
    ----------

    index : int
      Passed on as it is.

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPath::replaceCoordinate(qsizetype index, const QGeoCoordinate
    #      &coordinate)
    self.uglySide.call(
        'ritual_ZN8QGeoPath17replaceCoordinateExRK14QGeoCoordinate',
        index, self._valueOf(coordinate),
    )

  @overload(QGeoCoordinate)
  def removeCoordinate(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPath::removeCoordinate(const QGeoCoordinate
    &coordinate)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#removeCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPath::removeCoordinate(const QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN8QGeoPath16removeCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  @overload(int)
  def removeCoordinate(self, index: int) -> None:
    """
    Calls Qt's 'void QGeoPath::removeCoordinate(qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopath.html#removeCoordinate

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QGeoPath::removeCoordinate(qsizetype index)
    self.uglySide.call('ritual_ZN8QGeoPath16removeCoordinateEx', index)
