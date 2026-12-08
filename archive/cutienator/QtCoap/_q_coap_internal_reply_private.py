"""
QCoapInternalReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapinternalreply_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCoapInternalReplyPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QtCoap, QCoapInternalMessagePrivate


class QCoapInternalReplyPrivate(QCoapInternalMessagePrivate):
  """
  The cute side of Qt's QCoapInternalReplyPrivate: a plain Python object
  standing in front of one C++ QCoapInternalReplyPrivate.

  It is built on the cute 'QCoapInternalMessagePrivate', as Qt's
  QCoapInternalReplyPrivate is built on Qt's QCoapInternalMessagePrivate, and
  has everything that class has.

  What exists
  -----------

  No function of Qt's QCoapInternalReplyPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCoapInternalReplyPrivate that Python can read are attributes, 2 in all:
  'responseCode', 'senderAddress'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QCoapInternalReplyPrivate is created at the first use, not by
    'QCoapInternalReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoapInternalReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapInternalReplyPrivate'

  #  A C++ QCoapInternalReplyPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapInternalReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapInternalReplyPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  responseCode = Field()
  senderAddress = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @responseCode.GET
  def _getResponseCode(self) -> QtCoap.ResponseCode:
    """
    Reads Qt's data member 'QtCoap::ResponseCode
    QCoapInternalReplyPrivate::responseCode'.
    """
    #  reads the data member QtCoap::ResponseCode
    #      QCoapInternalReplyPrivate::responseCode
    return QtCoap.ResponseCode(self.uglySide.call(
        'ritual_get_25QCoapInternalReplyPrivate12responseCode',
    ))

  @senderAddress.GET
  def _getSenderAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QCoapInternalReplyPrivate::senderAddress' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCoapInternalReplyPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHostAddress
    #      QCoapInternalReplyPrivate::senderAddress
    address = self.uglySide.call(
        'ritual_get_25QCoapInternalReplyPrivate13senderAddress',
    )
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @responseCode.SET
  def _setResponseCode(self, value: QtCoap.ResponseCode) -> None:
    """
    Writes Qt's data member 'QtCoap::ResponseCode
    QCoapInternalReplyPrivate::responseCode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtCoap.ResponseCode):
      raise TypeException('responseCode', value, QtCoap.ResponseCode)
    #  writes the data member QtCoap::ResponseCode
    #      QCoapInternalReplyPrivate::responseCode
    self.uglySide.call(
        'ritual_set_25QCoapInternalReplyPrivate12responseCode', value.value,
    )

  @senderAddress.SET
  def _setSenderAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QCoapInternalReplyPrivate::senderAddress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('senderAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QCoapInternalReplyPrivate::senderAddress
    self.uglySide.call(
        'ritual_set_25QCoapInternalReplyPrivate13senderAddress',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCoapInternalReplyPrivate::QCoapInternalReplyPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapinternalreplyprivate.html
    """
    #  QCoapInternalReplyPrivate::QCoapInternalReplyPrivate()
    self._noteCreation(QCoapInternalReplyPrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN25QCoapInternalReplyPrivateC1Ev',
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
