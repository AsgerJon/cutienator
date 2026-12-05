"""
QTextStreamManipulator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtextstream.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QTextStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextStream = WAIT['QTextStream']


class QTextStreamManipulator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextStreamManipulator: a plain Python object
  standing in front of one C++ QTextStreamManipulator.

  C++ hands a QTextStreamManipulator around as a copy, so every C++
  QTextStreamManipulator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextStreamManipulator that has a ritual and that
  Python can call so far, 1 name in all: 'exec'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QTextStreamManipulator
  that Python can read are attributes, 2 in all: 'arg', 'ch'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextStreamManipulator::~QTextStreamManipulator()': the destructor:
    Python removes its C++ QTextStreamManipulator by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QTextStreamManipulator is created at the first use, not by
    'QTextStreamManipulator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextStreamManipulator back gives a copy the ritual
    made for Python, in a new cute QTextStreamManipulator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextStreamManipulator'

  #  Qt's '~QTextStreamManipulator()'. Naming it makes this a value class:
  #  Python owns every C++ QTextStreamManipulator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QTextStreamManipulatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextStreamManipulator, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  arg = Field()
  ch = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @arg.GET
  def _getArg(self) -> int:
    """
    Reads Qt's data member 'int QTextStreamManipulator::arg'.
    """
    #  reads the data member int QTextStreamManipulator::arg
    return self.uglySide.call('ritual_get_22QTextStreamManipulator3arg')

  @ch.GET
  def _getCh(self) -> QChar:
    """
    Reads Qt's data member 'QChar QTextStreamManipulator::ch' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTextStreamManipulator. It keeps this object alive while it
    is held.
    """
    #  reads the data member QChar QTextStreamManipulator::ch
    address = self.uglySide.call('ritual_get_22QTextStreamManipulator2ch')
    from . import QChar
    return QChar._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @arg.SET
  def _setArg(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextStreamManipulator::arg'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arg', value, int)
    #  writes the data member int QTextStreamManipulator::arg
    self.uglySide.call('ritual_set_22QTextStreamManipulator3arg', value)

  @ch.SET
  def _setCh(self, value: QChar) -> None:
    """
    Writes Qt's data member 'QChar QTextStreamManipulator::ch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QChar
    if not isinstance(value, QChar):
      raise TypeException('ch', value, QChar)
    #  writes the data member QChar QTextStreamManipulator::ch
    self.uglySide.call(
        'ritual_set_22QTextStreamManipulator2ch', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextStreamManipulator:
    """
    Gives a new QTextStreamManipulator made by Qt's copy constructor: a C++
    QTextStreamManipulator of its own, which Python owns, holding what this
    one holds.
    """
    return QTextStreamManipulator(self)

  def __deepcopy__(self, memo: dict) -> QTextStreamManipulator:
    """As '__copy__': C++ copies a QTextStreamManipulator whole."""
    return QTextStreamManipulator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QTextStreamManipulator) -> None:
    """
    Notes what was given, for Qt's
    'QTextStreamManipulator::QTextStreamManipulator(const
    QTextStreamManipulator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreammanipulator.html#QTextStreamManipulator

    Parameters
    ----------

    other : QTextStreamManipulator
      Passed on as a value: Qt reads the C++ QTextStreamManipulator, which
      stays Python's own.
    """
    #  QTextStreamManipulator::QTextStreamManipulator(const
    #      QTextStreamManipulator &other)
    self._noteCreation(QTextStreamManipulator, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QTextStreamManipulatorC1ERKS_',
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

  @overload(QTextStream)
  def exec(self, s: QTextStream) -> None:
    """
    Calls Qt's 'void QTextStreamManipulator::exec(QTextStream &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreammanipulator.html#exec

    Parameters
    ----------

    s : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QTextStreamManipulator::exec(QTextStream &s)
    self.uglySide.call(
        'ritual_ZN22QTextStreamManipulator4execER11QTextStream',
        self._addressOf(s),
    )
