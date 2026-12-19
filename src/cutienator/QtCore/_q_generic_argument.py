"""
QGenericArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-19 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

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
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGenericArgument::~QGenericArgument()': the destructor: Python
    removes its C++ QGenericArgument by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGenericArgument is created by 'QGenericArgument(...)' at once,
    as C++ creates it: Qt reads what it is handed as it is then.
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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QGenericArgument::QGenericArgument(const QGenericArgument
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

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
    Calls Qt's 'QGenericArgument::QGenericArgument(const char *aName, const
    void *aData)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericargument.html#QGenericArgument

    Parameters
    ----------

    aName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    aData : object
      Memory Qt reads as an object of the type 'aName' names, as the method
      is called; with no name Qt reads nothing, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused where 'aName' is given: Qt reads there without a look. May
      be left out, as in Qt: it is then None.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  QGenericArgument::QGenericArgument(const char *aName, const void
    #      *aData)
    aData = self._memoryOf(aData, None, False)
    if aName:
      from . import QMetaType
      QMetaType.fromName(aName.encode())._cuteHeld(
          aData, 'QGenericArgument::QGenericArgument',
          'aData', False)
    self._noteCreation(QGenericArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QGenericArgumentC1EPKcPKv',
        self._bytesOf(aName), aData[0],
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
