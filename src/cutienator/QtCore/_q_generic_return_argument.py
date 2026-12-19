"""
QGenericReturnArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-19 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QGenericArgument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGenericReturnArgument(QGenericArgument):
  """
  The cute side of Qt's QGenericReturnArgument: a plain Python object
  standing in front of one C++ QGenericReturnArgument.

  It is built on the cute 'QGenericArgument', as Qt's QGenericReturnArgument
  is built on Qt's QGenericArgument, and has everything that class has.

  C++ hands a QGenericReturnArgument around as a copy, so every C++
  QGenericReturnArgument behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGenericReturnArgument yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGenericReturnArgument::~QGenericReturnArgument()': the destructor:
    Python removes its C++ QGenericReturnArgument by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGenericReturnArgument is created by
    'QGenericReturnArgument(...)' at once, as C++ creates it: Qt reads what
    it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGenericReturnArgument back gives a copy the ritual
    made for Python, in a new cute QGenericReturnArgument.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGenericReturnArgument'

  #  Qt's '~QGenericReturnArgument()'. Naming it makes this a value class:
  #  Python owns every C++ QGenericReturnArgument behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QGenericReturnArgumentD1Ev'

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

  def __copy__(self) -> QGenericReturnArgument:
    """
    Gives a new QGenericReturnArgument made by Qt's copy constructor: a C++
    QGenericReturnArgument of its own, which Python owns, holding what this
    one holds.
    """
    return QGenericReturnArgument(self)

  def __deepcopy__(self, memo: dict) -> QGenericReturnArgument:
    """As '__copy__': C++ copies a QGenericReturnArgument whole."""
    return QGenericReturnArgument(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QGenericReturnArgument) -> None:
    """
    Calls Qt's 'QGenericReturnArgument::QGenericReturnArgument(const
    QGenericReturnArgument &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericreturnargument.html#QGenericReturnArgument

    Parameters
    ----------

    other : QGenericReturnArgument
      Passed on as a value: Qt reads the C++ QGenericReturnArgument, which
      stays Python's own.
    """
    #  QGenericReturnArgument::QGenericReturnArgument(const
    #      QGenericReturnArgument &other)
    self._noteCreation(QGenericReturnArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QGenericReturnArgumentC1ERKS_',
        self._valueOf(other),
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
    Calls Qt's 'QGenericReturnArgument::QGenericReturnArgument(const char
    *aName, void *aData)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qgenericreturnargument.html#QGenericReturnArgument

    Parameters
    ----------

    aName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    aData : object
      Memory Qt writes into, without a look, as the result, an object of the
      type 'aName' names that is there; with no name Qt writes nothing. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): a writable
      object with the buffer protocol, as a bytearray, a writable memoryview
      or an array.array, of at least 'sizeOf()' bytes of the type; a smaller
      one is refused. For a type Qt copies, moves and removes by code of its
      own (QString, QList...), only the address of one Qt made is taken, as
      an int ('QMetaType.create()' gives one), and memory of Python is
      refused. An int is taken as an address and passed on as it is, as in
      C++. None is taken as no address: Qt looks for it. May be left out, as
      in Qt: it is then None.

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
    #  QGenericReturnArgument::QGenericReturnArgument(const char *aName, void
    #      *aData)
    aData = self._memoryOf(aData, None, True)
    if aName:
      from . import QMetaType
      QMetaType.fromName(aName.encode())._cuteHeld(
          aData, 'QGenericReturnArgument::QGenericReturnArgument',
          'aData', True)
    self._noteCreation(QGenericReturnArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QGenericReturnArgumentC1EPKcPv',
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
