"""
QMetaStringTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmetaobjectbuilder_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QMetaStringTable to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QMetaStringTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaStringTable: a plain Python object standing in
  front of one C++ QMetaStringTable.

  What exists
  -----------

  Every function of Qt's QMetaStringTable that has a ritual and that Python
  can call so far, 4 names in all: 'enter', 'preferredAlignment', 'blobSize',
  'writeBlob'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QMetaStringTable that Python can read are attributes, 3 in
  all: 'm_entries', 'm_index', 'm_className'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QMetaStringTable is created at the first use, not by
    'QMetaStringTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetaStringTable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def preferredAlignment() -> int:
    """
    Calls Qt's 'int QMetaStringTable::preferredAlignment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetastringtable.html#preferredAlignment
    """
    #  int QMetaStringTable::preferredAlignment()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMetaStringTable18preferredAlignmentEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaStringTable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaStringTable, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_entries = Field()
  m_index = Field()
  m_className = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_entries.GET
  def _getM_entries(self) -> QHash[QByteArray, int]:
    """
    Reads Qt's data member 'QMetaStringTable::Entries
    QMetaStringTable::m_entries' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMetaStringTable. It keeps this object alive while it is held.
    """
    #  reads the data member Entries QMetaStringTable::m_entries
    address = self.uglySide.call('ritual_get_16QMetaStringTable9m_entries')
    from . import QByteArray
    return QHash[QByteArray, int]._cuteInside(address, self)

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QMetaStringTable::m_index'.
    """
    #  reads the data member int QMetaStringTable::m_index
    return self.uglySide.call('ritual_get_16QMetaStringTable7m_index')

  @m_className.GET
  def _getM_className(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMetaStringTable::m_className' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMetaStringTable. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QMetaStringTable::m_className
    address = self.uglySide.call(
        'ritual_get_16QMetaStringTable11m_className',
    )
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  def blobSize(self) -> int:
    """
    Calls Qt's 'int QMetaStringTable::blobSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetastringtable.html#blobSize
    """
    #  int QMetaStringTable::blobSize() const
    return self.uglySide.call('ritual_ZNK16QMetaStringTable8blobSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_entries.SET
  def _setM_entries(self, value: QHash[QByteArray, int]) -> None:
    """
    Writes Qt's data member 'QMetaStringTable::Entries
    QMetaStringTable::m_entries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, int](value)
    if not isinstance(value, QHash[QByteArray, int]):
      raise TypeException('m_entries', value, QHash[QByteArray, int])
    #  writes the data member Entries QMetaStringTable::m_entries
    self.uglySide.call(
        'ritual_set_16QMetaStringTable9m_entries', self._valueOf(value),
    )

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetaStringTable::m_index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QMetaStringTable::m_index
    self.uglySide.call('ritual_set_16QMetaStringTable7m_index', value)

  @m_className.SET
  def _setM_className(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMetaStringTable::m_className'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_className', value, QByteArray)
    #  writes the data member QByteArray QMetaStringTable::m_className
    self.uglySide.call(
        'ritual_set_16QMetaStringTable11m_className', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def __init__(self, className: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QMetaStringTable::QMetaStringTable(const
    QByteArray &className)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetastringtable.html#QMetaStringTable

    Parameters
    ----------

    className : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QMetaStringTable::QMetaStringTable(const QByteArray &className)
    self._noteCreation(QMetaStringTable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMetaStringTableC1ERK10QByteArray',
        self._valueOf(className),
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

  @overload(QByteArray)
  def enter(self, value: QByteArray) -> int:
    """
    Calls Qt's 'int QMetaStringTable::enter(const QByteArray &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetastringtable.html#enter

    Parameters
    ----------

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  int QMetaStringTable::enter(const QByteArray &value)
    return self.uglySide.call(
        'ritual_ZN16QMetaStringTable5enterERK10QByteArray',
        self._valueOf(value),
    )

  @overload(object)
  def writeBlob(self, out: object) -> None:
    """
    Calls Qt's 'void QMetaStringTable::writeBlob(char *out) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetastringtable.html#writeBlob

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaStringTable::writeBlob(char *out) const
    out = self._memoryOf(out, ctypes.c_char, True)
    self.uglySide.call('ritual_ZNK16QMetaStringTable9writeBlobEPc', out[0])
