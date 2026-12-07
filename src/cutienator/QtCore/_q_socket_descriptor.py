"""
QSocketDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsocketnotifier.h, Qt 6.12.0. Changes made here are lost, save
#  '__index__', '__int__', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSocketDescriptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSocketDescriptor: a plain Python object standing in
  front of one C++ QSocketDescriptor.

  C++ hands a QSocketDescriptor around as a copy, so every C++
  QSocketDescriptor behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSocketDescriptor that has a ritual and that Python
  can call so far, 5 names in all: 'isValid', '__eq__', '__ne__', '__int__',
  '__index__'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSocketDescriptor that Python can read are
  attributes, 1 in all: 'sockfd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSocketDescriptor::~QSocketDescriptor()': the destructor: Python
    removes its C++ QSocketDescriptor by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSocketDescriptor is created at the first use, not by
    'QSocketDescriptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSocketDescriptor back gives a copy the ritual made
    for Python, in a new cute QSocketDescriptor.
  - Qt's 'operator DescriptorType()', which C++ calls by itself wherever a
    descriptor is taken, is written by hand, on a hand ritual:
    'int(descriptor)', and every use of a whole number in Python, as
    'os.fstat(descriptor)', give the descriptor, -1 for none. On Windows,
    where the descriptor is a handle, it gives the handle as its whole
    number.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSocketDescriptor'

  #  Qt's '~QSocketDescriptor()'. Naming it makes this a value class: Python
  #  owns every C++ QSocketDescriptor behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSocketDescriptorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSocketDescriptor, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sockfd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sockfd.GET
  def _getSockfd(self) -> int:
    """
    Reads Qt's data member 'QSocketDescriptor::DescriptorType
    QSocketDescriptor::sockfd'.
    """
    #  reads the data member DescriptorType QSocketDescriptor::sockfd
    return self.uglySide.call('ritual_get_17QSocketDescriptor6sockfd')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSocketDescriptor::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketdescriptor.html#isValid
    """
    #  bool QSocketDescriptor::isValid() const
    return self.uglySide.call('ritual_ZNK17QSocketDescriptor7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sockfd.SET
  def _setSockfd(self, value: int) -> None:
    """
    Writes Qt's data member 'QSocketDescriptor::DescriptorType
    QSocketDescriptor::sockfd'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sockfd', value, int)
    #  writes the data member DescriptorType QSocketDescriptor::sockfd
    self.uglySide.call('ritual_set_17QSocketDescriptor6sockfd', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSocketDescriptor:
    """
    Gives a new QSocketDescriptor made by Qt's copy constructor: a C++
    QSocketDescriptor of its own, which Python owns, holding what this one
    holds.
    """
    return QSocketDescriptor(self)

  def __deepcopy__(self, memo: dict) -> QSocketDescriptor:
    """As '__copy__': C++ copies a QSocketDescriptor whole."""
    return QSocketDescriptor(self)

  def __int__(self) -> int:
    """
    Calls Qt's 'DescriptorType QSocketDescriptor::operator DescriptorType()
    const', which C++ calls by itself wherever a descriptor is taken:
    'int(descriptor)'. Written by hand, on the hand ritual
    'ritual_cute_socket_descriptor_number', which gives the descriptor as a
    whole number of 64 bits on every system: an 'int' on Linux and macOS, a
    'Qt::HANDLE' on Windows, which Python has as its whole number.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketdescriptor.html#operator DescriptorType
    """
    #  DescriptorType QSocketDescriptor::operator int() const
    return self.uglySide.call('ritual_cute_socket_descriptor_number')

  def __index__(self) -> int:
    """
    As '__int__', Qt's 'DescriptorType QSocketDescriptor::operator
    DescriptorType() const': a QSocketDescriptor is taken wherever Python
    takes a whole number, as the 'fstat' of Python's module 'os'. Written
    by hand.
    """
    #  DescriptorType QSocketDescriptor::operator int() const
    return self.uglySide.call('ritual_cute_socket_descriptor_number')

  @overload(THIS)
  def __eq__(self, rhs: QSocketDescriptor) -> bool:
    """
    Calls Qt's 'bool operator==(const QSocketDescriptor &lhs, const
    QSocketDescriptor &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketdescriptor.html#operator==

    Parameters
    ----------

    rhs : QSocketDescriptor
      Passed on as a value: Qt reads the C++ QSocketDescriptor, which stays
      Python's own.
    """
    #  bool operator==(const QSocketDescriptor &lhs, const QSocketDescriptor
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK17QSocketDescriptorS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QSocketDescriptor) -> bool:
    """
    Calls Qt's 'bool operator!=(const QSocketDescriptor &lhs, const
    QSocketDescriptor &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsocketdescriptor.html#operator!=

    Parameters
    ----------

    rhs : QSocketDescriptor
      Passed on as a value: Qt reads the C++ QSocketDescriptor, which stays
      Python's own.
    """
    #  bool operator!=(const QSocketDescriptor &lhs, const QSocketDescriptor
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK17QSocketDescriptorS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, descriptor: int = -1) -> None:
    """
    Notes what was given, for Qt's
    'QSocketDescriptor::QSocketDescriptor(DescriptorType descriptor)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketdescriptor.html#QSocketDescriptor

    Parameters
    ----------

    descriptor : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QSocketDescriptor::QSocketDescriptor(DescriptorType descriptor)
    self._noteCreation(QSocketDescriptor, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QSocketDescriptorC1Ei', descriptor,
    ))

  @overload(THIS)
  def __init__(self, other: QSocketDescriptor) -> None:
    """
    Notes what was given, for Qt's
    'QSocketDescriptor::QSocketDescriptor(const QSocketDescriptor &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocketdescriptor.html#QSocketDescriptor

    Parameters
    ----------

    other : QSocketDescriptor
      Passed on as a value: Qt reads the C++ QSocketDescriptor, which stays
      Python's own.
    """
    #  QSocketDescriptor::QSocketDescriptor(const QSocketDescriptor &other)
    self._noteCreation(QSocketDescriptor, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QSocketDescriptorC1ERKS_',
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
