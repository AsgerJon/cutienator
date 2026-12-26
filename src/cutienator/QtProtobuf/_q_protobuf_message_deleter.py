"""
QProtobufMessageDeleter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufmessage.h, Qt 6.12.0. Changes made here are lost,
#  save '__call__', written by hand on 2026-12-26 (the ledger's P357), and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QProtobufMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QProtobufMessage = WAIT['QProtobufMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProtobufMessageDeleter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QProtobufMessageDeleter: a plain Python object
  standing in front of one C++ QProtobufMessageDeleter.

  C++ hands a QProtobufMessageDeleter around as a copy, so every C++
  QProtobufMessageDeleter behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QProtobufMessageDeleter that has a ritual and that
  Python can call so far, 1 name in all: '__call__'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QProtobufMessageDeleter::~QProtobufMessageDeleter()': the
    destructor: Python removes its C++ QProtobufMessageDeleter by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QProtobufMessageDeleter is created by
    'QProtobufMessageDeleter(...)' at once where it is handed a cute object,
    a list, a map or memory, which Qt reads as it is then, as C++ does; else
    at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QProtobufMessageDeleter back gives a copy the ritual
    made for Python, in a new cute QProtobufMessageDeleter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProtobufMessageDeleter'

  #  Qt's '~QProtobufMessageDeleter()'. Naming it makes this a value class:
  #  Python owns every C++ QProtobufMessageDeleter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QProtobufMessageDeleterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QProtobufMessageDeleter:
    """
    Gives a new QProtobufMessageDeleter made by Qt's copy constructor: a C++
    QProtobufMessageDeleter of its own, which Python owns, holding what this
    one holds.
    """
    return QProtobufMessageDeleter(self)

  def __deepcopy__(self, memo: dict) -> QProtobufMessageDeleter:
    """As '__copy__': C++ copies a QProtobufMessageDeleter whole."""
    return QProtobufMessageDeleter(self)

  @overload(QProtobufMessage)
  @overload(NoneType)
  def __call__(self, ptr: Optional[QProtobufMessage]) -> None:
    """
    Calls Qt's 'void QProtobufMessageDeleter::operator()(QProtobufMessage
    *ptr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessagedeleter.html#operator()

    Parameters
    ----------

    ptr : Optional[QProtobufMessage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QProtobufMessageDeleter::operator()(QProtobufMessage *ptr) const
    reason = "a 'QProtobufMessageDeleter' removed it"
    #  A message 'constructByName' gave hangs on a pointer Python holds,
    #  whose end is this deleter: it ends here, and only once (2026-12-26,
    #  the ledger's P357).
    if ptr is not None and ptr._letGoShared(reason):
      return
    self.uglySide.call(
        'ritual_ZNK23QProtobufMessageDeleterclEP16QProtobufMessage',
        self._addressOf(ptr),
    )
    if ptr is not None:
      ptr.uglySide.setEmptied(reason)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QProtobufMessageDeleter::QProtobufMessageDeleter()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessagedeleter.html
    """
    #  QProtobufMessageDeleter::QProtobufMessageDeleter()
    self._noteCreation(QProtobufMessageDeleter, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN23QProtobufMessageDeleterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QProtobufMessageDeleter) -> None:
    """
    Calls Qt's 'QProtobufMessageDeleter::QProtobufMessageDeleter(const
    QProtobufMessageDeleter &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufmessagedeleter.html

    Parameters
    ----------

    other : QProtobufMessageDeleter
      Passed on as a value: Qt reads the C++ QProtobufMessageDeleter, which
      stays Python's own.
    """
    #  QProtobufMessageDeleter::QProtobufMessageDeleter(const
    #      QProtobufMessageDeleter &other)
    self._noteCreation(QProtobufMessageDeleter, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN23QProtobufMessageDeleterC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
