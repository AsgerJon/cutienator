"""
QIORingRequestOffsetFdBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QIORingRequestOffsetFdBase to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QIORingRequestEmptyBase


class QIORingRequestOffsetFdBase(QIORingRequestEmptyBase):
  """
  The cute side of Qt's QIORingRequestOffsetFdBase: a plain Python object
  standing in front of one C++ QIORingRequestOffsetFdBase.

  It is built on the cute 'QIORingRequestEmptyBase', as Qt's
  QIORingRequestOffsetFdBase is built on Qt's QIORingRequestEmptyBase, and
  has everything that class has.

  C++ hands a QIORingRequestOffsetFdBase around as a copy, so every C++
  QIORingRequestOffsetFdBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QIORingRequestOffsetFdBase yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QIORingRequestOffsetFdBase that Python can read are attributes, 2 in all:
  'fd', 'offset'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIORingRequestOffsetFdBase::~QIORingRequestOffsetFdBase()': the
    destructor: Python removes its C++ QIORingRequestOffsetFdBase by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QIORingRequestOffsetFdBase is created at the first use, not by
    'QIORingRequestOffsetFdBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIORingRequestOffsetFdBase back gives a copy the
    ritual made for Python, in a new cute QIORingRequestOffsetFdBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIORingRequestOffsetFdBase'

  #  Qt's '~QIORingRequestOffsetFdBase()'. Naming it makes this a value
  #  class: Python owns every C++ QIORingRequestOffsetFdBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QIORingRequestOffsetFdBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIORingRequestOffsetFdBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fd = Field()
  offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fd.GET
  def _getFd(self) -> int:
    """
    Reads Qt's data member 'qintptr QIORingRequestOffsetFdBase::fd'.
    """
    #  reads the data member qintptr QIORingRequestOffsetFdBase::fd
    return self.uglySide.call('ritual_get_26QIORingRequestOffsetFdBase2fd')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint64 QIORingRequestOffsetFdBase::offset'.
    """
    #  reads the data member quint64 QIORingRequestOffsetFdBase::offset
    return self.uglySide.call(
        'ritual_get_26QIORingRequestOffsetFdBase6offset',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fd.SET
  def _setFd(self, value: int) -> None:
    """
    Writes Qt's data member 'qintptr QIORingRequestOffsetFdBase::fd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fd', value, int)
    #  writes the data member qintptr QIORingRequestOffsetFdBase::fd
    self.uglySide.call('ritual_set_26QIORingRequestOffsetFdBase2fd', value)

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QIORingRequestOffsetFdBase::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint64 QIORingRequestOffsetFdBase::offset
    self.uglySide.call(
        'ritual_set_26QIORingRequestOffsetFdBase6offset', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIORingRequestOffsetFdBase:
    """
    Gives a new QIORingRequestOffsetFdBase made by Qt's copy constructor: a
    C++ QIORingRequestOffsetFdBase of its own, which Python owns, holding
    what this one holds.
    """
    return QIORingRequestOffsetFdBase(self)

  def __deepcopy__(self, memo: dict) -> QIORingRequestOffsetFdBase:
    """As '__copy__': C++ copies a QIORingRequestOffsetFdBase whole."""
    return QIORingRequestOffsetFdBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QIORingRequestOffsetFdBase::QIORingRequestOffsetFdBase()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qioringrequestoffsetfdbase.html
    """
    #  QIORingRequestOffsetFdBase::QIORingRequestOffsetFdBase()
    self._noteCreation(QIORingRequestOffsetFdBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QIORingRequestOffsetFdBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIORingRequestOffsetFdBase) -> None:
    """
    Notes what was given, for Qt's
    'QIORingRequestOffsetFdBase::QIORingRequestOffsetFdBase(const
    QIORingRequestOffsetFdBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qioringrequestoffsetfdbase.html

    Parameters
    ----------

    other : QIORingRequestOffsetFdBase
      Passed on as a value: Qt reads the C++ QIORingRequestOffsetFdBase,
      which stays Python's own.
    """
    #  QIORingRequestOffsetFdBase::QIORingRequestOffsetFdBase(const
    #      QIORingRequestOffsetFdBase &other)
    self._noteCreation(QIORingRequestOffsetFdBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QIORingRequestOffsetFdBaseC1ERKS_',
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
