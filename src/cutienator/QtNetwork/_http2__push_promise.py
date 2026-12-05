"""
Http2::PushPromise binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/http2streams_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Http2::PushPromise to be private: it declares the class in a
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


class PushPromise(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Http2::PushPromise: a plain Python object standing in
  front of one C++ Http2::PushPromise.

  C++ hands a Http2::PushPromise around as a copy, so every C++
  Http2::PushPromise behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Http2::PushPromise yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's Http2::PushPromise that
  Python can read are attributes, 1 in all: 'reservedID'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Http2::PushPromise::~PushPromise()': the destructor: Python removes
    its C++ Http2::PushPromise by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Http2::PushPromise is created at the first use, not by
    'Http2::PushPromise(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Http2::PushPromise back gives a copy the ritual made
    for Python, in a new cute Http2::PushPromise.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Http2::PushPromise'

  #  Qt's '~Http2::PushPromise()'. Naming it makes this a value class: Python
  #  owns every C++ Http2::PushPromise behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5Http211PushPromiseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Http2::PushPromise, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  reservedID = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reservedID.GET
  def _getReservedID(self) -> int:
    """
    Reads Qt's data member 'quint32 Http2::PushPromise::reservedID'.
    """
    #  reads the data member quint32 Http2::PushPromise::reservedID
    return self.uglySide.call('ritual_get_5Http211PushPromise10reservedID')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reservedID.SET
  def _setReservedID(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 Http2::PushPromise::reservedID'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reservedID', value, int)
    #  writes the data member quint32 Http2::PushPromise::reservedID
    self.uglySide.call('ritual_set_5Http211PushPromise10reservedID', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PushPromise:
    """
    Gives a new Http2::PushPromise made by Qt's copy constructor: a C++
    Http2::PushPromise of its own, which Python owns, holding what this one
    holds.
    """
    return PushPromise(self)

  def __deepcopy__(self, memo: dict) -> PushPromise:
    """As '__copy__': C++ copies a Http2::PushPromise whole."""
    return PushPromise(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Http2::PushPromise::PushPromise()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/http2-pushpromise.html#PushPromise
    """
    #  Http2::PushPromise::PushPromise()
    self._noteCreation(PushPromise, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5Http211PushPromiseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PushPromise) -> None:
    """
    Notes what was given, for Qt's 'Http2::PushPromise::PushPromise(const
    Http2::PushPromise &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/http2-pushpromise.html#PushPromise

    Parameters
    ----------

    other : PushPromise
      Passed on as a value: Qt reads the C++ Http2::PushPromise, which stays
      Python's own.
    """
    #  Http2::PushPromise::PushPromise(const Http2::PushPromise &other)
    self._noteCreation(PushPromise, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5Http211PushPromiseC1ERKS0_',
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
