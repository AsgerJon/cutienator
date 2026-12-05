"""
QPdfSelectionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdf/6.12.0/QtPdf/private/qpdfselection_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPdfSelectionPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QRectF
  from ..QtGui import QPolygonF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPolygonF = WAIT['QPolygonF']
  QRectF = WAIT['QRectF']


class QPdfSelectionPrivate(QSharedData):
  """
  The cute side of Qt's QPdfSelectionPrivate: a plain Python object standing
  in front of one C++ QPdfSelectionPrivate.

  It is built on the cute 'QSharedData', as Qt's QPdfSelectionPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPdfSelectionPrivate around as a copy, so every C++
  QPdfSelectionPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPdfSelectionPrivate yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QPdfSelectionPrivate
  that Python can read are attributes, 5 in all: 'text', 'bounds',
  'boundingRect', 'startIndex', 'endIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPdfSelectionPrivate::~QPdfSelectionPrivate()': the destructor:
    Python removes its C++ QPdfSelectionPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPdfSelectionPrivate is created at the first use, not by
    'QPdfSelectionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPdfSelectionPrivate back gives a copy the ritual
    made for Python, in a new cute QPdfSelectionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfSelectionPrivate'

  #  Qt's '~QPdfSelectionPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPdfSelectionPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPdfSelectionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfSelectionPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  text = Field()
  bounds = Field()
  boundingRect = Field()
  startIndex = Field()
  endIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QPdfSelectionPrivate::text'.
    """
    #  reads the data member QString QPdfSelectionPrivate::text
    return self.uglySide.call('ritual_get_20QPdfSelectionPrivate4text')

  @bounds.GET
  def _getBounds(self) -> QList[QPolygonF]:
    """
    Reads Qt's data member 'QList<QPolygonF> QPdfSelectionPrivate::bounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfSelectionPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPolygonF> QPdfSelectionPrivate::bounds
    address = self.uglySide.call('ritual_get_20QPdfSelectionPrivate6bounds')
    from ..QtGui import QPolygonF
    return QList[QPolygonF]._cuteInside(address, self)

  @boundingRect.GET
  def _getBoundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QPdfSelectionPrivate::boundingRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfSelectionPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QPdfSelectionPrivate::boundingRect
    address = self.uglySide.call(
        'ritual_get_20QPdfSelectionPrivate12boundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @startIndex.GET
  def _getStartIndex(self) -> int:
    """
    Reads Qt's data member 'int QPdfSelectionPrivate::startIndex'.
    """
    #  reads the data member int QPdfSelectionPrivate::startIndex
    return self.uglySide.call(
        'ritual_get_20QPdfSelectionPrivate10startIndex',
    )

  @endIndex.GET
  def _getEndIndex(self) -> int:
    """
    Reads Qt's data member 'int QPdfSelectionPrivate::endIndex'.
    """
    #  reads the data member int QPdfSelectionPrivate::endIndex
    return self.uglySide.call('ritual_get_20QPdfSelectionPrivate8endIndex')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfSelectionPrivate::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QPdfSelectionPrivate::text
    self.uglySide.call('ritual_set_20QPdfSelectionPrivate4text', value)

  @bounds.SET
  def _setBounds(self, value: QList[QPolygonF]) -> None:
    """
    Writes Qt's data member 'QList<QPolygonF> QPdfSelectionPrivate::bounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPolygonF
    if isinstance(value, (list, tuple)):
      value = QList[QPolygonF](value)
    if not isinstance(value, QList[QPolygonF]):
      raise TypeException('bounds', value, QList[QPolygonF])
    #  writes the data member QList<QPolygonF> QPdfSelectionPrivate::bounds
    self.uglySide.call(
        'ritual_set_20QPdfSelectionPrivate6bounds', self._valueOf(value),
    )

  @boundingRect.SET
  def _setBoundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QPdfSelectionPrivate::boundingRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('boundingRect', value, QRectF)
    #  writes the data member QRectF QPdfSelectionPrivate::boundingRect
    self.uglySide.call(
        'ritual_set_20QPdfSelectionPrivate12boundingRect',
        self._valueOf(value),
    )

  @startIndex.SET
  def _setStartIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfSelectionPrivate::startIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startIndex', value, int)
    #  writes the data member int QPdfSelectionPrivate::startIndex
    self.uglySide.call(
        'ritual_set_20QPdfSelectionPrivate10startIndex', value,
    )

  @endIndex.SET
  def _setEndIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfSelectionPrivate::endIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('endIndex', value, int)
    #  writes the data member int QPdfSelectionPrivate::endIndex
    self.uglySide.call('ritual_set_20QPdfSelectionPrivate8endIndex', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPdfSelectionPrivate:
    """
    Gives a new QPdfSelectionPrivate made by Qt's copy constructor: a C++
    QPdfSelectionPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPdfSelectionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPdfSelectionPrivate:
    """As '__copy__': C++ copies a QPdfSelectionPrivate whole."""
    return QPdfSelectionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPdfSelectionPrivate::QPdfSelectionPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfselectionprivate.html#QPdfSelectionPrivate
    """
    #  QPdfSelectionPrivate::QPdfSelectionPrivate()
    self._noteCreation(QPdfSelectionPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN20QPdfSelectionPrivateC1Ev',
    ))

  @overload(str, QList[QPolygonF], QRectF, int, int)
  def __init__(
      self,
      text: str,
      bounds: QList[QPolygonF],
      boundingRect: QRectF,
      startIndex: int,
      endIndex: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPdfSelectionPrivate::QPdfSelectionPrivate(const QString &text,
    QList<QPolygonF> bounds, QRectF boundingRect, int startIndex, int
    endIndex)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfselectionprivate.html#QPdfSelectionPrivate

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    bounds : QList[QPolygonF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    boundingRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    startIndex : int
      Passed on as it is.

    endIndex : int
      Passed on as it is.
    """
    #  QPdfSelectionPrivate::QPdfSelectionPrivate(const QString &text,
    #      QList<QPolygonF> bounds, QRectF boundingRect, int startIndex, int
    #      endIndex)
    self._noteCreation(QPdfSelectionPrivate, lambda: Rituals.callFrom(
        'QtPdf',
        'ritual_ZN20QPdfSelectionPrivateC1ERK7QString5QListI9QPolygonFE6QRe'
        'ctFii',
        text, self._valueOf(bounds), self._valueOf(boundingRect), startIndex,
        endIndex,
    ))

  @overload(THIS)
  def __init__(self, other: QPdfSelectionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPdfSelectionPrivate::QPdfSelectionPrivate(const QPdfSelectionPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfselectionprivate.html#QPdfSelectionPrivate

    Parameters
    ----------

    other : QPdfSelectionPrivate
      Passed on as a value: Qt reads the C++ QPdfSelectionPrivate, which
      stays Python's own.
    """
    #  QPdfSelectionPrivate::QPdfSelectionPrivate(const QPdfSelectionPrivate
    #      &other)
    self._noteCreation(QPdfSelectionPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN20QPdfSelectionPrivateC1ERKS_',
        self._valueOf(other),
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
