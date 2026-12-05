"""
QGenericArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGenericArgument(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGenericArgument: a plain Python object standing in
  front of one C++ QGenericArgument.

  C++ hands a QGenericArgument around as a copy, so every C++
  QGenericArgument behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGenericArgument that has a ritual and that Python
  can call so far, 2 names in all: 'data', 'name'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGenericArgument that Python can read are attributes, 2 in all: '_data',
  '_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGenericArgument::~QGenericArgument()': the destructor: Python
    removes its C++ QGenericArgument by it, and has no other use for it.
  - Qt's 'writes the data member const void * QGenericArgument::_data': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QGenericArgument is created at the first use, not by
    'QGenericArgument(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGenericArgument back gives a copy the ritual made
    for Python, in a new cute QGenericArgument.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGenericArgument'

  #  Qt's '~QGenericArgument()'. Naming it makes this a value class: Python
  #  owns every C++ QGenericArgument behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QGenericArgumentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGenericArgument, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _data = Field()
  _name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QGenericArgument::_data'.
    """
    #  reads the data member const void * QGenericArgument::_data
    return self.uglySide.call('ritual_get_16QGenericArgument5_data')

  @_name.GET
  def _getName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QGenericArgument::_name'.
    """
    #  reads the data member const char * QGenericArgument::_name
    chars = self.uglySide.call('ritual_get_16QGenericArgument5_name')
    return None if not chars else ctypes.string_at(chars).decode()

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'void *QGenericArgument::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericargument.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QGenericArgument::data() const
    return self.uglySide.call('ritual_ZNK16QGenericArgument4dataEv')

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QGenericArgument::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgenericargument.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QGenericArgument::name() const
    chars = self.uglySide.call('ritual_ZNK16QGenericArgument4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QGenericArgument::_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('_name', value, str)
    #  writes the data member const char * QGenericArgument::_name
    self.uglySide.call(
        'ritual_set_16QGenericArgument5_name', self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGenericArgument:
    """
    Gives a new QGenericArgument made by Qt's copy constructor: a C++
    QGenericArgument of its own, which Python owns, holding what this one
    holds.
    """
    return QGenericArgument(self)

  def __deepcopy__(self, memo: dict) -> QGenericArgument:
    """As '__copy__': C++ copies a QGenericArgument whole."""
    return QGenericArgument(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QGenericArgument) -> None:
    """
    Notes what was given, for Qt's 'QGenericArgument::QGenericArgument(const
    QGenericArgument &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericargument.html#QGenericArgument

    Parameters
    ----------

    other : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.
    """
    #  QGenericArgument::QGenericArgument(const QGenericArgument &other)
    self._noteCreation(QGenericArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QGenericArgumentC1ERKS_', self._valueOf(other),
    ))

  @overload()
  @overload(str)
  @overload(NoneType)
  @overload(str, object)
  @overload(NoneType, object)
  def __init__(
      self,
      aName: Optional[str] = None,
      aData: object = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QGenericArgument::QGenericArgument(const
    char *aName, const void *aData)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericargument.html#QGenericArgument

    Parameters
    ----------

    aName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    aData : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. May be left out, as in
      Qt: it is then None.
    """
    #  QGenericArgument::QGenericArgument(const char *aName, const void
    #      *aData)
    aData = self._memoryOf(aData, None, False)
    self._noteCreation(QGenericArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QGenericArgumentC1EPKcPKv',
        self._bytesOf(aName), aData[0],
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
