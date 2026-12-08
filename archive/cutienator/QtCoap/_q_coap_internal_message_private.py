"""
QCoapInternalMessagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapinternalmessage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCoapInternalMessagePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate


class QCoapInternalMessagePrivate(QObjectPrivate):
  """
  The cute side of Qt's QCoapInternalMessagePrivate: a plain Python object
  standing in front of one C++ QCoapInternalMessagePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QCoapInternalMessagePrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QCoapInternalMessagePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCoapInternalMessagePrivate that Python can read are attributes, 4 in all:
  'message', 'currentBlockNumber', 'hasNextBlock', 'blockSize'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCoapInternalMessagePrivate::~QCoapInternalMessagePrivate()': the
    destructor: Python never removes a C++ QCoapInternalMessagePrivate.

  What to expect
  --------------

  - The C++ QCoapInternalMessagePrivate is created at the first use, not by
    'QCoapInternalMessagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoapInternalMessagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapInternalMessagePrivate'

  #  A C++ QCoapInternalMessagePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapInternalMessagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapInternalMessagePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  message = Field()
  currentBlockNumber = Field()
  hasNextBlock = Field()
  blockSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @message.GET
  def _getMessage(self) -> QCoapMessage:
    """
    Reads Qt's data member 'QCoapMessage
    QCoapInternalMessagePrivate::message' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCoapInternalMessagePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCoapMessage
    #      QCoapInternalMessagePrivate::message
    address = self.uglySide.call(
        'ritual_get_27QCoapInternalMessagePrivate7message',
    )
    from . import QCoapMessage
    return QCoapMessage._cuteInside(address, self)

  @currentBlockNumber.GET
  def _getCurrentBlockNumber(self) -> int:
    """
    Reads Qt's data member 'uint
    QCoapInternalMessagePrivate::currentBlockNumber'.
    """
    #  reads the data member uint
    #      QCoapInternalMessagePrivate::currentBlockNumber
    return self.uglySide.call(
        'ritual_get_27QCoapInternalMessagePrivate18currentBlockNumber',
    )

  @hasNextBlock.GET
  def _getHasNextBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QCoapInternalMessagePrivate::hasNextBlock'.
    """
    #  reads the data member bool QCoapInternalMessagePrivate::hasNextBlock
    return self.uglySide.call(
        'ritual_get_27QCoapInternalMessagePrivate12hasNextBlock',
    )

  @blockSize.GET
  def _getBlockSize(self) -> int:
    """
    Reads Qt's data member 'uint QCoapInternalMessagePrivate::blockSize'.
    """
    #  reads the data member uint QCoapInternalMessagePrivate::blockSize
    return self.uglySide.call(
        'ritual_get_27QCoapInternalMessagePrivate9blockSize',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @message.SET
  def _setMessage(self, value: QCoapMessage) -> None:
    """
    Writes Qt's data member 'QCoapMessage
    QCoapInternalMessagePrivate::message'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCoapMessage
    if not isinstance(value, QCoapMessage):
      raise TypeException('message', value, QCoapMessage)
    #  writes the data member QCoapMessage
    #      QCoapInternalMessagePrivate::message
    self.uglySide.call(
        'ritual_set_27QCoapInternalMessagePrivate7message',
        self._valueOf(value),
    )

  @currentBlockNumber.SET
  def _setCurrentBlockNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QCoapInternalMessagePrivate::currentBlockNumber'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentBlockNumber', value, int)
    #  writes the data member uint
    #      QCoapInternalMessagePrivate::currentBlockNumber
    self.uglySide.call(
        'ritual_set_27QCoapInternalMessagePrivate18currentBlockNumber',
        value,
    )

  @hasNextBlock.SET
  def _setHasNextBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCoapInternalMessagePrivate::hasNextBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasNextBlock', value, bool)
    #  writes the data member bool QCoapInternalMessagePrivate::hasNextBlock
    self.uglySide.call(
        'ritual_set_27QCoapInternalMessagePrivate12hasNextBlock', value,
    )

  @blockSize.SET
  def _setBlockSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QCoapInternalMessagePrivate::blockSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockSize', value, int)
    #  writes the data member uint QCoapInternalMessagePrivate::blockSize
    self.uglySide.call(
        'ritual_set_27QCoapInternalMessagePrivate9blockSize', value,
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
    'QCoapInternalMessagePrivate::QCoapInternalMessagePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapinternalmessageprivate.html
    """
    #  QCoapInternalMessagePrivate::QCoapInternalMessagePrivate()
    self._noteCreation(QCoapInternalMessagePrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN27QCoapInternalMessagePrivateC1Ev',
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
