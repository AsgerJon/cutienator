"""
QStringConverter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringconverter_base.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from ..occult import Rituals
from . import QStringConverterBase, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QStringConverter(QStringConverterBase):
  """
  The cute side of Qt's QStringConverter: a plain Python object standing in
  front of one C++ QStringConverter.

  It is built on the cute 'QStringConverterBase', as Qt's QStringConverter is
  built on Qt's QStringConverterBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStringConverter that has a ritual and that Python
  can call so far, 6 names in all: 'isValid', 'resetState', 'hasError',
  'name', 'nameForEncoding', 'availableCodecs'. It can be made from Python,
  in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStringConverter::QStringConverter(const Interface *i)': names
    'QStringConverter::Interface', which has no cute class yet.
  - Qt's 'QStringConverter::~QStringConverter()': the destructor: Python
    never removes a C++ QStringConverter.
  - Qt's 'QStringConverter::QStringConverter(QStringConverter &&a0)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QStringConverter &QStringConverter::operator=(QStringConverter
    &&a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'std::optional<Encoding>
    QStringConverter::encodingForName(QAnyStringView name)': gives a type
    Python has no way to take yet.
  - Qt's 'std::optional<Encoding>
    QStringConverter::encodingForData(QByteArrayView data, char16_t
    expectedFirstCharacter)': gives a type Python has no way to take yet.
  - Qt's 'std::optional<Encoding>
    QStringConverter::encodingForHtml(QByteArrayView data)': gives a type
    Python has no way to take yet.
  - Qt's 'reads the data member const Interface * QStringConverter::iface':
    gives 'QStringConverter::Interface', which has no cute class yet.

  What to expect
  --------------

  - The C++ QStringConverter is created at the first use, not by
    'QStringConverter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStringConverter.
  - Each name of Qt's QStringConverter that has no cute function yet,
    'encodingForData', 'encodingForHtml', 'encodingForName', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QStringConverter, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Encoding(CuteNum):
    """
    The enum 'QStringConverter::Encoding' of Qt, with the 10 names Qt gives
    in it.
    """

    Utf8 = Kee[int](0)
    Utf16 = Kee[int](1)
    Utf16LE = Kee[int](2)
    Utf16BE = Kee[int](3)
    Utf32 = Kee[int](4)
    Utf32LE = Kee[int](5)
    Utf32BE = Kee[int](6)
    Latin1 = Kee[int](7)
    System = Kee[int](8)
    LastEncoding = Kee[int](8)

  class FinalizeResultError(CuteNum, scoped=True):
    """
    The enum 'QStringConverter::FinalizeResultError' of Qt, with the 3 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NoError = Kee[int](0)
    InvalidCharacters = Kee[int](1)
    NotEnoughSpace = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Encoding)
  def nameForEncoding(e: Encoding) -> Optional[str]:
    """
    Calls Qt's 'const char *QStringConverter::nameForEncoding(Encoding e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#nameForEncoding

    Parameters
    ----------

    e : Encoding
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QStringConverter::nameForEncoding(Encoding e)
    chars = Rituals.call(
        'ritual_ZN16QStringConverter15nameForEncodingENS_8EncodingE',
        e.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  def availableCodecs() -> QStringList:
    """
    Calls Qt's 'QStringList QStringConverter::availableCodecs()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#availableCodecs

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QStringConverter::availableCodecs()
    address = Rituals.call('ritual_ZN16QStringConverter15availableCodecsEv')
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringConverter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QStringConverter::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringconverter.html#isValid
    """
    #  bool QStringConverter::isValid() const
    return self.uglySide.call('ritual_ZNK16QStringConverter7isValidEv')

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QStringConverter::hasError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringconverter.html#hasError
    """
    #  bool QStringConverter::hasError() const
    return self.uglySide.call('ritual_ZNK16QStringConverter8hasErrorEv')

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QStringConverter::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringconverter.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QStringConverter::name() const
    chars = self.uglySide.call('ritual_ZNK16QStringConverter4nameEv')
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStringConverter::QStringConverter()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#QStringConverter
    """
    #  QStringConverter::QStringConverter()
    self._noteCreation(QStringConverter, lambda: Rituals.call(
        'ritual_ZN16QStringConverterC1Ev',
    ))

  @overload(Encoding, QStringConverterBase.Flags)
  def __init__(
      self,
      encoding: Encoding,
      f: QStringConverterBase.Flags,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QStringConverter::QStringConverter(Encoding encoding, Flags f)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#QStringConverter

    Parameters
    ----------

    encoding : Encoding
      Passed on as its number.

    f : QStringConverterBase.Flags
      Passed on as its number.
    """
    #  QStringConverter::QStringConverter(Encoding encoding, Flags f)
    self._noteCreation(QStringConverter, lambda: Rituals.call(
        'ritual_ZN16QStringConverterC1ENS_8EncodingE6QFlagsIN20QStringConve'
        'rterBase4FlagEE',
        encoding.value, f.value,
    ))

  @overload(str, QStringConverterBase.Flags)
  def __init__(self, name: str, f: QStringConverterBase.Flags) -> None:
    """
    Notes what was given, for Qt's
    'QStringConverter::QStringConverter(QAnyStringView name, Flags f)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#QStringConverter

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    f : QStringConverterBase.Flags
      Passed on as its number.
    """
    #  QStringConverter::QStringConverter(QAnyStringView name, Flags f)
    self._noteCreation(QStringConverter, lambda: Rituals.call(
        'ritual_ZN16QStringConverterC1E14QAnyStringView6QFlagsIN20QStringCo'
        'nverterBase4FlagEE',
        name, f.value,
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

  def resetState(self) -> None:
    """
    Calls Qt's 'void QStringConverter::resetState()'.

    Qt's own words: https://doc.qt.io/qt-6/qstringconverter.html#resetState
    """
    #  void QStringConverter::resetState()
    self.uglySide.call('ritual_ZN16QStringConverter10resetStateEv')

  @staticmethod
  def encodingForData(*__, **_) -> Never:
    """
    Qt's 'std::optional<Encoding>
    QStringConverter::encodingForData(QByteArrayView data, char16_t
    expectedFirstCharacter)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QStringConverter.encodingForData' has no cute function yet. Qt's "
        "'std::optional<Encoding> "
        "QStringConverter::encodingForData(QByteArrayView data, char16_t "
        "expectedFirstCharacter)': gives a type Python has no way to take "
        "yet.")

  @staticmethod
  def encodingForHtml(*__, **_) -> Never:
    """
    Qt's 'std::optional<Encoding>
    QStringConverter::encodingForHtml(QByteArrayView data)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QStringConverter.encodingForHtml' has no cute function yet. Qt's "
        "'std::optional<Encoding> "
        "QStringConverter::encodingForHtml(QByteArrayView data)': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def encodingForName(*__, **_) -> Never:
    """
    Qt's 'std::optional<Encoding>
    QStringConverter::encodingForName(QAnyStringView name)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QStringConverter.encodingForName' has no cute function yet. Qt's "
        "'std::optional<Encoding> "
        "QStringConverter::encodingForName(QAnyStringView name)': gives a "
        "type Python has no way to take yet.")
