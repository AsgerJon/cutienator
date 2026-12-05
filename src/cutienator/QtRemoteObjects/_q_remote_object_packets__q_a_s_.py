"""
QRemoteObjectPackets::QAS_ binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPackets::QAS_ to be private: it declares the class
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


class QAS_(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectPackets::QAS_: a plain Python object
  standing in front of one C++ QRemoteObjectPackets::QAS_.

  C++ hands a QRemoteObjectPackets::QAS_ around as a copy, so every C++
  QRemoteObjectPackets::QAS_ behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectPackets::QAS_ yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectPackets::QAS_ that Python can read are attributes, 4 in all:
  'typeName', 'keyTypeName', 'valueTypeName', 'values'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectPackets::QAS_::~QAS_()': the destructor: Python
    removes its C++ QRemoteObjectPackets::QAS_ by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'operator<<(QDataStream&,
  QtROAssociativeContainer const&)', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QRemoteObjectPackets::QAS_ is created at the first use, not by
    'QRemoteObjectPackets::QAS_(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectPackets::QAS_ back gives a copy the
    ritual made for Python, in a new cute QRemoteObjectPackets::QAS_.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPackets::QAS_'

  #  Qt's '~QRemoteObjectPackets::QAS_()'. Naming it makes this a value
  #  class: Python owns every C++ QRemoteObjectPackets::QAS_ behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QRemoteObjectPackets4QAS_D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectPackets::QAS_, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  typeName = Field()
  keyTypeName = Field()
  valueTypeName = Field()
  values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeName.GET
  def _getTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRemoteObjectPackets::QAS_::typeName'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectPackets::QAS_. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QRemoteObjectPackets::QAS_::typeName
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QAS_8typeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @keyTypeName.GET
  def _getKeyTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::QAS_::keyTypeName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectPackets::QAS_. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::QAS_::keyTypeName
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QAS_11keyTypeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @valueTypeName.GET
  def _getValueTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectPackets::QAS_::valueTypeName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectPackets::QAS_. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectPackets::QAS_::valueTypeName
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QAS_13valueTypeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @values.GET
  def _getValues(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRemoteObjectPackets::QAS_::values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectPackets::QAS_. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QRemoteObjectPackets::QAS_::values
    address = self.uglySide.call(
        'ritual_get_20QRemoteObjectPackets4QAS_6values',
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
    QRemoteObjectPackets::QAS_::typeName'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('typeName', value, QByteArray)
    #  writes the data member QByteArray QRemoteObjectPackets::QAS_::typeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QAS_8typeName',
        self._valueOf(value),
    )

  @keyTypeName.SET
  def _setKeyTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::QAS_::keyTypeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('keyTypeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::QAS_::keyTypeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QAS_11keyTypeName',
        self._valueOf(value),
    )

  @valueTypeName.SET
  def _setValueTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectPackets::QAS_::valueTypeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('valueTypeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectPackets::QAS_::valueTypeName
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QAS_13valueTypeName',
        self._valueOf(value),
    )

  @values.SET
  def _setValues(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRemoteObjectPackets::QAS_::values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('values', value, QByteArray)
    #  writes the data member QByteArray QRemoteObjectPackets::QAS_::values
    self.uglySide.call(
        'ritual_set_20QRemoteObjectPackets4QAS_6values',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAS_:
    """
    Gives a new QRemoteObjectPackets::QAS_ made by Qt's copy constructor: a
    C++ QRemoteObjectPackets::QAS_ of its own, which Python owns, holding
    what this one holds.
    """
    return QAS_(self)

  def __deepcopy__(self, memo: dict) -> QAS_:
    """As '__copy__': C++ copies a QRemoteObjectPackets::QAS_ whole."""
    return QAS_(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QAS_::QAS_()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qas_.html#QAS_
    """
    #  QRemoteObjectPackets::QAS_::QAS_()
    self._noteCreation(QAS_, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets4QAS_C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAS_) -> None:
    """
    Notes what was given, for Qt's 'QRemoteObjectPackets::QAS_::QAS_(const
    QRemoteObjectPackets::QAS_ &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpackets-qas_.html#QAS_

    Parameters
    ----------

    other : QAS_
      Passed on as a value: Qt reads the C++ QRemoteObjectPackets::QAS_,
      which stays Python's own.
    """
    #  QRemoteObjectPackets::QAS_::QAS_(const QRemoteObjectPackets::QAS_
    #      &other)
    self._noteCreation(QAS_, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN20QRemoteObjectPackets4QAS_C1ERKS0_',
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
