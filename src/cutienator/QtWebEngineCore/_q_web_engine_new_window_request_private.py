"""
QWebEngineNewWindowRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginenewwindowrequest_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineNewWindowRequestPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QWebEngineNewWindowRequest


class QWebEngineNewWindowRequestPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineNewWindowRequestPrivate: a plain Python
  object standing in front of one C++ QWebEngineNewWindowRequestPrivate.

  C++ hands a QWebEngineNewWindowRequestPrivate around as a copy, so every
  C++ QWebEngineNewWindowRequestPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QWebEngineNewWindowRequestPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'setHandled'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineNewWindowRequestPrivate that Python can read are attributes, 5 in
  all: 'destination', 'requestedGeometry', 'requestedUrl', 'isUserInitiated',
  'isRequestHandled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebEngineNewWindowRequestPrivate::~QWebEngineNewWindowRequestPrivate(
    )': the destructor: Python removes its C++
    QWebEngineNewWindowRequestPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebEngineNewWindowRequestPrivate is created at the first use,
    not by 'QWebEngineNewWindowRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineNewWindowRequestPrivate back gives a copy
    the ritual made for Python, in a new cute
    QWebEngineNewWindowRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineNewWindowRequestPrivate'

  #  Qt's '~QWebEngineNewWindowRequestPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QWebEngineNewWindowRequestPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QWebEngineNewWindowRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineNewWindowRequestPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  destination = Field()
  requestedGeometry = Field()
  requestedUrl = Field()
  isUserInitiated = Field()
  isRequestHandled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @destination.GET
  def _getDestination(self) -> QWebEngineNewWindowRequest.DestinationType:
    """
    Reads Qt's data member 'QWebEngineNewWindowRequest::DestinationType
    QWebEngineNewWindowRequestPrivate::destination'.
    """
    #  reads the data member QWebEngineNewWindowRequest::DestinationType
    #      QWebEngineNewWindowRequestPrivate::destination
    return QWebEngineNewWindowRequest.DestinationType(self.uglySide.call(
        'ritual_get_33QWebEngineNewWindowRequestPrivate11destination',
    ))

  @requestedGeometry.GET
  def _getRequestedGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QWebEngineNewWindowRequestPrivate::requestedGeometry' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWebEngineNewWindowRequestPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect
    #      QWebEngineNewWindowRequestPrivate::requestedGeometry
    address = self.uglySide.call(
        'ritual_get_33QWebEngineNewWindowRequestPrivate17requestedGeometry',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @requestedUrl.GET
  def _getRequestedUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineNewWindowRequestPrivate::requestedUrl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebEngineNewWindowRequestPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl
    #      QWebEngineNewWindowRequestPrivate::requestedUrl
    address = self.uglySide.call(
        'ritual_get_33QWebEngineNewWindowRequestPrivate12requestedUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @isUserInitiated.GET
  def _getIsUserInitiated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineNewWindowRequestPrivate::isUserInitiated'.
    """
    #  reads the data member bool
    #      QWebEngineNewWindowRequestPrivate::isUserInitiated
    return self.uglySide.call(
        'ritual_get_33QWebEngineNewWindowRequestPrivate15isUserInitiated',
    )

  @isRequestHandled.GET
  def _getIsRequestHandled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineNewWindowRequestPrivate::isRequestHandled'.
    """
    #  reads the data member bool
    #      QWebEngineNewWindowRequestPrivate::isRequestHandled
    return self.uglySide.call(
        'ritual_get_33QWebEngineNewWindowRequestPrivate16isRequestHandled',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @destination.SET
  def _setDestination(
      self,
      value: QWebEngineNewWindowRequest.DestinationType,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineNewWindowRequest::DestinationType
    QWebEngineNewWindowRequestPrivate::destination'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineNewWindowRequest.DestinationType):
      raise TypeException(
          'destination', value, QWebEngineNewWindowRequest.DestinationType)
    #  writes the data member QWebEngineNewWindowRequest::DestinationType
    #      QWebEngineNewWindowRequestPrivate::destination
    self.uglySide.call(
        'ritual_set_33QWebEngineNewWindowRequestPrivate11destination',
        value.value,
    )

  @requestedGeometry.SET
  def _setRequestedGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QWebEngineNewWindowRequestPrivate::requestedGeometry'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('requestedGeometry', value, QRect)
    #  writes the data member QRect
    #      QWebEngineNewWindowRequestPrivate::requestedGeometry
    self.uglySide.call(
        'ritual_set_33QWebEngineNewWindowRequestPrivate17requestedGeometry',
        self._valueOf(value),
    )

  @requestedUrl.SET
  def _setRequestedUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineNewWindowRequestPrivate::requestedUrl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('requestedUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineNewWindowRequestPrivate::requestedUrl
    self.uglySide.call(
        'ritual_set_33QWebEngineNewWindowRequestPrivate12requestedUrl',
        self._valueOf(value),
    )

  @isUserInitiated.SET
  def _setIsUserInitiated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineNewWindowRequestPrivate::isUserInitiated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isUserInitiated', value, bool)
    #  writes the data member bool
    #      QWebEngineNewWindowRequestPrivate::isUserInitiated
    self.uglySide.call(
        'ritual_set_33QWebEngineNewWindowRequestPrivate15isUserInitiated',
        value,
    )

  @isRequestHandled.SET
  def _setIsRequestHandled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineNewWindowRequestPrivate::isRequestHandled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isRequestHandled', value, bool)
    #  writes the data member bool
    #      QWebEngineNewWindowRequestPrivate::isRequestHandled
    self.uglySide.call(
        'ritual_set_33QWebEngineNewWindowRequestPrivate16isRequestHandled',
        value,
    )

  def setHandled(self) -> None:
    """
    Calls Qt's 'void QWebEngineNewWindowRequestPrivate::setHandled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginenewwindowrequestprivate.html#setHandled
    """
    #  void QWebEngineNewWindowRequestPrivate::setHandled()
    self.uglySide.call(
        'ritual_ZN33QWebEngineNewWindowRequestPrivate10setHandledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineNewWindowRequestPrivate:
    """
    Gives a new QWebEngineNewWindowRequestPrivate made by Qt's copy
    constructor: a C++ QWebEngineNewWindowRequestPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineNewWindowRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineNewWindowRequestPrivate:
    """As '__copy__': C++ copies a QWebEngineNewWindowRequestPrivate whole."""
    return QWebEngineNewWindowRequestPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineNewWindowRequestPrivate::QWebEngineNewWindowRequestPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginenewwindowrequestprivate.html
    """
    #  QWebEngineNewWindowRequestPrivate::QWebEngineNewWindowRequestPrivate()
    self._noteCreation(
        QWebEngineNewWindowRequestPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN33QWebEngineNewWindowRequestPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineNewWindowRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineNewWindowRequestPrivate::QWebEngineNewWindowRequestPrivate(
    const QWebEngineNewWindowRequestPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginenewwindowrequestprivate.html

    Parameters
    ----------

    other : QWebEngineNewWindowRequestPrivate
      Passed on as a value: Qt reads the C++
      QWebEngineNewWindowRequestPrivate, which stays Python's own.
    """
    #  QWebEngineNewWindowRequestPrivate::
    #      QWebEngineNewWindowRequestPrivate(const
    #      QWebEngineNewWindowRequestPrivate &other)
    self._noteCreation(
        QWebEngineNewWindowRequestPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN33QWebEngineNewWindowRequestPrivateC1ERKS_',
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
