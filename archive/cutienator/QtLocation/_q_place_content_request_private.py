"""
QPlaceContentRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacecontentrequest_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlaceContentRequestPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData
from . import QPlaceContent


class QPlaceContentRequestPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceContentRequestPrivate: a plain Python object
  standing in front of one C++ QPlaceContentRequestPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceContentRequestPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceContentRequestPrivate around as a copy, so every C++
  QPlaceContentRequestPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QPlaceContentRequestPrivate that has a ritual and
  that Python can call so far, 2 names in all: '__eq__', 'clear'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceContentRequestPrivate that Python can read are attributes, 4 in all:
  'contentType', 'placeId', 'contentContext', 'limit'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceContentRequestPrivate::~QPlaceContentRequestPrivate()': the
    destructor: Python removes its C++ QPlaceContentRequestPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceContentRequestPrivate is created at the first use, not by
    'QPlaceContentRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceContentRequestPrivate back gives a copy the
    ritual made for Python, in a new cute QPlaceContentRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceContentRequestPrivate'

  #  Qt's '~QPlaceContentRequestPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QPlaceContentRequestPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QPlaceContentRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceContentRequestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  contentType = Field()
  placeId = Field()
  contentContext = Field()
  limit = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentType.GET
  def _getContentType(self) -> QPlaceContent.Type:
    """
    Reads Qt's data member 'QPlaceContent::Type
    QPlaceContentRequestPrivate::contentType'.
    """
    #  reads the data member QPlaceContent::Type
    #      QPlaceContentRequestPrivate::contentType
    return QPlaceContent.Type(self.uglySide.call(
        'ritual_get_27QPlaceContentRequestPrivate11contentType',
    ))

  @placeId.GET
  def _getPlaceId(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceContentRequestPrivate::placeId'.
    """
    #  reads the data member QString QPlaceContentRequestPrivate::placeId
    return self.uglySide.call(
        'ritual_get_27QPlaceContentRequestPrivate7placeId',
    )

  @contentContext.GET
  def _getContentContext(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QPlaceContentRequestPrivate::contentContext' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPlaceContentRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant
    #      QPlaceContentRequestPrivate::contentContext
    address = self.uglySide.call(
        'ritual_get_27QPlaceContentRequestPrivate14contentContext',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @limit.GET
  def _getLimit(self) -> int:
    """
    Reads Qt's data member 'int QPlaceContentRequestPrivate::limit'.
    """
    #  reads the data member int QPlaceContentRequestPrivate::limit
    return self.uglySide.call(
        'ritual_get_27QPlaceContentRequestPrivate5limit',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentType.SET
  def _setContentType(self, value: QPlaceContent.Type) -> None:
    """
    Writes Qt's data member 'QPlaceContent::Type
    QPlaceContentRequestPrivate::contentType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPlaceContent.Type):
      raise TypeException('contentType', value, QPlaceContent.Type)
    #  writes the data member QPlaceContent::Type
    #      QPlaceContentRequestPrivate::contentType
    self.uglySide.call(
        'ritual_set_27QPlaceContentRequestPrivate11contentType', value.value,
    )

  @placeId.SET
  def _setPlaceId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceContentRequestPrivate::placeId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeId', value, str)
    #  writes the data member QString QPlaceContentRequestPrivate::placeId
    self.uglySide.call(
        'ritual_set_27QPlaceContentRequestPrivate7placeId', value,
    )

  @contentContext.SET
  def _setContentContext(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QPlaceContentRequestPrivate::contentContext'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('contentContext', value, QVariant)
    #  writes the data member QVariant
    #      QPlaceContentRequestPrivate::contentContext
    self.uglySide.call(
        'ritual_set_27QPlaceContentRequestPrivate14contentContext',
        self._valueOf(value),
    )

  @limit.SET
  def _setLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlaceContentRequestPrivate::limit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('limit', value, int)
    #  writes the data member int QPlaceContentRequestPrivate::limit
    self.uglySide.call(
        'ritual_set_27QPlaceContentRequestPrivate5limit', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceContentRequestPrivate:
    """
    Gives a new QPlaceContentRequestPrivate made by Qt's copy constructor: a
    C++ QPlaceContentRequestPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QPlaceContentRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceContentRequestPrivate:
    """As '__copy__': C++ copies a QPlaceContentRequestPrivate whole."""
    return QPlaceContentRequestPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceContentRequestPrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceContentRequestPrivate::operator==(const
    QPlaceContentRequestPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontentrequestprivate.html#operator==

    Parameters
    ----------

    other : QPlaceContentRequestPrivate
      Passed on as a value: Qt reads the C++ QPlaceContentRequestPrivate,
      which stays Python's own.
    """
    #  bool QPlaceContentRequestPrivate::operator==(const
    #      QPlaceContentRequestPrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK27QPlaceContentRequestPrivateeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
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
    Notes what was given, for Qt's
    'QPlaceContentRequestPrivate::QPlaceContentRequestPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontentrequestprivate.html
    """
    #  QPlaceContentRequestPrivate::QPlaceContentRequestPrivate()
    self._noteCreation(QPlaceContentRequestPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN27QPlaceContentRequestPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceContentRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceContentRequestPrivate::QPlaceContentRequestPrivate(const
    QPlaceContentRequestPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontentrequestprivate.html

    Parameters
    ----------

    other : QPlaceContentRequestPrivate
      Passed on as a value: Qt reads the C++ QPlaceContentRequestPrivate,
      which stays Python's own.
    """
    #  QPlaceContentRequestPrivate::QPlaceContentRequestPrivate(const
    #      QPlaceContentRequestPrivate &other)
    self._noteCreation(QPlaceContentRequestPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN27QPlaceContentRequestPrivateC1ERKS_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QPlaceContentRequestPrivate::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontentrequestprivate.html#clear
    """
    #  void QPlaceContentRequestPrivate::clear()
    self.uglySide.call('ritual_ZN27QPlaceContentRequestPrivate5clearEv')
