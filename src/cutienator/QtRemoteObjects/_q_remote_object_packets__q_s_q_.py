"""
QRemoteObjectPackets::QSQ_ binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPackets::QSQ_ to be private: it declares the class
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


class QSQ_(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectPackets::QSQ_: a plain Python object
  standing in front of one C++ QRemoteObjectPackets::QSQ_.

  C++ hands a QRemoteObjectPackets::QSQ_ around as a copy, so every C++
  QRemoteObjectPackets::QSQ_ behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectPackets::QSQ_ yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectPackets::QSQ_ that Python can read are attributes, 3 in all:
  'typeName', 'valueTypeName', 'values'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectPackets::QSQ_::~QSQ_()': the destructor: Python
    removes its C++ QRemoteObjectPackets::QSQ_ by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'operator<<(QDataStream&,
  QtROSequentialContainer const&)', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QRemoteObjectPackets::QSQ_ is created at the first use, not by
    'QRemoteObjectPackets::QSQ_(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectPackets::QSQ_ back gives a copy the
    ritual made for Python, in a new cute QRemoteObjectPackets::QSQ_.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPackets::QSQ_'

  #  Qt's '~QRemoteObjectPackets::QSQ_()'. Naming it makes this a value
  #  class: Python owns every C++ QRemoteObjectPackets::QSQ_ behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QRemoteObjectPackets4QSQ_D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectPackets::QSQ_, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  typeName = Field()
  valueTypeName = Field()
  values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeName.GET
  def _getTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRemoteObjectPackets::QSQ_::typeName'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectPackets::QSQ_. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QRemoteObjectPackets::QSQ_::typeName
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QSQ_8typeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @valueTypeName.GET
  def _getValueTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::QSQ_::valueTypeName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectPackets::QSQ_. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::QSQ_::valueTypeName
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QSQ_13valueTypeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @values.GET
  def _getValues(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRemoteObjectPackets::QSQ_::values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectPackets::QSQ_. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QRemoteObjectPackets::QSQ_::values
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QSQ_6values',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeName.SET
  def _setTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::QSQ_::typeName'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('typeName', value, QByteArray)
    #  writes the data member QByteArray QRemoteObjectPackets::QSQ_::typeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QSQ_8typeName',
        self._valueOf(value),
    )

  @valueTypeName.SET
  def _setValueTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::QSQ_::valueTypeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('valueTypeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::QSQ_::valueTypeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QSQ_13valueTypeName',
        self._valueOf(value),
    )

  @values.SET
  def _setValues(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRemoteObjectPackets::QSQ_::values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('values', value, QByteArray)
    #  writes the data member QByteArray QRemoteObjectPackets::QSQ_::values
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QSQ_6values',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSQ_:
    """
    Gives a new QRemoteObjectPackets::QSQ_ made by Qt's copy constructor: a
    C++ QRemoteObjectPackets::QSQ_ of its own, which Python owns, holding
    what this one holds.
    """
    return QSQ_(self)

  def __deepcopy__(self, memo: dict) -> QSQ_:
    """As '__copy__': C++ copies a QRemoteObjectPackets::QSQ_ whole."""
    return QSQ_(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QSQ_::QSQ_()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qsq_.html#QSQ_
    """
    #  QRemoteObjectPackets::QSQ_::QSQ_()
    self._noteCreation(QSQ_, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets4QSQ_C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSQ_) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QSQ_::QSQ_(const
    QRemoteObjectPackets::QSQ_ &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qsq_.html#QSQ_

    Parameters
    ----------

    other : QSQ_
      Passed on as a value: Qt reads the C++ QRemoteObjectPackets::QSQ_,
      which stays Python's own.
    """
    #  QRemoteObjectPackets::QSQ_::QSQ_(const QRemoteObjectPackets::QSQ_
    #      &other)
    self._noteCreation(QSQ_, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets4QSQ_C1ERKS0_',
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
