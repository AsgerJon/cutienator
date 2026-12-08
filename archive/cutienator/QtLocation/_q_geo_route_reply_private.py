"""
QGeoRouteReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeoroutereply_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoRouteReplyPrivate to be private: it declares the class in a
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
from . import QGeoRouteReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QGeoRouteRequest
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoRouteRequest = WAIT['QGeoRouteRequest']


class QGeoRouteReplyPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoRouteReplyPrivate: a plain Python object standing
  in front of one C++ QGeoRouteReplyPrivate.

  What exists
  -----------

  No function of Qt's QGeoRouteReplyPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QGeoRouteReplyPrivate
  that Python can read are attributes, 5 in all: 'error', 'errorString',
  'isFinished', 'request', 'routes'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoRouteReplyPrivate is created at the first use, not by
    'QGeoRouteReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoRouteReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoRouteReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoRouteReplyPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  error = Field()
  errorString = Field()
  isFinished = Field()
  request = Field()
  routes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QGeoRouteReply.Error:
    """
    Reads Qt's data member 'QGeoRouteReply::Error
    QGeoRouteReplyPrivate::error'.
    """
    #  reads the data member QGeoRouteReply::Error
    #      QGeoRouteReplyPrivate::error
    return QGeoRouteReply.Error(self.uglySide.call(
        'ritual_get_21QGeoRouteReplyPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QGeoRouteReplyPrivate::errorString'.
    """
    #  reads the data member QString QGeoRouteReplyPrivate::errorString
    return self.uglySide.call(
        'ritual_get_21QGeoRouteReplyPrivate11errorString',
    )

  @isFinished.GET
  def _getIsFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoRouteReplyPrivate::isFinished'.
    """
    #  reads the data member bool QGeoRouteReplyPrivate::isFinished
    return self.uglySide.call(
        'ritual_get_21QGeoRouteReplyPrivate10isFinished',
    )

  @request.GET
  def _getRequest(self) -> QGeoRouteRequest:
    """
    Reads Qt's data member 'QGeoRouteRequest QGeoRouteReplyPrivate::request'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRouteReplyPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoRouteRequest QGeoRouteReplyPrivate::request
    address = self.uglySide.call(
        'ritual_get_21QGeoRouteReplyPrivate7request',
    )
    from . import QGeoRouteRequest
    return QGeoRouteRequest._cuteInside(address, self)

  @routes.GET
  def _getRoutes(self) -> QList[QGeoRoute]:
    """
    Reads Qt's data member 'QList<QGeoRoute> QGeoRouteReplyPrivate::routes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRouteReplyPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QGeoRoute> QGeoRouteReplyPrivate::routes
    address = self.uglySide.call('ritual_get_21QGeoRouteReplyPrivate6routes')
    from . import QGeoRoute
    return QList[QGeoRoute]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QGeoRouteReply.Error) -> None:
    """
    Writes Qt's data member 'QGeoRouteReply::Error
    QGeoRouteReplyPrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteReply.Error):
      raise TypeException('error', value, QGeoRouteReply.Error)
    #  writes the data member QGeoRouteReply::Error
    #      QGeoRouteReplyPrivate::error
    self.uglySide.call(
        'ritual_set_21QGeoRouteReplyPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoRouteReplyPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QGeoRouteReplyPrivate::errorString
    self.uglySide.call(
        'ritual_set_21QGeoRouteReplyPrivate11errorString', value,
    )

  @isFinished.SET
  def _setIsFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoRouteReplyPrivate::isFinished'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinished', value, bool)
    #  writes the data member bool QGeoRouteReplyPrivate::isFinished
    self.uglySide.call(
        'ritual_set_21QGeoRouteReplyPrivate10isFinished', value,
    )

  @request.SET
  def _setRequest(self, value: QGeoRouteRequest) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest
    QGeoRouteReplyPrivate::request'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoRouteRequest
    if not isinstance(value, QGeoRouteRequest):
      raise TypeException('request', value, QGeoRouteRequest)
    #  writes the data member QGeoRouteRequest QGeoRouteReplyPrivate::request
    self.uglySide.call(
        'ritual_set_21QGeoRouteReplyPrivate7request', self._valueOf(value),
    )

  @routes.SET
  def _setRoutes(self, value: QList[QGeoRoute]) -> None:
    """
    Writes Qt's data member 'QList<QGeoRoute> QGeoRouteReplyPrivate::routes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoRoute
    if isinstance(value, (list, tuple)):
      value = QList[QGeoRoute](value)
    if not isinstance(value, QList[QGeoRoute]):
      raise TypeException('routes', value, QList[QGeoRoute])
    #  writes the data member QList<QGeoRoute> QGeoRouteReplyPrivate::routes
    self.uglySide.call(
        'ritual_set_21QGeoRouteReplyPrivate6routes', self._valueOf(value),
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

  @overload(QGeoRouteRequest)
  def __init__(self, request: QGeoRouteRequest) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(const QGeoRouteRequest
    &request)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutereplyprivate.html#QGeoRouteReplyPrivate

    Parameters
    ----------

    request : QGeoRouteRequest
      Passed on as a value: Qt reads the C++ QGeoRouteRequest, which stays
      Python's own.
    """
    #  QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(const QGeoRouteRequest
    #      &request)
    self._noteCreation(QGeoRouteReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN21QGeoRouteReplyPrivateC1ERK16QGeoRouteRequest',
        self._valueOf(request),
    ))

  @overload(QGeoRouteReply.Error, str)
  def __init__(self, error: QGeoRouteReply.Error, errorString: str) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(QGeoRouteReply::Error
    error, QString errorString)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutereplyprivate.html#QGeoRouteReplyPrivate

    Parameters
    ----------

    error : QGeoRouteReply.Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QGeoRouteReplyPrivate::QGeoRouteReplyPrivate(QGeoRouteReply::Error
    #      error, QString errorString)
    self._noteCreation(QGeoRouteReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN21QGeoRouteReplyPrivateC1EN14QGeoRouteReply5ErrorE7QStrin'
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
