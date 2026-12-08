"""
QGeoCodeReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeocodereply_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGeoCodeReplyPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QGeoCodeReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QGeoCodeReplyPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCodeReplyPrivate: a plain Python object standing
  in front of one C++ QGeoCodeReplyPrivate.

  What exists
  -----------

  Every function of Qt's QGeoCodeReplyPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'get'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QGeoCodeReplyPrivate
  that Python can read are attributes, 7 in all: 'error', 'errorString',
  'isFinished', 'viewport', 'locations', 'limit', 'offset'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoCodeReplyPrivate *QGeoCodeReplyPrivate::get(QGeoCodeReply
    &reply)': takes in Python what 'const QGeoCodeReplyPrivate
    *QGeoCodeReplyPrivate::get(const QGeoCodeReply &reply)' takes.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoCodeReplyPrivate is created at the first use, not by
    'QGeoCodeReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoCodeReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoCodeReply)
  def get(reply: QGeoCodeReply) -> Optional[QGeoCodeReplyPrivate]:
    """
    Calls Qt's 'const QGeoCodeReplyPrivate *QGeoCodeReplyPrivate::get(const
    QGeoCodeReply &reply)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeocodereplyprivate.html#get

    Parameters
    ----------

    reply : QGeoCodeReply
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QGeoCodeReplyPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QGeoCodeReplyPrivate *QGeoCodeReplyPrivate::get(const
    #      QGeoCodeReply &reply)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN20QGeoCodeReplyPrivate3getERK13QGeoCodeReply',
        CuteMixin._addressOf(reply),
    )
    return QGeoCodeReplyPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoCodeReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoCodeReplyPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  error = Field()
  errorString = Field()
  isFinished = Field()
  viewport = Field()
  locations = Field()
  limit = Field()
  offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QGeoCodeReply.Error:
    """
    Reads Qt's data member 'QGeoCodeReply::Error
    QGeoCodeReplyPrivate::error'.
    """
    #  reads the data member QGeoCodeReply::Error QGeoCodeReplyPrivate::error
    return QGeoCodeReply.Error(self.uglySide.call(
        'ritual_get_20QGeoCodeReplyPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QGeoCodeReplyPrivate::errorString'.
    """
    #  reads the data member QString QGeoCodeReplyPrivate::errorString
    return self.uglySide.call(
        'ritual_get_20QGeoCodeReplyPrivate11errorString',
    )

  @isFinished.GET
  def _getIsFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoCodeReplyPrivate::isFinished'.
    """
    #  reads the data member bool QGeoCodeReplyPrivate::isFinished
    return self.uglySide.call(
        'ritual_get_20QGeoCodeReplyPrivate10isFinished',
    )

  @viewport.GET
  def _getViewport(self) -> QGeoShape:
    """
    Reads Qt's data member 'QGeoShape QGeoCodeReplyPrivate::viewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoCodeReplyPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoShape QGeoCodeReplyPrivate::viewport
    address = self.uglySide.call(
        'ritual_get_20QGeoCodeReplyPrivate8viewport',
    )
    from ..QtPositioning import QGeoShape
    return QGeoShape._cuteInside(address, self)

  @locations.GET
  def _getLocations(self) -> QList[QGeoLocation]:
    """
    Reads Qt's data member 'QList<QGeoLocation>
    QGeoCodeReplyPrivate::locations' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoCodeReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoLocation>
    #      QGeoCodeReplyPrivate::locations
    address = self.uglySide.call(
        'ritual_get_20QGeoCodeReplyPrivate9locations',
    )
    from ..QtPositioning import QGeoLocation
    return QList[QGeoLocation]._cuteInside(address, self)

  @limit.GET
  def _getLimit(self) -> int:
    """
    Reads Qt's data member 'qsizetype QGeoCodeReplyPrivate::limit'.
    """
    #  reads the data member qsizetype QGeoCodeReplyPrivate::limit
    return self.uglySide.call('ritual_get_20QGeoCodeReplyPrivate5limit')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QGeoCodeReplyPrivate::offset'.
    """
    #  reads the data member qsizetype QGeoCodeReplyPrivate::offset
    return self.uglySide.call('ritual_get_20QGeoCodeReplyPrivate6offset')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QGeoCodeReply.Error) -> None:
    """
    Writes Qt's data member 'QGeoCodeReply::Error
    QGeoCodeReplyPrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoCodeReply.Error):
      raise TypeException('error', value, QGeoCodeReply.Error)
    #  writes the data member QGeoCodeReply::Error
    #      QGeoCodeReplyPrivate::error
    self.uglySide.call(
        'ritual_set_20QGeoCodeReplyPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoCodeReplyPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QGeoCodeReplyPrivate::errorString
    self.uglySide.call(
        'ritual_set_20QGeoCodeReplyPrivate11errorString', value,
    )

  @isFinished.SET
  def _setIsFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoCodeReplyPrivate::isFinished'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinished', value, bool)
    #  writes the data member bool QGeoCodeReplyPrivate::isFinished
    self.uglySide.call(
        'ritual_set_20QGeoCodeReplyPrivate10isFinished', value,
    )

  @viewport.SET
  def _setViewport(self, value: QGeoShape) -> None:
    """
    Writes Qt's data member 'QGeoShape QGeoCodeReplyPrivate::viewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoShape
    if not isinstance(value, QGeoShape):
      raise TypeException('viewport', value, QGeoShape)
    #  writes the data member QGeoShape QGeoCodeReplyPrivate::viewport
    self.uglySide.call(
        'ritual_set_20QGeoCodeReplyPrivate8viewport', self._valueOf(value),
    )

  @locations.SET
  def _setLocations(self, value: QList[QGeoLocation]) -> None:
    """
    Writes Qt's data member 'QList<QGeoLocation>
    QGeoCodeReplyPrivate::locations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoLocation
    if isinstance(value, (list, tuple)):
      value = QList[QGeoLocation](value)
    if not isinstance(value, QList[QGeoLocation]):
      raise TypeException('locations', value, QList[QGeoLocation])
    #  writes the data member QList<QGeoLocation>
    #      QGeoCodeReplyPrivate::locations
    self.uglySide.call(
        'ritual_set_20QGeoCodeReplyPrivate9locations', self._valueOf(value),
    )

  @limit.SET
  def _setLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QGeoCodeReplyPrivate::limit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('limit', value, int)
    #  writes the data member qsizetype QGeoCodeReplyPrivate::limit
    self.uglySide.call('ritual_set_20QGeoCodeReplyPrivate5limit', value)

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QGeoCodeReplyPrivate::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member qsizetype QGeoCodeReplyPrivate::offset
    self.uglySide.call('ritual_set_20QGeoCodeReplyPrivate6offset', value)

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
    'QGeoCodeReplyPrivate::QGeoCodeReplyPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocodereplyprivate.html#QGeoCodeReplyPrivate
    """
    #  QGeoCodeReplyPrivate::QGeoCodeReplyPrivate()
    self._noteCreation(QGeoCodeReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QGeoCodeReplyPrivateC1Ev',
    ))

  @overload(QGeoCodeReply.Error, str)
  def __init__(self, error: QGeoCodeReply.Error, errorString: str) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCodeReplyPrivate::QGeoCodeReplyPrivate(QGeoCodeReply::Error error,
    const QString &errorString)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocodereplyprivate.html#QGeoCodeReplyPrivate

    Parameters
    ----------

    error : QGeoCodeReply.Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QGeoCodeReplyPrivate::QGeoCodeReplyPrivate(QGeoCodeReply::Error error,
    #      const QString &errorString)
    self._noteCreation(QGeoCodeReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN20QGeoCodeReplyPrivateC1EN13QGeoCodeReply5ErrorERK7QStrin'
        'g',
        error.value, errorString,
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
