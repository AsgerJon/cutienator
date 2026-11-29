"""
QCollatorSortKeyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qcollator_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCollatorSortKeyPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QCollatorSortKeyPrivate(QSharedData):
  """
  The cute side of Qt's QCollatorSortKeyPrivate: a plain Python object
  standing in front of one C++ QCollatorSortKeyPrivate.

  It is built on the cute 'QSharedData', as Qt's QCollatorSortKeyPrivate is
  built on Qt's QSharedData, and has everything that class has.

  What exists
  -----------

  No function of Qt's QCollatorSortKeyPrivate yet. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QCollatorSortKeyPrivate that Python can read are
  attributes, 1 in all: 'm_key'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCollatorSortKeyPrivate::QCollatorSortKeyPrivate(CollatorKeyType
    &&list)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QCollatorSortKeyPrivate is created at the first use, not by
    'QCollatorSortKeyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCollatorSortKeyPrivate.
  - Each name of Qt's QCollatorSortKeyPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCollatorSortKeyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCollatorSortKeyPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_key = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.GET
  def _getM_key(self) -> QByteArray:
    """
    Reads Qt's data member 'CollatorKeyType QCollatorSortKeyPrivate::m_key'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCollatorSortKeyPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member CollatorKeyType QCollatorSortKeyPrivate::m_key
    address = self.uglySide.call(
        'ritual_get_23QCollatorSortKeyPrivate5m_key',
    )
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_key.SET
  def _setM_key(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'CollatorKeyType QCollatorSortKeyPrivate::m_key'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_key', value, QByteArray)
    #  writes the data member CollatorKeyType QCollatorSortKeyPrivate::m_key
    self.uglySide.call(
        'ritual_set_23QCollatorSortKeyPrivate5m_key', self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QCollatorSortKeyPrivate::QCollatorSortKeyPrivate(CollatorKeyType
    &&list)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QCollatorSortKeyPrivate.__init__' has no cute function yet. Qt's "
        "'QCollatorSortKeyPrivate::QCollatorSortKeyPrivate(CollatorKeyType "
        "&&list)': takes a type Python has no way to hand over yet.")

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
