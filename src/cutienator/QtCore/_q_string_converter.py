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

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QStringConverterBase, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArrayView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStringConverter(QStringConverterBase):
  """
  The cute side of Qt's QStringConverter: a plain Python object standing in
  front of one C++ QStringConverter.

  It is built on the cute 'QStringConverterBase', as Qt's QStringConverter is
  built on Qt's QStringConverterBase, and has everything that class has.

  Nothing of Qt takes a QStringConverter over once a program made it, so the
  C++ QStringConverter behind a cute one a program made is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes, and its destructor runs then, as it does in C++ at the end of
  a block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QStringConverter that has a ritual and that Python
  can call so far, 9 names in all: 'isValid', 'resetState', 'hasError',
  'name', 'encodingForName', 'nameForEncoding', 'encodingForData',
  'encodingForHtml', 'availableCodecs'. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QStringConverter that Python
  can read are attributes, 1 in all: 'iface'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStringConverter::~QStringConverter()': the destructor: Python
    removes its C++ QStringConverter by it, and has no other use for it.
  - Qt's 'QStringConverter::QStringConverter(QStringConverter &&a0)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QStringConverter &QStringConverter::operator=(QStringConverter
    &&a0)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QStringConverter is created by 'QStringConverter(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QStringConverter a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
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

  #  The classes Qt writes inside QStringConverter, each a class in here as
  #  in C++.

  class Interface(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStringConverter::Interface: a plain Python object
    standing in front of one C++ QStringConverter::Interface.

    C++ hands a QStringConverter::Interface around as a copy, so every C++
    QStringConverter::Interface behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QStringConverter::Interface yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QStringConverter::Interface that Python can read are attributes, 5 in
    all: 'name', 'toUtf16', 'toUtf16Len', 'fromUtf16', 'fromUtf16Len'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStringConverter::Interface::~Interface()': the destructor:
      Python removes its C++ QStringConverter::Interface by it, and has no
      other use for it.
    - Qt's 'writes the data member DecoderFn
      QStringConverter::Interface::toUtf16': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member LengthFn
      QStringConverter::Interface::toUtf16Len': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member EncoderFn
      QStringConverter::Interface::fromUtf16': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member LengthFn
      QStringConverter::Interface::fromUtf16Len': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QStringConverter::Interface is created by
      'QStringConverter::Interface(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStringConverter::Interface back gives a copy the
      ritual made for Python, in a new cute QStringConverter::Interface.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStringConverter::Interface'

    #  Qt's '~QStringConverter::Interface()'. Naming it makes this a value
    #  class: Python owns every C++ QStringConverter::Interface behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QStringConverter9InterfaceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStringConverter::Interface, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    toUtf16 = Field()
    toUtf16Len = Field()
    fromUtf16 = Field()
    fromUtf16Len = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> Optional[str]:
      """
      Reads Qt's data member 'const char *
      QStringConverter::Interface::name'.
      """
      #  reads the data member const char * QStringConverter::Interface::name
      chars = self.uglySide.call(
          'ritual_get_16QStringConverter9Interface4name',
      )
      return None if not chars else ctypes.string_at(chars).decode()

    @toUtf16.GET
    def _getToUtf16(self) -> Optional[int]:
      """
      Reads Qt's data member 'QStringConverter::Interface::DecoderFn
      QStringConverter::Interface::toUtf16'.
      """
      #  reads the data member DecoderFn QStringConverter::Interface::toUtf16
      return self.uglySide.call(
          'ritual_get_16QStringConverter9Interface7toUtf16',
      )

    @toUtf16Len.GET
    def _getToUtf16Len(self) -> Optional[int]:
      """
      Reads Qt's data member 'QStringConverter::Interface::LengthFn
      QStringConverter::Interface::toUtf16Len'.
      """
      #  reads the data member LengthFn
      #      QStringConverter::Interface::toUtf16Len
      return self.uglySide.call(
          'ritual_get_16QStringConverter9Interface10toUtf16Len',
      )

    @fromUtf16.GET
    def _getFromUtf16(self) -> Optional[int]:
      """
      Reads Qt's data member 'QStringConverter::Interface::EncoderFn
      QStringConverter::Interface::fromUtf16'.
      """
      #  reads the data member EncoderFn
      #      QStringConverter::Interface::fromUtf16
      return self.uglySide.call(
          'ritual_get_16QStringConverter9Interface9fromUtf16',
      )

    @fromUtf16Len.GET
    def _getFromUtf16Len(self) -> Optional[int]:
      """
      Reads Qt's data member 'QStringConverter::Interface::LengthFn
      QStringConverter::Interface::fromUtf16Len'.
      """
      #  reads the data member LengthFn
      #      QStringConverter::Interface::fromUtf16Len
      return self.uglySide.call(
          'ritual_get_16QStringConverter9Interface12fromUtf16Len',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'const char *
      QStringConverter::Interface::name'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member const char *
      #      QStringConverter::Interface::name
      self.uglySide.call(
          'ritual_set_16QStringConverter9Interface4name',
          self._bytesOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Interface:
      """
      Gives a new QStringConverter::Interface made by Qt's copy constructor:
      a C++ QStringConverter::Interface of its own, which Python owns,
      holding what this one holds.
      """
      return QStringConverter.Interface(self)

    def __deepcopy__(self, memo: dict) -> Interface:
      """As '__copy__': C++ copies a QStringConverter::Interface whole."""
      return QStringConverter.Interface(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStringConverter::Interface::Interface()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringconverter-interface.html#Interface
      """
      #  QStringConverter::Interface::Interface()
      self._noteCreation(
          QStringConverter.Interface, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QStringConverter9InterfaceC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QStringConverter.Interface) -> None:
      """
      Calls Qt's 'QStringConverter::Interface::Interface(const
      QStringConverter::Interface &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringconverter-interface.html#Interface

      Parameters
      ----------

      other : QStringConverter.Interface
        Passed on as a value: Qt reads the C++ QStringConverter::Interface,
        which stays Python's own.
      """
      #  QStringConverter::Interface::Interface(const
      #      QStringConverter::Interface &other)
      self._noteCreation(
          QStringConverter.Interface, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QStringConverter9InterfaceC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def encodingForName(name: str) -> Optional[Encoding]:
    """
    Calls Qt's 'std::optional<Encoding>
    QStringConverter::encodingForName(QAnyStringView name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#encodingForName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[Encoding]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Encoding(number)' gives.
      None where Qt gave back none.
    """
    #  std::optional<Encoding>
    #      QStringConverter::encodingForName(QAnyStringView name)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QStringConverter15encodingForNameE14QAnyStringView',
        name,
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QStringConverter.Encoding(found)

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
    chars = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QStringConverter15nameForEncodingENS_8EncodingE',
        e.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QByteArrayView)
  @overload(QByteArrayView, int)
  def encodingForData(
      data: QByteArrayView,
      expectedFirstCharacter: int = 0,
  ) -> Optional[Encoding]:
    """
    Calls Qt's 'std::optional<Encoding>
    QStringConverter::encodingForData(QByteArrayView data, char16_t
    expectedFirstCharacter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#encodingForData

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    expectedFirstCharacter : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    Optional[Encoding]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Encoding(number)' gives.
      None where Qt gave back none.
    """
    #  std::optional<Encoding>
    #      QStringConverter::encodingForData(QByteArrayView data, char16_t
    #      expectedFirstCharacter)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QStringConverter15encodingForDataE14QByteArrayViewDs',
        CuteMixin._valueOf(data), expectedFirstCharacter,
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QStringConverter.Encoding(found)

  @staticmethod
  @overload(QByteArrayView)
  def encodingForHtml(data: QByteArrayView) -> Optional[Encoding]:
    """
    Calls Qt's 'std::optional<Encoding>
    QStringConverter::encodingForHtml(QByteArrayView data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#encodingForHtml

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[Encoding]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Encoding(number)' gives.
      None where Qt gave back none.
    """
    #  std::optional<Encoding>
    #      QStringConverter::encodingForHtml(QByteArrayView data)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QStringConverter15encodingForHtmlE14QByteArrayView',
        CuteMixin._valueOf(data),
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QStringConverter.Encoding(found)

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
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QStringConverter15availableCodecsEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringConverter'

  #  Qt's '~QStringConverter()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QStringConverter behind a cute
  #  one a program made, and removes it by this ritual when the cute object
  #  goes.
  __delete_ritual__ = 'ritual_ZN16QStringConverterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStringConverter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  iface = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iface.GET
  def _getIface(self) -> Optional[Interface]:
    """
    Reads Qt's data member 'const QStringConverter::Interface *
    QStringConverter::iface'.
    """
    #  reads the data member const Interface * QStringConverter::iface
    address = self.uglySide.call('ritual_get_16QStringConverter5iface')
    return QStringConverter.Interface._cuteAt(address)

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

  @iface.SET
  def _setIface(self, value: Interface) -> None:
    """
    Writes Qt's data member 'const QStringConverter::Interface *
    QStringConverter::iface'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QStringConverter.Interface, NoneType)):
      raise TypeException(
          'iface', value, QStringConverter.Interface, NoneType)
    #  writes the data member const Interface * QStringConverter::iface
    self.uglySide.call(
        'ritual_set_16QStringConverter5iface', self._addressOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStringConverter::QStringConverter()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#QStringConverter
    """
    #  QStringConverter::QStringConverter()
    self._noteCreation(QStringConverter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QStringConverterC1Ev',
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
    self._noteCreation(QStringConverter, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QStringConverterC1ENS_8EncodingE6QFlagsIN20QStringConve'
        'rterBase4FlagEE',
        encoding.value, f.value,
    ))

  @overload(Interface)
  @overload(NoneType)
  def __init__(self, i: Optional[Interface]) -> None:
    """
    Calls Qt's 'QStringConverter::QStringConverter(const Interface *i)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverter.html#QStringConverter

    Parameters
    ----------

    i : Optional[Interface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QStringConverter::QStringConverter(const Interface *i)
    self._noteCreation(QStringConverter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QStringConverterC1EPKNS_9InterfaceE',
        self._addressOf(i),
    ))
    self._getUglySide()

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
    self._noteCreation(QStringConverter, lambda: Rituals.callFrom(
        'QtCore',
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
