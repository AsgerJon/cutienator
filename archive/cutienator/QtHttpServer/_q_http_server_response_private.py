"""
QHttpServerResponsePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverresponse_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerResponsePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QHttpServerResponder


class QHttpServerResponsePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerResponsePrivate: a plain Python object
  standing in front of one C++ QHttpServerResponsePrivate.

  C++ hands a QHttpServerResponsePrivate around as a copy, so every C++
  QHttpServerResponsePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QHttpServerResponsePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QHttpServerResponsePrivate that Python can read are attributes, 3 in all:
  'data', 'statusCode', 'headers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerResponsePrivate::QHttpServerResponsePrivate(QByteArray
    &&d, const QHttpServerResponse::StatusCode sc)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QHttpServerResponsePrivate::QHttpServerResponsePrivate(const
    QHttpServerResponse::StatusCode sc)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QHttpServerResponsePrivate::~QHttpServerResponsePrivate()': the
    destructor: Python removes its C++ QHttpServerResponsePrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QHttpServerResponsePrivate is created at the first use, not by
    'QHttpServerResponsePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerResponsePrivate back gives a copy the
    ritual made for Python, in a new cute QHttpServerResponsePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerResponsePrivate'

  #  Qt's '~QHttpServerResponsePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QHttpServerResponsePrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QHttpServerResponsePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerResponsePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  data = Field()
  statusCode = Field()
  headers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpServerResponsePrivate::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerResponsePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QHttpServerResponsePrivate::data
    address = self.uglySide.call(
        'ritual_get_26QHttpServerResponsePrivate4data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @statusCode.GET
  def _getStatusCode(self) -> QHttpServerResponder.StatusCode:
    """
    Reads Qt's data member 'QHttpServerResponse::StatusCode
    QHttpServerResponsePrivate::statusCode'.
    """
    #  reads the data member QHttpServerResponse::StatusCode
    #      QHttpServerResponsePrivate::statusCode
    return QHttpServerResponder.StatusCode(self.uglySide.call(
        'ritual_get_26QHttpServerResponsePrivate10statusCode',
    ))

  @headers.GET
  def _getHeaders(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders QHttpServerResponsePrivate::headers'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerResponsePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHttpHeaders QHttpServerResponsePrivate::headers
    address = self.uglySide.call(
        'ritual_get_26QHttpServerResponsePrivate7headers',
    )
    from ..QtNetwork import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpServerResponsePrivate::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QHttpServerResponsePrivate::data
    self.uglySide.call(
        'ritual_set_26QHttpServerResponsePrivate4data', self._valueOf(value),
    )

  @statusCode.SET
  def _setStatusCode(self, value: QHttpServerResponder.StatusCode) -> None:
    """
    Writes Qt's data member 'QHttpServerResponse::StatusCode
    QHttpServerResponsePrivate::statusCode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpServerResponder.StatusCode):
      raise TypeException(
          'statusCode', value, QHttpServerResponder.StatusCode)
    #  writes the data member QHttpServerResponse::StatusCode
    #      QHttpServerResponsePrivate::statusCode
    self.uglySide.call(
        'ritual_set_26QHttpServerResponsePrivate10statusCode', value.value,
    )

  @headers.SET
  def _setHeaders(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders
    QHttpServerResponsePrivate::headers'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('headers', value, QHttpHeaders)
    #  writes the data member QHttpHeaders
    #      QHttpServerResponsePrivate::headers
    self.uglySide.call(
        'ritual_set_26QHttpServerResponsePrivate7headers',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerResponsePrivate:
    """
    Gives a new QHttpServerResponsePrivate made by Qt's copy constructor: a
    C++ QHttpServerResponsePrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QHttpServerResponsePrivate(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerResponsePrivate:
    """As '__copy__': C++ copies a QHttpServerResponsePrivate whole."""
    return QHttpServerResponsePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QHttpServerResponsePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerResponsePrivate::QHttpServerResponsePrivate(const
    QHttpServerResponsePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponseprivate.html

    Parameters
    ----------

    other : QHttpServerResponsePrivate
      Passed on as a value: Qt reads the C++ QHttpServerResponsePrivate,
      which stays Python's own.
    """
    #  QHttpServerResponsePrivate::QHttpServerResponsePrivate(const
    #      QHttpServerResponsePrivate &other)
    self._noteCreation(QHttpServerResponsePrivate, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN26QHttpServerResponsePrivateC1ERKS_',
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
