"""
QPlaceReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacereply_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceReplyPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QPlaceReply


class QPlaceReplyPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlaceReplyPrivate: a plain Python object standing in
  front of one C++ QPlaceReplyPrivate.

  C++ hands a QPlaceReplyPrivate around as a copy, so every C++
  QPlaceReplyPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPlaceReplyPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QPlaceReplyPrivate that
  Python can read are attributes, 3 in all: 'isFinished', 'error',
  'errorString'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceReplyPrivate::~QPlaceReplyPrivate()': the destructor: Python
    removes its C++ QPlaceReplyPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceReplyPrivate is created at the first use, not by
    'QPlaceReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceReplyPrivate back gives a copy the ritual made
    for Python, in a new cute QPlaceReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceReplyPrivate'

  #  Qt's '~QPlaceReplyPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPlaceReplyPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QPlaceReplyPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceReplyPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  isFinished = Field()
  error = Field()
  errorString = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isFinished.GET
  def _getIsFinished(self) -> bool:
    """
    Reads Qt's data member 'bool QPlaceReplyPrivate::isFinished'.
    """
    #  reads the data member bool QPlaceReplyPrivate::isFinished
    return self.uglySide.call('ritual_get_18QPlaceReplyPrivate10isFinished')

  @error.GET
  def _getError(self) -> QPlaceReply.Error:
    """
    Reads Qt's data member 'QPlaceReply::Error QPlaceReplyPrivate::error'.
    """
    #  reads the data member QPlaceReply::Error QPlaceReplyPrivate::error
    return QPlaceReply.Error(self.uglySide.call(
        'ritual_get_18QPlaceReplyPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceReplyPrivate::errorString'.
    """
    #  reads the data member QString QPlaceReplyPrivate::errorString
    return self.uglySide.call('ritual_get_18QPlaceReplyPrivate11errorString')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isFinished.SET
  def _setIsFinished(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlaceReplyPrivate::isFinished'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isFinished', value, bool)
    #  writes the data member bool QPlaceReplyPrivate::isFinished
    self.uglySide.call('ritual_set_18QPlaceReplyPrivate10isFinished', value)

  @error.SET
  def _setError(self, value: QPlaceReply.Error) -> None:
    """
    Writes Qt's data member 'QPlaceReply::Error QPlaceReplyPrivate::error'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPlaceReply.Error):
      raise TypeException('error', value, QPlaceReply.Error)
    #  writes the data member QPlaceReply::Error QPlaceReplyPrivate::error
    self.uglySide.call('ritual_set_18QPlaceReplyPrivate5error', value.value)

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceReplyPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QPlaceReplyPrivate::errorString
    self.uglySide.call('ritual_set_18QPlaceReplyPrivate11errorString', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceReplyPrivate:
    """
    Gives a new QPlaceReplyPrivate made by Qt's copy constructor: a C++
    QPlaceReplyPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceReplyPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceReplyPrivate:
    """As '__copy__': C++ copies a QPlaceReplyPrivate whole."""
    return QPlaceReplyPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceReplyPrivate::QPlaceReplyPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacereplyprivate.html#QPlaceReplyPrivate
    """
    #  QPlaceReplyPrivate::QPlaceReplyPrivate()
    self._noteCreation(QPlaceReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN18QPlaceReplyPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceReplyPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceReplyPrivate::QPlaceReplyPrivate(const QPlaceReplyPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacereplyprivate.html#QPlaceReplyPrivate

    Parameters
    ----------

    other : QPlaceReplyPrivate
      Passed on as a value: Qt reads the C++ QPlaceReplyPrivate, which stays
      Python's own.
    """
    #  QPlaceReplyPrivate::QPlaceReplyPrivate(const QPlaceReplyPrivate
    #      &other)
    self._noteCreation(QPlaceReplyPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN18QPlaceReplyPrivateC1ERKS_',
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
