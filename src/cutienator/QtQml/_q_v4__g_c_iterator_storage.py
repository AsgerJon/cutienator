"""
QV4::GCIteratorStorage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::GCIteratorStorage to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class GCIteratorStorage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::GCIteratorStorage: a plain Python object
  standing in front of one C++ QV4::GCIteratorStorage.

  What exists
  -----------

  No function of Qt's QV4::GCIteratorStorage yet. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QV4::GCIteratorStorage that Python can read are
  attributes, 1 in all: 'it'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  3 of the 3 functions Qt declares: 3 leans on 'QV4.

  What to expect
  --------------

  - The C++ QV4::GCIteratorStorage is created at the first use, not by
    'QV4::GCIteratorStorage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::GCIteratorStorage.
  - Each name of Qt's QV4::GCIteratorStorage that has no cute function yet,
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
  __qt_class__ = 'QV4::GCIteratorStorage'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::GCIteratorStorage, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  it = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @it.GET
  def _getIt(self) -> QV4.PersistentValueStorage.Iterator:
    """
    Reads Qt's data member 'QV4::PersistentValueStorage::Iterator
    QV4::GCIteratorStorage::it' in place: what it gives stands for the member
    itself, and a change made through it changes this QV4::GCIteratorStorage.
    It keeps this object alive while it is held.
    """
    #  reads the data member PersistentValueStorage::Iterator
    #      QV4::GCIteratorStorage::it
    address = self.uglySide.call('ritual_get_3QV417GCIteratorStorage2it')
    return QV4.PersistentValueStorage.Iterator._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    - Qt's 'QV4::GCIteratorStorage::GCIteratorStorage()': leans on
      'QV4::PersistentValueStorage::Iterator::Iterator(void*, int)', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    - Qt's 'QV4::GCIteratorStorage::GCIteratorStorage(const
      QV4::GCIteratorStorage &other)': leans on
      'QV4::PersistentValueStorage::Iterator::Iterator(QV4::
      PersistentValueStorage::Iterator const&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.GCIteratorStorage.__init__' has no cute function yet. Qt's "
        "'QV4::GCIteratorStorage::GCIteratorStorage()': leans on "
        "'QV4::PersistentValueStorage::Iterator::Iterator(void*, int)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'QV4::GCIteratorStorage::GCIteratorStorage(const "
        "QV4::GCIteratorStorage &other)': leans on "
        "'QV4::PersistentValueStorage::Iterator::Iterator(QV4::PersistentVal"
        "ueStorage::Iterator const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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
