"""
QPdfLinkPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdf/6.12.0/QtPdf/private/qpdflink_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPdfLinkPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  from ..QtCore import QPointF, QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']


class QPdfLinkPrivate(QSharedData):
  """
  The cute side of Qt's QPdfLinkPrivate: a plain Python object standing in
  front of one C++ QPdfLinkPrivate.

  It is built on the cute 'QSharedData', as Qt's QPdfLinkPrivate is built on
  Qt's QSharedData, and has everything that class has.

  C++ hands a QPdfLinkPrivate around as a copy, so every C++ QPdfLinkPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPdfLinkPrivate yet. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QPdfLinkPrivate that Python
  can read are attributes, 7 in all: 'page', 'location', 'zoom',
  'contextBefore', 'contextAfter', 'url', 'rects'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPdfLinkPrivate::~QPdfLinkPrivate()': the destructor: Python
    removes its C++ QPdfLinkPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPdfLinkPrivate is created at the first use, not by
    'QPdfLinkPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPdfLinkPrivate back gives a copy the ritual made for
    Python, in a new cute QPdfLinkPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfLinkPrivate'

  #  Qt's '~QPdfLinkPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPdfLinkPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QPdfLinkPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfLinkPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  page = Field()
  location = Field()
  zoom = Field()
  contextBefore = Field()
  contextAfter = Field()
  url = Field()
  rects = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @page.GET
  def _getPage(self) -> int:
    """
    Reads Qt's data member 'int QPdfLinkPrivate::page'.
    """
    #  reads the data member int QPdfLinkPrivate::page
    return self.uglySide.call('ritual_get_15QPdfLinkPrivate4page')

  @location.GET
  def _getLocation(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QPdfLinkPrivate::location' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPdfLinkPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QPdfLinkPrivate::location
    address = self.uglySide.call('ritual_get_15QPdfLinkPrivate8location')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @zoom.GET
  def _getZoom(self) -> float:
    """
    Reads Qt's data member 'qreal QPdfLinkPrivate::zoom'.
    """
    #  reads the data member qreal QPdfLinkPrivate::zoom
    return self.uglySide.call('ritual_get_15QPdfLinkPrivate4zoom')

  @contextBefore.GET
  def _getContextBefore(self) -> str:
    """
    Reads Qt's data member 'QString QPdfLinkPrivate::contextBefore'.
    """
    #  reads the data member QString QPdfLinkPrivate::contextBefore
    return self.uglySide.call('ritual_get_15QPdfLinkPrivate13contextBefore')

  @contextAfter.GET
  def _getContextAfter(self) -> str:
    """
    Reads Qt's data member 'QString QPdfLinkPrivate::contextAfter'.
    """
    #  reads the data member QString QPdfLinkPrivate::contextAfter
    return self.uglySide.call('ritual_get_15QPdfLinkPrivate12contextAfter')

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QPdfLinkPrivate::url' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPdfLinkPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QPdfLinkPrivate::url
    address = self.uglySide.call('ritual_get_15QPdfLinkPrivate3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @rects.GET
  def _getRects(self) -> QList[QRectF]:
    """
    Reads Qt's data member 'QList<QRectF> QPdfLinkPrivate::rects' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPdfLinkPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QRectF> QPdfLinkPrivate::rects
    address = self.uglySide.call('ritual_get_15QPdfLinkPrivate5rects')
    from ..QtCore import QRectF
    return QList[QRectF]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @page.SET
  def _setPage(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfLinkPrivate::page'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('page', value, int)
    #  writes the data member int QPdfLinkPrivate::page
    self.uglySide.call('ritual_set_15QPdfLinkPrivate4page', value)

  @location.SET
  def _setLocation(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QPdfLinkPrivate::location'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('location', value, QPointF)
    #  writes the data member QPointF QPdfLinkPrivate::location
    self.uglySide.call(
        'ritual_set_15QPdfLinkPrivate8location',
        self._valueOf(value, 'QPointF'),
    )

  @zoom.SET
  def _setZoom(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPdfLinkPrivate::zoom'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('zoom', value, int, float)
    #  writes the data member qreal QPdfLinkPrivate::zoom
    self.uglySide.call('ritual_set_15QPdfLinkPrivate4zoom', value)

  @contextBefore.SET
  def _setContextBefore(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfLinkPrivate::contextBefore'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contextBefore', value, str)
    #  writes the data member QString QPdfLinkPrivate::contextBefore
    self.uglySide.call('ritual_set_15QPdfLinkPrivate13contextBefore', value)

  @contextAfter.SET
  def _setContextAfter(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPdfLinkPrivate::contextAfter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contextAfter', value, str)
    #  writes the data member QString QPdfLinkPrivate::contextAfter
    self.uglySide.call('ritual_set_15QPdfLinkPrivate12contextAfter', value)

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QPdfLinkPrivate::url'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QPdfLinkPrivate::url
    self.uglySide.call(
        'ritual_set_15QPdfLinkPrivate3url', self._valueOf(value),
    )

  @rects.SET
  def _setRects(self, value: QList[QRectF]) -> None:
    """
    Writes Qt's data member 'QList<QRectF> QPdfLinkPrivate::rects'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if isinstance(value, (list, tuple)):
      value = QList[QRectF](value)
    if not isinstance(value, QList[QRectF]):
      raise TypeException('rects', value, QList[QRectF])
    #  writes the data member QList<QRectF> QPdfLinkPrivate::rects
    self.uglySide.call(
        'ritual_set_15QPdfLinkPrivate5rects', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPdfLinkPrivate:
    """
    Gives a new QPdfLinkPrivate made by Qt's copy constructor: a C++
    QPdfLinkPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPdfLinkPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPdfLinkPrivate:
    """As '__copy__': C++ copies a QPdfLinkPrivate whole."""
    return QPdfLinkPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPdfLinkPrivate::QPdfLinkPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdflinkprivate.html#QPdfLinkPrivate
    """
    #  QPdfLinkPrivate::QPdfLinkPrivate()
    self._noteCreation(QPdfLinkPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN15QPdfLinkPrivateC1Ev',
    ))

  @overload(int, QPointF, float)
  def __init__(self, page: int, location: QPointF, zoom: float) -> None:
    """
    Notes what was given, for Qt's 'QPdfLinkPrivate::QPdfLinkPrivate(int
    page, QPointF location, qreal zoom)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdflinkprivate.html#QPdfLinkPrivate

    Parameters
    ----------

    page : int
      Passed on as it is.

    location : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    zoom : float
      Passed on as it is.
    """
    #  QPdfLinkPrivate::QPdfLinkPrivate(int page, QPointF location, qreal
    #      zoom)
    self._noteCreation(QPdfLinkPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN15QPdfLinkPrivateC1Ei7QPointFd',
        page, self._valueOf(location, 'QPointF'), zoom,
    ))

  @overload(int, QList[QRectF], str, str)
  def __init__(
      self,
      page: int,
      rects: QList[QRectF],
      contextBefore: str,
      contextAfter: str,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPdfLinkPrivate::QPdfLinkPrivate(int
    page, QList<QRectF> rects, QString contextBefore, QString contextAfter)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdflinkprivate.html#QPdfLinkPrivate

    Parameters
    ----------

    page : int
      Passed on as it is.

    rects : QList[QRectF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    contextBefore : str
      Passed on as it is: a QString is made of it for the call.

    contextAfter : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QPdfLinkPrivate::QPdfLinkPrivate(int page, QList<QRectF> rects,
    #      QString contextBefore, QString contextAfter)
    self._noteCreation(QPdfLinkPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN15QPdfLinkPrivateC1Ei5QListI6QRectFE7QStringS3_',
        page, self._valueOf(rects), contextBefore, contextAfter,
    ))

  @overload(THIS)
  def __init__(self, other: QPdfLinkPrivate) -> None:
    """
    Notes what was given, for Qt's 'QPdfLinkPrivate::QPdfLinkPrivate(const
    QPdfLinkPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdflinkprivate.html#QPdfLinkPrivate

    Parameters
    ----------

    other : QPdfLinkPrivate
      Passed on as a value: Qt reads the C++ QPdfLinkPrivate, which stays
      Python's own.
    """
    #  QPdfLinkPrivate::QPdfLinkPrivate(const QPdfLinkPrivate &other)
    self._noteCreation(QPdfLinkPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN15QPdfLinkPrivateC1ERKS_', self._valueOf(other),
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
