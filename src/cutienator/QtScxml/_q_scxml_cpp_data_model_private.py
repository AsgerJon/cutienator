"""
QScxmlCppDataModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcppdatamodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QScxmlCppDataModelPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QScxmlDataModelPrivate


class QScxmlCppDataModelPrivate(QScxmlDataModelPrivate):
  """
  The cute side of Qt's QScxmlCppDataModelPrivate: a plain Python object
  standing in front of one C++ QScxmlCppDataModelPrivate.

  It is built on the cute 'QScxmlDataModelPrivate', as Qt's
  QScxmlCppDataModelPrivate is built on Qt's QScxmlDataModelPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QScxmlCppDataModelPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QScxmlCppDataModelPrivate that Python can read are attributes, 1 in all:
  'event'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QScxmlCppDataModelPrivate is created at the first use, not by
    'QScxmlCppDataModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlCppDataModelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlCppDataModelPrivate'

  #  A C++ QScxmlCppDataModelPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlCppDataModelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlCppDataModelPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  event = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.GET
  def _getEvent(self) -> QScxmlEvent:
    """
    Reads Qt's data member 'QScxmlEvent QScxmlCppDataModelPrivate::event' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScxmlCppDataModelPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QScxmlEvent QScxmlCppDataModelPrivate::event
    address = self.uglySide.call(
        'ritual_get_25QScxmlCppDataModelPrivate5event',
    )
    from . import QScxmlEvent
    return QScxmlEvent._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.SET
  def _setEvent(self, value: QScxmlEvent) -> None:
    """
    Writes Qt's data member 'QScxmlEvent QScxmlCppDataModelPrivate::event'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QScxmlEvent
    if not isinstance(value, QScxmlEvent):
      raise TypeException('event', value, QScxmlEvent)
    #  writes the data member QScxmlEvent QScxmlCppDataModelPrivate::event
    self.uglySide.call(
        'ritual_set_25QScxmlCppDataModelPrivate5event', self._valueOf(value),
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
    'QScxmlCppDataModelPrivate::QScxmlCppDataModelPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcppdatamodelprivate.html
    """
    #  QScxmlCppDataModelPrivate::QScxmlCppDataModelPrivate()
    self._noteCreation(QScxmlCppDataModelPrivate, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN25QScxmlCppDataModelPrivateC1Ev',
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
