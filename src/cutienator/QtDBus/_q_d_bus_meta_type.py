"""
QDBusMetaType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbusmetatype.h, Qt 6.12.0. Changes made here are lost, save
#  'marshall', 'demarshall', written by hand on 2026-12-19 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaType
  from . import QDBusArgument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDBusArgument = WAIT['QDBusArgument']
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusMetaType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusMetaType: a plain Python object standing in
  front of one C++ QDBusMetaType.

  C++ hands a QDBusMetaType around as a copy, so every C++ QDBusMetaType
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusMetaType that has a ritual and that Python can
  call so far, 6 names in all: 'registerMarshallOperators', 'marshall',
  'demarshall', 'registerCustomType', 'signatureToMetaType',
  'typeToSignature'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMetaType::~QDBusMetaType()': the destructor: Python removes
    its C++ QDBusMetaType by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusMetaType is created by 'QDBusMetaType(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMetaType back gives a copy the ritual made for
    Python, in a new cute QDBusMetaType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMetaType, int, int)
  @overload(QMetaType, int, NoneType)
  @overload(QMetaType, NoneType, int)
  @overload(QMetaType, NoneType, NoneType)
  def registerMarshallOperators(
      typeId: QMetaType,
      mf: Optional[int],
      df: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QDBusMetaType::registerMarshallOperators(QMetaType
    typeId, MarshallFunction a1, DemarshallFunction a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetatype.html#registerMarshallOperators

    Parameters
    ----------

    typeId : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    mf : Optional[int]
      The address of a 'void (*)(QDBusArgument &, const void *)', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    df : Optional[int]
      The address of a 'void (*)(const QDBusArgument &, void *)', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QDBusMetaType::registerMarshallOperators(QMetaType typeId,
    #      MarshallFunction a1, DemarshallFunction a2)
    Rituals.callFrom(
        'QtDBus',
        'ritual_ZN13QDBusMetaType25registerMarshallOperatorsE9QMetaTypePFvR'
        '13QDBusArgumentPKvEPFvRKS1_PvE',
        CuteMixin._valueOf(typeId), CuteMixin._anAddress(mf),
        CuteMixin._anAddress(df),
    )

  @staticmethod
  @overload(QDBusArgument, QMetaType, object)
  def marshall(arg: QDBusArgument, id: QMetaType, data: object) -> bool:
    """
    Calls Qt's 'bool QDBusMetaType::marshall(QDBusArgument &a0, QMetaType id,
    const void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmetatype.html#marshall

    Parameters
    ----------

    arg : QDBusArgument
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    id : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    data : object
      Memory Qt reads as an object of the type 'id', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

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
    #  bool QDBusMetaType::marshall(QDBusArgument &a0, QMetaType id, const
    #      void *data)
    data = CuteMixin._memoryOf(data, None, False)
    id._cuteHeld(data, 'QDBusMetaType::marshall', 'data', False)
    return Rituals.callFrom(
        'QtDBus',
        'ritual_ZN13QDBusMetaType8marshallER13QDBusArgument9QMetaTypePKv',
        CuteMixin._addressOf(arg), CuteMixin._valueOf(id), data[0],
    )

  @staticmethod
  @overload(QDBusArgument, QMetaType, object)
  def demarshall(arg: QDBusArgument, id: QMetaType, data: object) -> bool:
    """
    Calls Qt's 'bool QDBusMetaType::demarshall(const QDBusArgument &a0,
    QMetaType id, void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmetatype.html#demarshall

    Parameters
    ----------

    arg : QDBusArgument
      Passed on as a value: Qt reads the C++ QDBusArgument, which stays
      Python's own.

    id : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    data : object
      Memory Qt writes into, without a look, as an object of the type 'id'.
      For a type of plain values (numbers, QPoint, QSize, a pointer...): a
      writable object with the buffer protocol, as a bytearray, a writable
      memoryview or an array.array, of at least 'sizeOf()' bytes of the type;
      a smaller one is refused. For a type Qt copies, moves and removes by
      code of its own (QString, QList...), only the address of one Qt made is
      taken, as an int ('QMetaType.create()' gives one), and memory of Python
      is refused. An int is taken as an address and passed on as it is, as in
      C++. None is refused: Qt writes there without a look.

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
    #  bool QDBusMetaType::demarshall(const QDBusArgument &a0, QMetaType id,
    #      void *data)
    data = CuteMixin._memoryOf(data, None, True)
    id._cuteHeld(data, 'QDBusMetaType::demarshall', 'data', False)
    return Rituals.callFrom(
        'QtDBus',
        'ritual_ZN13QDBusMetaType10demarshallERK13QDBusArgument9QMetaTypePv',
        CuteMixin._valueOf(arg), CuteMixin._valueOf(id), data[0],
    )

  @staticmethod
  @overload(QMetaType, QByteArray)
  def registerCustomType(type: QMetaType, signature: QByteArray) -> None:
    """
    Calls Qt's 'void QDBusMetaType::registerCustomType(QMetaType type, const
    QByteArray &signature)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetatype.html#registerCustomType

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    signature : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QDBusMetaType::registerCustomType(QMetaType type, const
    #      QByteArray &signature)
    Rituals.callFrom(
        'QtDBus',
        'ritual_ZN13QDBusMetaType18registerCustomTypeE9QMetaTypeRK10QByteAr'
        'ray',
        CuteMixin._valueOf(type), CuteMixin._valueOf(signature),
    )

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def signatureToMetaType(signature: Optional[str]) -> QMetaType:
    """
    Calls Qt's 'QMetaType QDBusMetaType::signatureToMetaType(const char
    *signature)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmetatype.html#signatureToMetaType

    Parameters
    ----------

    signature : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QDBusMetaType::signatureToMetaType(const char *signature)
    address = Rituals.callFrom(
        'QtDBus', 'ritual_ZN13QDBusMetaType19signatureToMetaTypeEPKc',
        CuteMixin._bytesOf(signature),
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  @staticmethod
  @overload(QMetaType)
  def typeToSignature(type: QMetaType) -> Optional[str]:
    """
    Calls Qt's 'const char *QDBusMetaType::typeToSignature(QMetaType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmetatype.html#typeToSignature

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QDBusMetaType::typeToSignature(QMetaType type)
    chars = Rituals.callFrom(
        'QtDBus', 'ritual_ZN13QDBusMetaType15typeToSignatureE9QMetaType',
        CuteMixin._valueOf(type),
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMetaType'

  #  Qt's '~QDBusMetaType()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusMetaType behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QDBusMetaTypeD1Ev'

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

  def __copy__(self) -> QDBusMetaType:
    """
    Gives a new QDBusMetaType made by Qt's copy constructor: a C++
    QDBusMetaType of its own, which Python owns, holding what this one holds.
    """
    return QDBusMetaType(self)

  def __deepcopy__(self, memo: dict) -> QDBusMetaType:
    """As '__copy__': C++ copies a QDBusMetaType whole."""
    return QDBusMetaType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusMetaType::QDBusMetaType()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmetatype.html#QDBusMetaType
    """
    #  QDBusMetaType::QDBusMetaType()
    self._noteCreation(QDBusMetaType, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN13QDBusMetaTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMetaType) -> None:
    """
    Calls Qt's 'QDBusMetaType::QDBusMetaType(const QDBusMetaType &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmetatype.html#QDBusMetaType

    Parameters
    ----------

    other : QDBusMetaType
      Passed on as a value: Qt reads the C++ QDBusMetaType, which stays
      Python's own.
    """
    #  QDBusMetaType::QDBusMetaType(const QDBusMetaType &other)
    self._noteCreation(QDBusMetaType, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN13QDBusMetaTypeC1ERKS_', self._valueOf(other),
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
