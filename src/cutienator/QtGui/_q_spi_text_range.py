"""
QSpiTextRange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiTextRange to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSpiTextRange(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiTextRange: a plain Python object standing in
  front of one C++ QSpiTextRange.

  C++ hands a QSpiTextRange around as a copy, so every C++ QSpiTextRange
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiTextRange yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSpiTextRange that Python
  can read are attributes, 4 in all: 'startOffset', 'endOffset', 'contents',
  'v'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiTextRange::~QSpiTextRange()': the destructor: Python removes
    its C++ QSpiTextRange by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSpiTextRange is created at the first use, not by
    'QSpiTextRange(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiTextRange back gives a copy the ritual made for
    Python, in a new cute QSpiTextRange.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiTextRange'

  #  Qt's '~QSpiTextRange()'. Naming it makes this a value class: Python owns
  #  every C++ QSpiTextRange behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSpiTextRangeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiTextRange, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  startOffset = Field()
  endOffset = Field()
  contents = Field()
  v = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startOffset.GET
  def _getStartOffset(self) -> int:
    """
    Reads Qt's data member 'int QSpiTextRange::startOffset'.
    """
    #  reads the data member int QSpiTextRange::startOffset
    return self.uglySide.call('ritual_get_13QSpiTextRange11startOffset')

  @endOffset.GET
  def _getEndOffset(self) -> int:
    """
    Reads Qt's data member 'int QSpiTextRange::endOffset'.
    """
    #  reads the data member int QSpiTextRange::endOffset
    return self.uglySide.call('ritual_get_13QSpiTextRange9endOffset')

  @contents.GET
  def _getContents(self) -> str:
    """
    Reads Qt's data member 'QString QSpiTextRange::contents'.
    """
    #  reads the data member QString QSpiTextRange::contents
    return self.uglySide.call('ritual_get_13QSpiTextRange8contents')

  @v.GET
  def _getV(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QSpiTextRange::v' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSpiTextRange. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QSpiTextRange::v
    address = self.uglySide.call('ritual_get_13QSpiTextRange1v')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startOffset.SET
  def _setStartOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiTextRange::startOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startOffset', value, int)
    #  writes the data member int QSpiTextRange::startOffset
    self.uglySide.call('ritual_set_13QSpiTextRange11startOffset', value)

  @endOffset.SET
  def _setEndOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiTextRange::endOffset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('endOffset', value, int)
    #  writes the data member int QSpiTextRange::endOffset
    self.uglySide.call('ritual_set_13QSpiTextRange9endOffset', value)

  @contents.SET
  def _setContents(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSpiTextRange::contents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contents', value, str)
    #  writes the data member QString QSpiTextRange::contents
    self.uglySide.call('ritual_set_13QSpiTextRange8contents', value)

  @v.SET
  def _setV(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QSpiTextRange::v'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('v', value, QVariant)
    #  writes the data member QVariant QSpiTextRange::v
    self.uglySide.call('ritual_set_13QSpiTextRange1v', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiTextRange:
    """
    Gives a new QSpiTextRange made by Qt's copy constructor: a C++
    QSpiTextRange of its own, which Python owns, holding what this one holds.
    """
    return QSpiTextRange(self)

  def __deepcopy__(self, memo: dict) -> QSpiTextRange:
    """As '__copy__': C++ copies a QSpiTextRange whole."""
    return QSpiTextRange(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpiTextRange::QSpiTextRange()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspitextrange.html#QSpiTextRange
    """
    #  QSpiTextRange::QSpiTextRange()
    self._noteCreation(QSpiTextRange, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QSpiTextRangeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSpiTextRange) -> None:
    """
    Notes what was given, for Qt's 'QSpiTextRange::QSpiTextRange(const
    QSpiTextRange &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspitextrange.html#QSpiTextRange

    Parameters
    ----------

    other : QSpiTextRange
      Passed on as a value: Qt reads the C++ QSpiTextRange, which stays
      Python's own.
    """
    #  QSpiTextRange::QSpiTextRange(const QSpiTextRange &other)
    self._noteCreation(QSpiTextRange, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QSpiTextRangeC1ERKS_', self._valueOf(other),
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
