"""
QHostInfoRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QHostInfoRunnable to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList, QRunnable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QHostInfoRunnable(QRunnable):
  """
  The cute side of Qt's QHostInfoRunnable: a plain Python object standing in
  front of one C++ QHostInfoRunnable.

  It is built on the cute 'QRunnable', as Qt's QHostInfoRunnable is built on
  Qt's QRunnable, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHostInfoRunnable that has a ritual and that Python
  can call so far, 1 name in all: 'run'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QHostInfoRunnable that Python can read are attributes, 2 in
  all: 'toBeLookedUp', 'id'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHostInfoRunnable::~QHostInfoRunnable()': the destructor: Python
    never removes a C++ QHostInfoRunnable.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QHostInfoRunnable is created at the first use, not by
    'QHostInfoRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHostInfoRunnable.
  - Each name of Qt's QHostInfoRunnable that has no cute function yet,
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
  __qt_class__ = 'QHostInfoRunnable'

  #  A C++ QHostInfoRunnable Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHostInfoRunnable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHostInfoRunnable, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  toBeLookedUp = Field()
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @toBeLookedUp.GET
  def _getToBeLookedUp(self) -> str:
    """
    Reads Qt's data member 'QString QHostInfoRunnable::toBeLookedUp'.
    """
    #  reads the data member QString QHostInfoRunnable::toBeLookedUp
    return self.uglySide.call('ritual_get_17QHostInfoRunnable12toBeLookedUp')

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QHostInfoRunnable::id'.
    """
    #  reads the data member int QHostInfoRunnable::id
    return self.uglySide.call('ritual_get_17QHostInfoRunnable2id')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @toBeLookedUp.SET
  def _setToBeLookedUp(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHostInfoRunnable::toBeLookedUp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('toBeLookedUp', value, str)
    #  writes the data member QString QHostInfoRunnable::toBeLookedUp
    self.uglySide.call('ritual_set_17QHostInfoRunnable12toBeLookedUp', value)

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHostInfoRunnable::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QHostInfoRunnable::id
    self.uglySide.call('ritual_set_17QHostInfoRunnable2id', value)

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
    Qt's 'QHostInfoRunnable::QHostInfoRunnable(const QString &hn, int i,
    const QObject *receiver, QtPrivate::SlotObjUniquePtr slotObj)': the
    compiler refuses its ritual as it would be written here: call to deleted
    constructor of 'QtPrivate::SlotObjUniquePtr' (aka
    'std::unique_ptr<QSlotObjectBase, QSlotObjectBase::Deleter>').
    """
    raise NotImplementedError(
        "'QHostInfoRunnable.__init__' has no cute function yet. Qt's "
        "'QHostInfoRunnable::QHostInfoRunnable(const QString &hn, int i, "
        "const QObject *receiver, QtPrivate::SlotObjUniquePtr slotObj)': "
        "the compiler refuses its ritual as it would be written here: call "
        "to deleted constructor of 'QtPrivate::SlotObjUniquePtr' (aka "
        "'std::unique_ptr<QSlotObjectBase, QSlotObjectBase::Deleter>').")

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

  def run(self) -> None:
    """
    Calls Qt's 'void QHostInfoRunnable::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinforunnable.html#run
    """
    #  void QHostInfoRunnable::run()
    self.uglySide.call('ritual_ZN17QHostInfoRunnable3runEv')


#  Qt's 'QList<QHostInfoRunnable *>': the list of QHostInfoRunnable, which
#  'QList[QHostInfoRunnable]' gives. It is made here, so that there is one as
#  soon as there can be a QHostInfoRunnable.
QList.createSpecialization(
    QHostInfoRunnable, 'address',
    make='ritual_list_make_QHostInfoRunnable_ptr',
    add='ritual_list_add_QHostInfoRunnable_ptr',
    size='ritual_list_size_QHostInfoRunnable_ptr',
    at='ritual_list_at_QHostInfoRunnable_ptr',
    drop='ritual_list_drop_QHostInfoRunnable_ptr',
)
