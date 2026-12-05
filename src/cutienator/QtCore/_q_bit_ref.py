"""
QBitRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbitarray.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QBitArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBitArray = WAIT['QBitArray']


class QBitRef(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBitRef: a plain Python object standing in front of
  one C++ QBitRef.

  C++ hands a QBitRef around as a copy, so every C++ QBitRef behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBitRef that has a ritual and that Python can call
  so far, 1 name in all: '__bool__'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QBitRef that Python can read are
  attributes, 2 in all: 'a', 'i'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QBitRef::operator!() const': an operator Python has no name
    for.
  - Qt's 'QBitRef &QBitRef::operator=(const QBitRef &val)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QBitRef &QBitRef::operator=(bool val)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QBitRef::~QBitRef()': the destructor: Python removes its C++
    QBitRef by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QBitRef is created at the first use, not by 'QBitRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBitRef back gives a copy the ritual made for Python,
    in a new cute QBitRef.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBitRef'

  #  Qt's '~QBitRef()'. Naming it makes this a value class: Python owns every
  #  C++ QBitRef behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QBitRefD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBitRef, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  a = Field()
  i = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @a.GET
  def _getA(self) -> Optional[QBitArray]:
    """
    Reads Qt's data member 'QBitArray & QBitRef::a'.
    """
    #  reads the data member QBitArray & QBitRef::a
    address = self.uglySide.call('ritual_get_7QBitRef1a')
    from . import QBitArray
    return QBitArray._cuteAt(address)

  @i.GET
  def _getI(self) -> int:
    """
    Reads Qt's data member 'qsizetype QBitRef::i'.
    """
    #  reads the data member qsizetype QBitRef::i
    return self.uglySide.call('ritual_get_7QBitRef1i')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @i.SET
  def _setI(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QBitRef::i'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('i', value, int)
    #  writes the data member qsizetype QBitRef::i
    self.uglySide.call('ritual_set_7QBitRef1i', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBitRef:
    """
    Gives a new QBitRef made by Qt's copy constructor: a C++ QBitRef of its
    own, which Python owns, holding what this one holds.
    """
    return QBitRef(self)

  def __deepcopy__(self, memo: dict) -> QBitRef:
    """As '__copy__': C++ copies a QBitRef whole."""
    return QBitRef(self)

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QBitRef::operator bool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitref.html#operator bool
    """
    #  bool QBitRef::operator bool() const
    return self.uglySide.call('ritual_ZNK7QBitRefcvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBitArray, int)
  def __init__(self, array: QBitArray, idx: int) -> None:
    """
    Notes what was given, for Qt's 'QBitRef::QBitRef(QBitArray &array,
    qsizetype idx)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitref.html#QBitRef

    Parameters
    ----------

    array : QBitArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    idx : int
      Passed on as it is.
    """
    #  QBitRef::QBitRef(QBitArray &array, qsizetype idx)
    self._noteCreation(QBitRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QBitRefC1ER9QBitArrayx',
        self._addressOf(array), idx,
    ))

  @overload(THIS)
  def __init__(self, other: QBitRef) -> None:
    """
    Notes what was given, for Qt's 'QBitRef::QBitRef(const QBitRef &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitref.html#QBitRef

    Parameters
    ----------

    other : QBitRef
      Passed on as a value: Qt reads the C++ QBitRef, which stays Python's
      own.
    """
    #  QBitRef::QBitRef(const QBitRef &other)
    self._noteCreation(QBitRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QBitRefC1ERKS_', self._valueOf(other),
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
