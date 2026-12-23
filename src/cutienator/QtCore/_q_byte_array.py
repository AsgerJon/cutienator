"""
QByteArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbytearray.h, Qt 6.12.0. Changes made here are lost, save
#  '__bytes__', written by hand on 2026-11-29 and again on 2026-12-07,
#  '__reversed__', 'crbegin', 'crend', 'rbegin', 'rend', written by hand on
#  2026-12-05 (the last four again on 2026-12-12), 'fromStdString',
#  'removeIf', 'toStdString', written by hand on 2026-12-06, 'fromRawData',
#  'setRawData', 'const_reverse_iterator' and 'data_ptr' (its docstring and
#  message), written by hand on 2026-12-12, and '__iadd__', 'append',
#  'begin', 'cbegin', 'cend', 'constBegin', 'constData', 'constEnd', 'data',
#  'end', 'fromPercentEncoding', 'leftJustified', 'number', 'percentDecoded',
#  'prepend', 'push_back', 'push_front', 'rightJustified', 'setNum', 'toHex',
#  'toPercentEncoding', written by hand on 2026-12-14 (number and setNum
#  again on 2026-12-16), and 'FromBase64Result._setDecoded', '__add__',
#  '__radd__' and '__doc__', written by hand on 2026-12-15, and '__eq__',
#  '__ne__', '__lt__', '__gt__', '__le__', '__ge__', written by hand on
#  2026-12-17, and 'at', '__getitem__', '__len__', '__iter__',
#  '__reversed__', written by hand on 2026-12-17, and 'front', 'back',
#  'first', 'last', 'sliced', 'slice', 'chopped', '__getitem__', written by
#  hand on 2026-12-17, and '__init__', 'resize', 'resizeForOverwrite',
#  'reserve', 'fill', 'insert', 'assign', 'append', 'prepend',
#  'leftJustified', 'rightJustified', 'repeated', 'number', 'setNum', written
#  by hand on 2026-12-18, and 'toShort', 'toUShort', 'toInt', 'toUInt',
#  'toLong', 'toULong', 'toLongLong', 'toULongLong', written by hand on
#  2026-12-18, and 'replace', written by hand on 2026-12-18, and 'number',
#  'fromPercentEncoding', 'indexOf', 'lastIndexOf', 'contains', 'count',
#  'startsWith', 'endsWith', 'leftJustified', 'rightJustified', 'split',
#  'toHex', 'toPercentEncoding', 'percentDecoded', 'setNum', '__init__',
#  'resize', 'fill', 'prepend', 'append', 'assign', 'insert', 'replace',
#  'push_back', 'push_front', 'setRawData', 'erase',
#  'FromBase64Result.decodingStatus', 'FromBase64Result._getDecodingStatus',
#  'FromBase64Result._setDecodingStatus', 'FromBase64Result.__doc__',
#  '__doc__', written by hand on 2026-12-22, and 'fromRawData', 'setRawData',
#  '__add__', '__radd__', '__iadd__', 'insert', '__doc__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT, char
from ..occult import Rituals
from . import Qt, QHash, QList, QMap, QMultiHash, QMultiMap, QSet, QArrayData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Never, Optional, Tuple, Union

  from . import QByteArrayView, QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QByteArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QByteArray: a plain Python object standing in front
  of one C++ QByteArray.

  C++ hands a QByteArray around as a copy, so every C++ QByteArray behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QByteArray that has a ritual and that Python can
  call so far, 109 names in all: 'swap', 'isEmpty', 'resize',
  'resizeForOverwrite', 'fill', 'capacity', 'reserve', 'squeeze', 'data',
  'constData', 'detach', 'isDetached', 'isSharedWith', 'clear', 'at',
  '__getitem__', 'front', 'back', 'indexOf', 'lastIndexOf', 'contains',
  'count', 'compare', 'left', 'right', 'mid', 'first', 'last', 'sliced',
  'chopped', 'startsWith', 'endsWith', 'isUpper', 'isLower', 'isValidUtf8',
  'truncate', 'chop', 'slice', 'toLower', 'toUpper', 'trimmed', 'simplified',
  'leftJustified', 'rightJustified', 'prepend', 'append', 'assign', 'insert',
  'remove', 'removeAt', 'removeFirst', 'removeLast', 'replace', '__iadd__',
  'split', 'repeated', 'toShort', 'toUShort', 'toInt', 'toUInt', 'toLong',
  'toULong', 'toLongLong', 'toULongLong', 'toFloat', 'toDouble', 'toBase64',
  'toHex', 'toPercentEncoding', 'percentDecoded', 'setNum', 'setRawData',
  'number', 'fromRawData', 'fromBase64Encoding', 'fromBase64', 'fromHex',
  'fromPercentEncoding', 'begin', 'cbegin', 'constBegin', 'end', 'cend',
  'constEnd', 'push_back', 'push_front', 'shrink_to_fit', 'erase',
  'max_size', 'fromStdString', 'toStdString', 'maxSize', 'size', 'length',
  'isNull', 'nullTerminated', 'nullTerminate', '__eq__', '__ne__', '__lt__',
  '__gt__', '__le__', '__ge__', 'removeIf', '__bytes__', 'rbegin', 'rend',
  'crbegin', 'crend'. It can be made from Python, in 6 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QByteArray::~QByteArray()': the destructor: Python removes its C++
    QByteArray by it, and has no other use for it.
  - Qt's 'QByteArray &QByteArray::operator=(const QByteArray &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QByteArray &QByteArray::operator=(const char *str)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QByteArray::QByteArray(QByteArray &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QByteArray &QByteArray::operator=(QByteArray &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'const void *QByteArray::operator const void *() const': the
    address of the bytes with no type, which C++ takes where any address
    is taken: Python has no such place, and reads the bytes with
    'bytes(a)' or 'a.constData()'.
  - Qt's 'char *QByteArray::data()': takes in Python what 'const char
    *QByteArray::data() const' takes.
  - Qt's 'char &QByteArray::operator[](qsizetype i)': gives 'char', which has
    no cute class yet.
  - Qt's 'char &QByteArray::front()': gives 'char', which has no cute class
    yet.
  - Qt's 'char &QByteArray::back()': gives 'char', which has no cute class
    yet.
  - Qt's 'QByteArray &QByteArray::setNum(short a0, int base)': takes in
    Python what 'QByteArray &QByteArray::setNum(qlonglong a0, int base)'
    takes.
  - Qt's 'QByteArray &QByteArray::setNum(ushort a0, int base)': takes in
    Python what 'QByteArray &QByteArray::setNum(qlonglong a0, int base)'
    takes.
  - Qt's 'QByteArray &QByteArray::setNum(int a0, int base)': takes in Python
    what 'QByteArray &QByteArray::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QByteArray &QByteArray::setNum(uint a0, int base)': takes in Python
    what 'QByteArray &QByteArray::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QByteArray &QByteArray::setNum(long a0, int base)': takes in Python
    what 'QByteArray &QByteArray::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QByteArray &QByteArray::setNum(ulong a0, int base)': takes in
    Python what 'QByteArray &QByteArray::setNum(qlonglong a0, int base)'
    takes.
  - Qt's 'QByteArray &QByteArray::setNum(float a0, char format, int
    precision)': takes in Python what 'QByteArray &QByteArray::setNum(double
    a0, char format, int precision)' takes.
  - Qt's 'QByteArray QByteArray::number(int a0, int base)': takes in Python
    what 'QByteArray QByteArray::number(qlonglong a0, int base)' takes.
  - Qt's 'QByteArray QByteArray::number(uint a0, int base)': takes in Python
    what 'QByteArray QByteArray::number(qlonglong a0, int base)' takes.
  - Qt's 'QByteArray QByteArray::number(long a0, int base)': takes in Python
    what 'QByteArray QByteArray::number(qlonglong a0, int base)' takes.
  - Qt's 'QByteArray QByteArray::number(ulong a0, int base)': takes in Python
    what 'QByteArray QByteArray::number(qlonglong a0, int base)' takes.
  - Qt's 'FromBase64Result QByteArray::fromBase64Encoding(QByteArray
    &&base64, Base64Options options)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QByteArray QByteArray::fromPercentEncoding(QByteArray &&pctEncoded,
    char percent)': takes a type Python has no way to hand over yet.
  - Qt's 'iterator QByteArray::begin()': takes in Python what 'const_iterator
    QByteArray::begin() const' takes.
  - Qt's 'iterator QByteArray::end()': takes in Python what 'const_iterator
    QByteArray::end() const' takes.
  - Qt's 'reverse_iterator QByteArray::rbegin()': takes in Python what
    'const_reverse_iterator QByteArray::rbegin() const' takes.
  - Qt's 'reverse_iterator QByteArray::rend()': takes in Python what
    'const_reverse_iterator QByteArray::rend() const' takes.
  - Qt's 'const DataPointer &QByteArray::data_ptr() const' and 'DataPointer
    &QByteArray::data_ptr()': give the QArrayDataPointer<char> inside the
    QByteArray, a specialization of Qt's class template QArrayDataPointer,
    which has no cute class yet; see 'data_ptr' for what would cover it.
  - Qt's 'QByteArray::QByteArray(const DataPointer &dd)': names
    'QByteArray::DataPointer', which has no cute class yet.
  - Qt's 'QByteArray::QByteArray(DataPointer &&dd)': takes a type Python has
    no way to hand over yet.
  - Qt's 'bool operator==(const char &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator==(const QByteArray &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator!=(const char &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator!=(const QByteArray &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator<(const char &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator>(const QByteArray &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator>(const char &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator<(const QByteArray &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator<=(const char &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator>=(const QByteArray &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator>=(const char &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator<=(const QByteArray &lhs, const char &rhs)'
    takes.
  - Qt's 'bool operator==(const QByteArray &lhs, const char *const &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator!=(const QByteArray &lhs, const char *const &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<(const QByteArray &lhs, const char *const &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>(const QByteArray &lhs, const char *const &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<=(const QByteArray &lhs, const char *const &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>=(const QByteArray &lhs, const char *const &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator==(const char *const &lhs, const QByteArray &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator!=(const char *const &lhs, const QByteArray &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<(const char *const &lhs, const QByteArray &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>(const char *const &lhs, const QByteArray &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator<=(const char *const &lhs, const QByteArray &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator>=(const char *const &lhs, const QByteArray &rhs)':
    names 'char *const', which has no cute class yet.
  - Qt's 'bool operator==(const QByteArray &lhs, const std::nullptr_t &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator!=(const QByteArray &lhs, const std::nullptr_t &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator<(const QByteArray &lhs, const std::nullptr_t &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator>(const QByteArray &lhs, const std::nullptr_t &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator<=(const QByteArray &lhs, const std::nullptr_t &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator>=(const QByteArray &lhs, const std::nullptr_t &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator==(const std::nullptr_t &lhs, const QByteArray &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator!=(const std::nullptr_t &lhs, const QByteArray &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator<(const std::nullptr_t &lhs, const QByteArray &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator>(const std::nullptr_t &lhs, const QByteArray &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator<=(const std::nullptr_t &lhs, const QByteArray &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator>=(const std::nullptr_t &lhs, const QByteArray &rhs)':
    an operator Python has no name for.
  - Qt's 'bool operator==(const QChar &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator==(const QByteArray &lhs, const QChar &rhs)'
    takes.
  - Qt's 'bool operator!=(const QChar &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator!=(const QByteArray &lhs, const QChar &rhs)'
    takes.
  - Qt's 'bool operator<(const QChar &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator>(const QByteArray &lhs, const QChar &rhs)'
    takes.
  - Qt's 'bool operator>(const QChar &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator<(const QByteArray &lhs, const QChar &rhs)'
    takes.
  - Qt's 'bool operator<=(const QChar &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator>=(const QByteArray &lhs, const QChar &rhs)'
    takes.
  - Qt's 'bool operator>=(const QChar &lhs, const QByteArray &rhs)': takes in
    Python what 'bool operator<=(const QByteArray &lhs, const QChar &rhs)'
    takes.
  - Qt's 'bool operator==(const char16_t &lhs, const QByteArray &rhs)': takes
    in Python what 'bool operator==(const QByteArray &lhs, const char16_t
    &rhs)' takes.
  - Qt's 'bool operator!=(const char16_t &lhs, const QByteArray &rhs)': takes
    in Python what 'bool operator!=(const QByteArray &lhs, const char16_t
    &rhs)' takes.
  - Qt's 'bool operator<(const char16_t &lhs, const QByteArray &rhs)': takes
    in Python what 'bool operator>(const QByteArray &lhs, const char16_t
    &rhs)' takes.
  - Qt's 'bool operator>(const char16_t &lhs, const QByteArray &rhs)': takes
    in Python what 'bool operator<(const QByteArray &lhs, const char16_t
    &rhs)' takes.
  - Qt's 'bool operator<=(const char16_t &lhs, const QByteArray &rhs)': takes
    in Python what 'bool operator>=(const QByteArray &lhs, const char16_t
    &rhs)' takes.
  - Qt's 'bool operator>=(const char16_t &lhs, const QByteArray &rhs)': takes
    in Python what 'bool operator<=(const QByteArray &lhs, const char16_t
    &rhs)' takes.

  What has no ritual
  ------------------

  16 of the 283 functions Qt declares: 14 not a gap; 2 a template.

  What to expect
  --------------

  - The C++ QByteArray is created at the first use, not by 'QByteArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QByteArray back gives a copy the ritual made for
    Python, in a new cute QByteArray.
  - Each name of Qt's QByteArray that has no cute function yet,
    'data_ptr', holds a function that raises 'NotImplementedError', and
    its docstring says why and what would cover it.
  - Qt's 'rbegin', 'rend', 'crbegin' and 'crend' are written by hand: each
    gives a cute 'QByteArray.const_reverse_iterator', C++'s
    'std::reverse_iterator<const char *>', with C++'s operators on rituals
    written by hand: 'it[n]', 'it + n', 'it - other', 'it += 1' as C++'s
    '++it', the comparisons, and 'for byte in it'. It holds the array.
  - Qt's template taking a function, 'removeIf', is written by hand: any
    callable of Python is taken, as 'removeIf(lambda c: c == " ")'. Qt
    calls it with each byte, a str of one letter as 'at' gives it, while
    the call runs; what it raises is raised by the call, and the array
    then stays as it was.
  - Qt's 'fromStdString' and 'toStdString' are written by hand: C++'s
    std::string is 'bytes' in Python, every byte, zero bytes too, as
    'fromStdString(b"abc")' and 'toStdString()'. Rituals written by hand
    make the C++ std::string of the bytes and read its bytes, beside the
    rituals of Qt's functions.
  - Where Qt takes one 'char', a letter of Latin-1, a number from 0 to 255
    and one byte are taken, as 'array.fill(0)' and 'array.split(b",")'.
    Written by hand, by 'cutienator.cute.char'.
  - 'fromRawData' and 'setRawData' copy the bytes, where C++ reads them where
    they are: no QByteArray of cutienator reads memory of Python, which goes
    when the program lets go of it.
  - Python's own 'bytes', a 'bytearray' and a 'memoryview' are taken
    wherever a function, a list, a map or a signal takes a QByteArray or a
    QByteArrayView, as in PySide6: 'mime.setData("text/plain", b"abc")'.
    A text is not: 'QByteArray("abc")' makes one of it, in UTF-8.
  - Qt's conversion operators to text of C and to a view of bytes,
    'operator const char *()' and 'operator std::string_view()', which
    C++ calls by itself wherever such text is taken, are '__bytes__',
    written by hand: 'bytes(a)' gives every byte the array holds, zero
    bytes too, as the std::string_view has them.
  """

  #  The enums Qt writes inside QByteArray, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Base64DecodingStatus(CuteNum, scoped=True):
    """
    The enum 'QByteArray::Base64DecodingStatus' of Qt, with the 4 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Ok = Kee[int](0)
    IllegalInputLength = Kee[int](1)
    IllegalCharacter = Kee[int](2)
    IllegalPadding = Kee[int](3)

  class Base64Option(CuteFlags):
    """
    The flags enum 'QByteArray::Base64Option' of Qt, with the 6 names Qt
    gives in it. Qt names the type of its combinations
    'QByteArray::Base64Options'.
    """

    Base64Encoding = 0x0
    Base64UrlEncoding = 0x1
    KeepTrailingEquals = 0x0
    OmitTrailingEquals = 0x2
    IgnoreBase64DecodingErrors = 0x0
    AbortOnBase64DecodingErrors = 0x4

  Base64Options = Base64Option

  #  The classes Qt writes inside QByteArray, each a class in here as in C++.

  class FromBase64Result(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QByteArray::FromBase64Result: a plain Python object
    standing in front of one C++ QByteArray::FromBase64Result.

    C++ hands a QByteArray::FromBase64Result around as a copy, so every C++
    QByteArray::FromBase64Result behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QByteArray::FromBase64Result that has a ritual and
    that Python can call so far, 4 names in all: 'swap', '__bool__',
    '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QByteArray::FromBase64Result are
    attributes, 2 in all: 'decoded' and 'decodingStatus'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QByteArray &QByteArray::FromBase64Result::operator*()': an
      operator Python has no name for.
    - Qt's 'const QByteArray &QByteArray::FromBase64Result::operator*()
      const': an operator Python has no name for.
    - Qt's 'QByteArray::FromBase64Result::~FromBase64Result()': the
      destructor: Python removes its C++ QByteArray::FromBase64Result by it,
      and has no other use for it.

    What has no ritual
    ------------------

    2 of the 11 functions Qt declares: 2 not a gap.

    What to expect
    --------------

    - The C++ QByteArray::FromBase64Result is created by
      'QByteArray::FromBase64Result(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QByteArray::FromBase64Result back gives a copy the
      ritual made for Python, in a new cute QByteArray::FromBase64Result.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QByteArray::FromBase64Result'

    #  Qt's '~QByteArray::FromBase64Result()'. Naming it makes this a value
    #  class: Python owns every C++ QByteArray::FromBase64Result behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QByteArray16FromBase64ResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QByteArray::FromBase64Result, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    decoded = Field()
    decodingStatus = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @decoded.GET
    def _getDecoded(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QByteArray::FromBase64Result::decoded' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QByteArray::FromBase64Result. It keeps this object alive while it is
      held.
      """
      #  reads the data member QByteArray
      #      QByteArray::FromBase64Result::decoded
      address = self.uglySide.call(
          'ritual_get_10QByteArray16FromBase64Result7decoded',
      )
      return QByteArray._cuteInside(address, self)

    @decodingStatus.GET
    def _getDecodingStatus(self) -> QByteArray.Base64DecodingStatus:
      """
      Reads Qt's data member 'QByteArray::Base64DecodingStatus
      QByteArray::FromBase64Result::decodingStatus', which says whether the
      text was base 64, and what was wrong with it. Written by hand on
      2026-12-22.
      """
      #  reads the data member QByteArray::Base64DecodingStatus
      #      QByteArray::FromBase64Result::decodingStatus
      return QByteArray.Base64DecodingStatus(self.uglySide.call(
          'ritual_get_10QByteArray16FromBase64Result14decodingStatus',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @decodingStatus.SET
    def _setDecodingStatus(
        self, value: QByteArray.Base64DecodingStatus) -> None:
      """
      Writes Qt's data member 'QByteArray::Base64DecodingStatus
      QByteArray::FromBase64Result::decodingStatus'. Anything but what the
      member holds is refused with 'TypeException'. Written by hand on
      2026-12-22.
      """
      if not isinstance(value, QByteArray.Base64DecodingStatus):
        raise TypeException(
            'decodingStatus', value, QByteArray.Base64DecodingStatus)
      #  writes the data member QByteArray::Base64DecodingStatus
      #      QByteArray::FromBase64Result::decodingStatus
      self.uglySide.call(
          'ritual_set_10QByteArray16FromBase64Result14decodingStatus',
          value.value,
      )

    @decoded.SET
    def _setDecoded(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QByteArray::FromBase64Result::decoded'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..cute import BytesLike
      value = BytesLike.fit(QByteArray, value)
      if not isinstance(value, QByteArray):
        raise TypeException('decoded', value, QByteArray)
      #  writes the data member QByteArray
      #      QByteArray::FromBase64Result::decoded
      self.uglySide.call(
          'ritual_set_10QByteArray16FromBase64Result7decoded',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FromBase64Result:
      """
      Gives a new QByteArray::FromBase64Result made by Qt's copy constructor:
      a C++ QByteArray::FromBase64Result of its own, which Python owns,
      holding what this one holds.
      """
      return QByteArray.FromBase64Result(self)

    def __deepcopy__(self, memo: dict) -> FromBase64Result:
      """As '__copy__': C++ copies a QByteArray::FromBase64Result whole."""
      return QByteArray.FromBase64Result(self)

    def __bool__(self) -> bool:
      """
      Calls Qt's 'bool QByteArray::FromBase64Result::operator bool() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qbytearray-frombase64result.html#operator bool
      """
      #  bool QByteArray::FromBase64Result::operator bool() const
      return self.uglySide.call(
          'ritual_ZNK10QByteArray16FromBase64ResultcvbEv',
      )

    @overload(THIS)
    def __eq__(self, rhs: QByteArray.FromBase64Result) -> bool:
      """
      Calls Qt's 'bool operator==(const QByteArray::FromBase64Result &lhs,
      const QByteArray::FromBase64Result &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qbytearray-frombase64result.html#operator==

      Parameters
      ----------

      rhs : QByteArray.FromBase64Result
        Passed on as a value: Qt reads the C++ QByteArray::FromBase64Result,
        which stays Python's own.
      """
      #  bool operator==(const QByteArray::FromBase64Result &lhs, const
      #      QByteArray::FromBase64Result &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN10QByteArray16FromBase64ResultES2_',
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
    def __ne__(self, rhs: QByteArray.FromBase64Result) -> bool:
      """
      Calls Qt's 'bool operator!=(const QByteArray::FromBase64Result &lhs,
      const QByteArray::FromBase64Result &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qbytearray-frombase64result.html#operator!=

      Parameters
      ----------

      rhs : QByteArray.FromBase64Result
        Passed on as a value: Qt reads the C++ QByteArray::FromBase64Result,
        which stays Python's own.
      """
      #  bool operator!=(const QByteArray::FromBase64Result &lhs, const
      #      QByteArray::FromBase64Result &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZneRKN10QByteArray16FromBase64ResultES2_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QByteArray::FromBase64Result::FromBase64Result()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbytearray-frombase64result.html
      """
      #  QByteArray::FromBase64Result::FromBase64Result()
      self._noteCreation(
          QByteArray.FromBase64Result, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN10QByteArray16FromBase64ResultC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QByteArray.FromBase64Result) -> None:
      """
      Calls Qt's 'QByteArray::FromBase64Result::FromBase64Result(const
      QByteArray::FromBase64Result &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qbytearray-frombase64result.html

      Parameters
      ----------

      other : QByteArray.FromBase64Result
        Passed on as a value: Qt reads the C++ QByteArray::FromBase64Result,
        which stays Python's own.
      """
      #  QByteArray::FromBase64Result::FromBase64Result(const
      #      QByteArray::FromBase64Result &other)
      self._noteCreation(
          QByteArray.FromBase64Result, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN10QByteArray16FromBase64ResultC1ERKS0_',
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

    @overload(THIS)
    def swap(self, other: QByteArray.FromBase64Result) -> None:
      """
      Calls Qt's 'void
      QByteArray::FromBase64Result::swap(QByteArray::FromBase64Result
      &other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qbytearray-frombase64result.html#swap

      Parameters
      ----------

      other : QByteArray.FromBase64Result
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QByteArray::FromBase64Result::swap(QByteArray::FromBase64Result
      #      &other)
      self.uglySide.call(
          'ritual_ZN10QByteArray16FromBase64Result4swapERS0_',
          self._valueOf(other),
      )

  class const_reverse_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QByteArray::const_reverse_iterator, C++'s
    'std::reverse_iterator<const char *>': a plain Python object standing in
    front of one, which stands at a byte of a QByteArray and goes from the
    last byte to the first. 'rbegin', 'crbegin', 'rend' and 'crend' give it.
    Written by hand on 2026-12-12, on rituals written by hand, each one
    operator C++ writes on such an iterator; no class run writes it.

    A C++ QByteArray::const_reverse_iterator behind a cute one is Python's
    own, made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the QByteArray
    that gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': the byte 'n' steps on, towards the first;
      'it[0]' is C++'s '*it', the byte it stands at. A str of the one
      letter C has for the byte, as 'QByteArray.at' gives it.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or
      back; 'it += n' and 'it -= n' step this one, so C++'s '++it' is
      'it += 1' and '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it'
      stands, so 'x.crend() - x.crbegin()' is the size.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <=
      other' and 'it >= other', as C++ compares them: 'it < other' where
      'it' stands before 'other' on the way from the last byte to the
      first.
    - 'for byte in it': each byte from the one it stands at to the first,
      as C++'s 'for (; it != x.crend(); ++it)' reads them; the iterator
      itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QByteArray gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the bytes where the QByteArray kept
      them when it was made: a change of the array that moves them, as one
      making it longer, leaves it reading memory that is gone, and no step
      past the bytes of the array is checked. Walk it before changing the
      array.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QByteArray::const_reverse_iterator'

    #  The ritual removing a C++ QByteArray::const_reverse_iterator a ritual
    #  made for Python. Naming it makes Python own every one behind a cute
    #  one.
    __delete_ritual__ = (
        'ritual_drop_QByteArray__QByteArray_const_reverse_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __getitem__(self, n: int) -> str:
      """
      Calls C++'s 'reference reverse_iterator::operator[](difference_type n)
      const' of 'QByteArray::const_reverse_iterator', by a ritual written by
      hand: the byte 'n' steps on from where the iterator stands, towards the
      first; 'it[0]' is the one it stands at, C++'s '*it'. As in C++, no step
      past the bytes of the QByteArray is checked.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      str
        The letter C has for the byte, a str of one letter, as
        'QByteArray.at' gives it.
      """
      #  reference reverse_iterator::operator[](difference_type n) const
      letter = self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_at', n,
      )
      return letter.decode('latin-1')

    @overload(THIS)
    def __eq__(self, other: QByteArray.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator==(const reverse_iterator &x, const
      reverse_iterator &y)', by a ritual written by hand: whether both
      stand at the same byte.

      Parameters
      ----------

      other : QByteArray.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const reverse_iterator &x, const reverse_iterator
      #      &y)
      return self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_equal',
          self._valueOf(other),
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
    def __ne__(self, other: QByteArray.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator!=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s '!(x == y)': on the ritual of
      '__eq__'.

      Parameters
      ----------

      other : QByteArray.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const reverse_iterator &x, const reverse_iterator
      #      &y), as !(x == y)
      return not self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_equal',
          self._valueOf(other),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __lt__(self, other: QByteArray.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator<(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands before 'other'
      on the way from the last byte to the first, which is C++'s 'x - y <
      0': on the ritual of '__sub__'.
      """
      return self - other < 0

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __gt__(self, other: QByteArray.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator>(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands after 'other'
      on the way from the last byte to the first, which is C++'s 'x - y >
      0': on the ritual of '__sub__'.
      """
      return self - other > 0

    @overload.fallback
    def __gt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __le__(self, other: QByteArray.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator<=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s 'x - y <= 0': on the ritual of
      '__sub__'.
      """
      return self - other <= 0

    @overload.fallback
    def __le__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ge__(self, other: QByteArray.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator>=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s 'x - y >= 0': on the ritual of
      '__sub__'.
      """
      return self - other >= 0

    @overload.fallback
    def __ge__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, n: int) -> QByteArray.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator reverse_iterator::operator+(
      difference_type n) const', by a ritual written by hand: a new
      iterator 'n' steps on, towards the first byte, back with 'n' below
      0. It holds the QByteArray this one holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QByteArray.const_reverse_iterator
        A new cute QByteArray::const_reverse_iterator around the one the
        ritual made. Python owns it.
      """
      #  reverse_iterator reverse_iterator::operator+(difference_type n)
      #      const
      address = self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_plus', n,
      )
      made = QByteArray.const_reverse_iterator._cuteOwning(address)
      made._standOn(*(self.__stands_on__ or ()))
      return made

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QByteArray.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator operator+(difference_type n, const
      reverse_iterator &x)', which is C++'s 'x + n': as '__add__'.
      """
      return self + n

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __sub__(self, other: QByteArray.const_reverse_iterator) -> int:
      """
      Calls C++'s 'difference_type operator-(const reverse_iterator &x,
      const reverse_iterator &y)', by a ritual written by hand: how many
      steps 'other' takes to stand where this iterator stands, below 0
      where this one stands before it.

      Parameters
      ----------

      other : QByteArray.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const reverse_iterator &x, const
      #      reverse_iterator &y)
      return self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QByteArray.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator reverse_iterator::operator-(
      difference_type n) const', which is C++'s 'x + -n': as '__add__'.
      """
      return self + -n

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, n: int) -> QByteArray.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator &reverse_iterator::operator+=(
      difference_type n)', by a ritual written by hand: this iterator
      steps 'n' on, towards the first byte, back with 'n' below 0; C++'s
      '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reverse_iterator &reverse_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_step', n,
      )
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QByteArray.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator &reverse_iterator::operator-=(
      difference_type n)', which is C++'s 'x += -n': on the ritual of
      '__iadd__'; C++'s '--it' is 'it -= 1'.

      Parameters
      ----------

      n : int
        Passed on as its negative.
      """
      #  reverse_iterator &reverse_iterator::operator-=(difference_type n)
      self.uglySide.call(
          'ritual_cute_byte_array_reverse_iterator_step', -n,
      )
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    def __iter__(self) -> Iterator[str]:
      """
      Gives each byte from the one this iterator stands at to the first of
      the QByteArray, as C++'s 'for (; it != x.crend(); ++it)' reads them, as
      'for byte in x.rbegin()'. Written by hand: '__sub__' counts the steps
      to 'crend()' of the QByteArray the iterator holds, once, and
      '__getitem__' reads each; the iterator itself stays where it stands. As
      in C++, the QByteArray must not change while the walk goes on.

      Returns
      -------

      Iterator[str]
        Each byte, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QByteArray: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QByteArray):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so
        where it ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QByteArray').split()))
      count = owner.crend() - self

      def walk() -> Iterator[str]:
        """Reads each, from where the iterator stands."""
        for n in range(count):
          yield self[n]

      return walk()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  @overload(int)
  @overload(int, int)
  def number(n: int, base: int = 10) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::number(qlonglong a0, int base)'.
    Python's int has no size: the number goes to the form for a 'qlonglong',
    and one above 2 ** 63 - 1 to the form for a 'qulonglong'. Qt writes the
    same figures by its narrower forms. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#number

    Parameters
    ----------

    n : int
      Passed on as it is.

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.

    ValueError
      'base' is not from 2 to 36, which Qt asks for and does not look at.
    """
    #  QByteArray QByteArray::number(qlonglong a0, int base)
    #  QByteArray QByteArray::number(qulonglong a0, int base)
    QByteArray._baseOf(base, 'QByteArray::number')
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(n, {
        'qlonglong': 'ritual_ZN10QByteArray6numberExi',
        'qulonglong': 'ritual_ZN10QByteArray6numberEyi',
    })
    address = Rituals.callFrom('QtCore', ritual, n, base)
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(float)
  @overload(float, str)
  @overload(float, char, int)
  def number(
      n: float,
      format: Union[str, int, bytes] = 'g',
      precision: int = 6,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::number(double a0, char format, int
    precision)'.

    Written by hand on 2026-12-14 (the ledger's P49): 'format' may be left
    out, as Qt lets it; 'number(2.5)' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#number

    Parameters
    ----------

    n : float
      Passed on as it is.

    format : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then 'g'.
      A number is taken only with a precision after it: without one,
      'number(2.0, 16)' writes the whole number 2 in base 16, and C++ calls
      it ambiguous.

    precision : int
      Passed on as it is. May be left out, as in Qt: it is then 6.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    OverflowError
      'precision' is so near the largest int that Qt's count of the digits
      overflows.

    MemoryError
      The system has no room for so many digits: C++ would end the
      program.
    """
    #  QByteArray QByteArray::number(double a0, char format, int precision)
    QByteArray._digitsFor(precision, 'QByteArray::number')
    format = char.byteOf('format', format)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArray6numberEdci',
        n, format, precision,
    )
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(bytes)
  def fromRawData(data: bytes) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::fromRawData(const char *data,
    qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#fromRawData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    QByteArray
      A new cute QByteArray that holds a copy of the bytes. Python owns it.
      In C++ it reads the bytes where they are, and so does every copy C++
      makes of it, as the one a QVariant or a QMimeData holds: the program
      sees to it that the bytes stay. Python removes its bytes by itself, so
      Qt's 'detach' gives the QByteArray its own at once. Written by hand on
      2026-12-22.

    Raises
    ------

    MemoryError
      The system has no room for the copy: C++ would end the program.
    """
    #  QByteArray QByteArray::fromRawData(const char *data, qsizetype size)
    QByteArray._roomFor(len(data), 1, 'QByteArray::fromRawData')
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArray11fromRawDataEPKcx', data, len(data),
    )
    made = QByteArray._cuteOwning(address)
    QByteArray.detach(made)
    return made

  @staticmethod
  @overload(THIS)
  @overload(THIS, Base64Options)
  def fromBase64Encoding(
      base64: QByteArray,
      options: Base64Options = Base64Options.Base64Encoding,
  ) -> FromBase64Result:
    """
    Calls Qt's 'FromBase64Result QByteArray::fromBase64Encoding(const
    QByteArray &base64, Base64Options options)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#fromBase64Encoding

    Parameters
    ----------

    base64 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    options : Base64Options
      Passed on as its number. May be left out, as in Qt: it is then
      Base64Options.Base64Encoding.

    Returns
    -------

    FromBase64Result
      A new cute QByteArray::FromBase64Result around the copy Qt gave back.
      Python owns it.
    """
    #  FromBase64Result QByteArray::fromBase64Encoding(const QByteArray
    #      &base64, Base64Options options)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QByteArray18fromBase64EncodingERKS_6QFlagsINS_12Base64O'
        'ptionEE',
        CuteMixin._valueOf(base64), options.value,
    )
    return QByteArray.FromBase64Result._cuteOwning(address)

  @staticmethod
  @overload(THIS)
  @overload(THIS, Base64Options)
  def fromBase64(
      base64: QByteArray,
      options: Base64Options = Base64Options.Base64Encoding,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::fromBase64(const QByteArray &base64,
    Base64Options options)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#fromBase64

    Parameters
    ----------

    base64 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    options : Base64Options
      Passed on as its number. May be left out, as in Qt: it is then
      Base64Options.Base64Encoding.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::fromBase64(const QByteArray &base64,
    #      Base64Options options)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QByteArray10fromBase64ERKS_6QFlagsINS_12Base64OptionEE',
        CuteMixin._valueOf(base64), options.value,
    )
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(THIS)
  def fromHex(hexEncoded: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::fromHex(const QByteArray
    &hexEncoded)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#fromHex

    Parameters
    ----------

    hexEncoded : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::fromHex(const QByteArray &hexEncoded)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArray7fromHexERKS_',
        CuteMixin._valueOf(hexEncoded),
    )
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(THIS)
  @overload(THIS, char)
  def fromPercentEncoding(
      pctEncoded: QByteArray,
      percent: Union[str, int, bytes] = '%',
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::fromPercentEncoding(const QByteArray
    &pctEncoded, char percent)'.

    Written by hand on 2026-12-14 (the ledger's P49): 'percent' may be left
    out, as Qt lets it; with one argument the call was refused.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytearray.html#fromPercentEncoding

    Parameters
    ----------

    pctEncoded : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    percent : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then '%'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::fromPercentEncoding(const QByteArray
    #      &pctEncoded, char percent)
    percent = char.byteOf('percent', percent)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArray19fromPercentEncodingERKS_c',
        CuteMixin._valueOf(pctEncoded), percent,
    )
    return QByteArray._cuteOwning(address)

  @staticmethod
  def maxSize() -> int:
    """
    Calls Qt's 'qsizetype QByteArray::maxSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#maxSize
    """
    #  qsizetype QByteArray::maxSize()
    return Rituals.callFrom('QtCore', 'ritual_ZN10QByteArray7maxSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QByteArray'

  #  Qt's '~QByteArray()'. Naming it makes this a value class: Python owns
  #  every C++ QByteArray behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QByteArrayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QByteArray::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isEmpty
    """
    #  bool QByteArray::isEmpty() const
    return self.uglySide.call('ritual_ZNK10QByteArray7isEmptyEv')

  def capacity(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::capacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#capacity
    """
    #  qsizetype QByteArray::capacity() const
    return self.uglySide.call('ritual_ZNK10QByteArray8capacityEv')

  def data(self) -> bytes:
    """
    Calls Qt's 'const char *QByteArray::data() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    bytes begin, and Python reads every byte of the array from there,
    zero bytes too, as many as 'size()' says, as 'bytes(array)' does. It
    gave text, read to the first zero byte and as UTF-8, which cut
    'QByteArray(b"a\\0b")' short and refused bytes that are no text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#data

    Returns
    -------

    bytes
      The bytes of the array; b'' of an array that holds none, a null
      one too, for which Qt gives no address.
    """
    #  const char *QByteArray::data() const
    chars = self.uglySide.call('ritual_ZNK10QByteArray4dataEv')
    if not chars:
      return b''
    #  Not 'ctypes.string_at', which takes the size as a C 'int'; see
    #  '__bytes__'.
    return (ctypes.c_char * self.size()).from_address(chars).raw

  def constData(self) -> bytes:
    """
    Calls Qt's 'const char *QByteArray::constData() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    bytes begin, and Python reads every byte of the array from there,
    zero bytes too, as many as 'size()' says, as 'bytes(array)' does. It
    gave text, read to the first zero byte and as UTF-8, which cut
    'QByteArray(b"a\\0b")' short and refused bytes that are no text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#constData

    Returns
    -------

    bytes
      The bytes of the array; b'' of an array that holds none, a null
      one too, for which Qt gives no address.
    """
    #  const char *QByteArray::constData() const
    chars = self.uglySide.call('ritual_ZNK10QByteArray9constDataEv')
    if not chars:
      return b''
    #  Not 'ctypes.string_at', which takes the size as a C 'int'; see
    #  '__bytes__'.
    return (ctypes.c_char * self.size()).from_address(chars).raw

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QByteArray::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isDetached
    """
    #  bool QByteArray::isDetached() const
    return self.uglySide.call('ritual_ZNK10QByteArray10isDetachedEv')

  @overload(THIS)
  def isSharedWith(self, other: QByteArray) -> bool:
    """
    Calls Qt's 'bool QByteArray::isSharedWith(const QByteArray &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isSharedWith

    Parameters
    ----------

    other : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QByteArray::isSharedWith(const QByteArray &other) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray12isSharedWithERKS_', self._valueOf(other),
    )

  @overload(int)
  def at(self, i: int) -> str:
    """
    Calls Qt's 'char QByteArray::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own.
    """
    #  char QByteArray::at(qsizetype i) const
    i = self._placeAt(i, self.size())
    letter = self.uglySide.call('ritual_ZNK10QByteArray2atEx', i)
    return letter.decode('latin-1')

  def front(self) -> str:
    """
    Calls Qt's 'char QByteArray::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#front

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is none, as the QByteArray is empty. Qt itself does not look.
    """
    #  char QByteArray::front() const
    self._placeAt(0, self.size())
    letter = self.uglySide.call('ritual_ZNK10QByteArray5frontEv')
    return letter.decode('latin-1')

  def back(self) -> str:
    """
    Calls Qt's 'char QByteArray::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#back

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is none, as the QByteArray is empty. Qt itself does not look.
    """
    #  char QByteArray::back() const
    self._placeAt(0, self.size())
    letter = self.uglySide.call('ritual_ZNK10QByteArray4backEv')
    return letter.decode('latin-1')

  @overload(char)
  @overload(char, int)
  def indexOf(self, c: Union[str, int, bytes], from_: int = 0) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::indexOf(char c, qsizetype from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#indexOf

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qsizetype QByteArray::indexOf(char c, qsizetype from) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK10QByteArray7indexOfEcx', c, from_,
    )

  @overload(QByteArrayView)
  @overload(QByteArrayView, int)
  def indexOf(self, bv: QByteArrayView, from_: int = 0) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::indexOf(QByteArrayView bv, qsizetype
    from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#indexOf

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qsizetype QByteArray::indexOf(QByteArrayView bv, qsizetype from) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray7indexOfE14QByteArrayViewx',
        self._valueOf(bv), from_,
    )

  @overload(char)
  @overload(char, int)
  def lastIndexOf(self, c: Union[str, int, bytes], from_: int = -1) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::lastIndexOf(char c, qsizetype from)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#lastIndexOf

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  qsizetype QByteArray::lastIndexOf(char c, qsizetype from) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK10QByteArray11lastIndexOfEcx', c, from_,
    )

  @overload(QByteArrayView)
  def lastIndexOf(self, bv: QByteArrayView) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::lastIndexOf(QByteArrayView bv) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#lastIndexOf

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  qsizetype QByteArray::lastIndexOf(QByteArrayView bv) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray11lastIndexOfE14QByteArrayView',
        self._valueOf(bv),
    )

  @overload(QByteArrayView, int)
  def lastIndexOf(self, bv: QByteArrayView, from_: int) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::lastIndexOf(QByteArrayView bv,
    qsizetype from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#lastIndexOf

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    from_ : int
      Passed on as it is.
    """
    #  qsizetype QByteArray::lastIndexOf(QByteArrayView bv, qsizetype from)
    #      const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray11lastIndexOfE14QByteArrayViewx',
        self._valueOf(bv), from_,
    )

  @overload(char)
  def contains(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QByteArray::contains(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#contains

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QByteArray::contains(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK10QByteArray8containsEc', c,
    )

  @overload(QByteArrayView)
  def contains(self, bv: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QByteArray::contains(QByteArrayView bv) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#contains

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QByteArray::contains(QByteArrayView bv) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray8containsE14QByteArrayView',
        self._valueOf(bv),
    )

  @overload(char)
  def count(self, c: Union[str, int, bytes]) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::count(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#count

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  qsizetype QByteArray::count(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK10QByteArray5countEc', c,
    )

  @overload(QByteArrayView)
  def count(self, bv: QByteArrayView) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::count(QByteArrayView bv) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#count

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  qsizetype QByteArray::count(QByteArrayView bv) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray5countE14QByteArrayView', self._valueOf(bv),
    )

  @overload()
  def count(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#count
    """
    #  qsizetype QByteArray::count() const
    return self.uglySide.call('ritual_ZNK10QByteArray5countEv')

  @overload(QByteArrayView)
  def compare(self, a: QByteArrayView) -> int:
    """
    Calls Qt's 'int QByteArray::compare(QByteArrayView a) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#compare

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  int QByteArray::compare(QByteArrayView a) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray7compareE14QByteArrayView', self._valueOf(a),
    )

  @overload(QByteArrayView, Qt.CaseSensitivity)
  def compare(self, a: QByteArrayView, cs: Qt.CaseSensitivity) -> int:
    """
    Calls Qt's 'int QByteArray::compare(QByteArrayView a, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#compare

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  int QByteArray::compare(QByteArrayView a, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray7compareE14QByteArrayViewN2Qt15CaseSensitivi'
        'tyE',
        self._valueOf(a), cs.value,
    )

  @overload(int)
  def left(self, n: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::left(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#left

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::left(qsizetype n) const
    address = self.uglySide.call('ritual_ZNKR10QByteArray4leftEx', n)
    return QByteArray._cuteOwning(address)

  @overload(int)
  def right(self, n: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::right(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#right

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::right(qsizetype n) const
    address = self.uglySide.call('ritual_ZNKR10QByteArray5rightEx', n)
    return QByteArray._cuteOwning(address)

  @overload(int)
  @overload(int, int)
  def mid(self, index: int, len: int = -1) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::mid(qsizetype index, qsizetype len)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#mid

    Parameters
    ----------

    index : int
      Passed on as it is.

    len : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::mid(qsizetype index, qsizetype len) const
    address = self.uglySide.call(
        'ritual_ZNKR10QByteArray3midExx', index, len,
    )
    return QByteArray._cuteOwning(address)

  @overload(int)
  def first(self, n: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::first(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#first

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray QByteArray::first(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNKR10QByteArray5firstEx', n)
    return QByteArray._cuteOwning(address)

  @overload(int)
  def last(self, n: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::last(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#last

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray QByteArray::last(qsizetype n) const
    self._checkPart(0, n, self.size())
    address = self.uglySide.call('ritual_ZNKR10QByteArray4lastEx', n)
    return QByteArray._cuteOwning(address)

  @overload(int)
  def sliced(self, pos: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::sliced(qsizetype pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray QByteArray::sliced(qsizetype pos) const
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZNKR10QByteArray6slicedEx', pos)
    return QByteArray._cuteOwning(address)

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::sliced(qsizetype pos, qsizetype n)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray QByteArray::sliced(qsizetype pos, qsizetype n) const
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call('ritual_ZNKR10QByteArray6slicedExx', pos, n)
    return QByteArray._cuteOwning(address)

  @overload(int)
  def chopped(self, len: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::chopped(qsizetype len) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#chopped

    Parameters
    ----------

    len : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray QByteArray::chopped(qsizetype len) const
    self._checkPart(0, len, self.size())
    address = self.uglySide.call('ritual_ZNKR10QByteArray7choppedEx', len)
    return QByteArray._cuteOwning(address)

  @overload(QByteArrayView)
  def startsWith(self, bv: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QByteArray::startsWith(QByteArrayView bv) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#startsWith

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QByteArray::startsWith(QByteArrayView bv) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray10startsWithE14QByteArrayView',
        self._valueOf(bv),
    )

  @overload(char)
  def startsWith(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QByteArray::startsWith(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#startsWith

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QByteArray::startsWith(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK10QByteArray10startsWithEc', c,
    )

  @overload(char)
  def endsWith(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QByteArray::endsWith(char c) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#endsWith

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QByteArray::endsWith(char c) const
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZNK10QByteArray8endsWithEc', c,
    )

  @overload(QByteArrayView)
  def endsWith(self, bv: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QByteArray::endsWith(QByteArrayView bv) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#endsWith

    Parameters
    ----------

    bv : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QByteArray::endsWith(QByteArrayView bv) const
    return self.uglySide.call(
        'ritual_ZNK10QByteArray8endsWithE14QByteArrayView',
        self._valueOf(bv),
    )

  def isUpper(self) -> bool:
    """
    Calls Qt's 'bool QByteArray::isUpper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isUpper
    """
    #  bool QByteArray::isUpper() const
    return self.uglySide.call('ritual_ZNK10QByteArray7isUpperEv')

  def isLower(self) -> bool:
    """
    Calls Qt's 'bool QByteArray::isLower() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isLower
    """
    #  bool QByteArray::isLower() const
    return self.uglySide.call('ritual_ZNK10QByteArray7isLowerEv')

  def isValidUtf8(self) -> bool:
    """
    Calls Qt's 'bool QByteArray::isValidUtf8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isValidUtf8
    """
    #  bool QByteArray::isValidUtf8() const
    return self.uglySide.call('ritual_ZNK10QByteArray11isValidUtf8Ev')

  def toLower(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::toLower() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toLower

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::toLower() const
    address = self.uglySide.call('ritual_ZNKR10QByteArray7toLowerEv')
    return QByteArray._cuteOwning(address)

  def toUpper(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::toUpper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toUpper

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::toUpper() const
    address = self.uglySide.call('ritual_ZNKR10QByteArray7toUpperEv')
    return QByteArray._cuteOwning(address)

  def trimmed(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::trimmed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#trimmed

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::trimmed() const
    address = self.uglySide.call('ritual_ZNKR10QByteArray7trimmedEv')
    return QByteArray._cuteOwning(address)

  def simplified(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::simplified() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#simplified

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::simplified() const
    address = self.uglySide.call('ritual_ZNKR10QByteArray10simplifiedEv')
    return QByteArray._cuteOwning(address)

  @overload(int)
  @overload(int, char)
  @overload(int, char, bool)
  def leftJustified(
      self,
      width: int,
      fill: Union[str, int, bytes] = ' ',
      truncate: bool = False,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::leftJustified(qsizetype width, char
    fill, bool truncate) const'.

    Written by hand on 2026-12-14 (the ledger's P49): 'fill' may be left out,
    as Qt lets it; 'leftJustified(5)' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#leftJustified

    Parameters
    ----------

    width : int
      Passed on as it is.

    fill : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then a space.

    truncate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray QByteArray::leftJustified(qsizetype width, char fill, bool
    #      truncate) const
    self._roomFor(width, 1, 'QByteArray::leftJustified')
    fill = char.byteOf('fill', fill)
    address = self.uglySide.call(
        'ritual_ZNK10QByteArray13leftJustifiedExcb',
        width, fill, truncate,
    )
    return QByteArray._cuteOwning(address)

  @overload(int)
  @overload(int, char)
  @overload(int, char, bool)
  def rightJustified(
      self,
      width: int,
      fill: Union[str, int, bytes] = ' ',
      truncate: bool = False,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::rightJustified(qsizetype width, char
    fill, bool truncate) const'.

    Written by hand on 2026-12-14 (the ledger's P49): 'fill' may be left out,
    as Qt lets it; 'rightJustified(5)' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#rightJustified

    Parameters
    ----------

    width : int
      Passed on as it is.

    fill : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then a space.

    truncate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray QByteArray::rightJustified(qsizetype width, char fill, bool
    #      truncate) const
    self._roomFor(width, 1, 'QByteArray::rightJustified')
    fill = char.byteOf('fill', fill)
    address = self.uglySide.call(
        'ritual_ZNK10QByteArray14rightJustifiedExcb',
        width, fill, truncate,
    )
    return QByteArray._cuteOwning(address)

  @overload(char)
  def split(self, sep: Union[str, int, bytes]) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QByteArray::split(char sep) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#split

    Parameters
    ----------

    sep : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QByteArray::split(char sep) const
    sep = char.byteOf('sep', sep)
    address = self.uglySide.call(
        'ritual_ZNK10QByteArray5splitEc', sep,
    )
    return QList[QByteArray]._cuteOwning(address)

  @overload(int)
  def repeated(self, times: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::repeated(qsizetype times) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#repeated

    Parameters
    ----------

    times : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray QByteArray::repeated(qsizetype times) const
    self._roomFor(times * self.size(), 1, 'QByteArray::repeated')
    address = self.uglySide.call('ritual_ZNK10QByteArray8repeatedEx', times)
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(int)
  def toShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'short QByteArray::toShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toShort

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  short QByteArray::toShort(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray7toShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ushort QByteArray::toUShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toUShort

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  ushort QByteArray::toUShort(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toUShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray8toUShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QByteArray::toInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toInt

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  int QByteArray::toInt(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray5toIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'uint QByteArray::toUInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toUInt

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  uint QByteArray::toUInt(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toUInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray6toUIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'long QByteArray::toLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  long QByteArray::toLong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray6toLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ulong QByteArray::toULong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toULong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  ulong QByteArray::toULong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toULong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray7toULongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qlonglong QByteArray::toLongLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toLongLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  qlonglong QByteArray::toLongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toLongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray10toLongLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qulonglong QByteArray::toULongLong(bool *ok, int base)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toULongLong

    Parameters
    ----------

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.

    Raises
    ------

    ValueError
      'base' is not 0 and not one from 2 to 36: Qt's reading of the digits
      ends the program.
    """
    #  qulonglong QByteArray::toULongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QByteArray::toULongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray11toULongLongEPbi',
        ctypes.addressof(ok), base,
    )
    return given, ok.value

  def toFloat(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QByteArray::toFloat(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toFloat

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QByteArray::toFloat(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray7toFloatEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toDouble(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'double QByteArray::toDouble(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toDouble

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  double QByteArray::toDouble(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK10QByteArray8toDoubleEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  @overload()
  @overload(Base64Options)
  def toBase64(
      self,
      options: Base64Options = Base64Options.Base64Encoding,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::toBase64(Base64Options options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toBase64

    Parameters
    ----------

    options : Base64Options
      Passed on as its number. May be left out, as in Qt: it is then
      Base64Options.Base64Encoding.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::toBase64(Base64Options options) const
    address = self.uglySide.call(
        'ritual_ZNK10QByteArray8toBase64E6QFlagsINS_12Base64OptionEE',
        options.value,
    )
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(char)
  def toHex(self, separator: Union[str, int, bytes] = '\x00') -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::toHex(char separator) const'.

    Written by hand on 2026-12-14 (the ledger's P49): 'separator' may be left
    out, as Qt lets it; 'toHex()' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toHex

    Parameters
    ----------

    separator : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then the
      letter of the number 0, with which Qt puts nothing between the bytes.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::toHex(char separator) const
    separator = char.byteOf('separator', separator)
    address = self.uglySide.call(
        'ritual_ZNK10QByteArray5toHexEc', separator,
    )
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(THIS)
  @overload(THIS, THIS)
  @overload(THIS, THIS, char)
  def toPercentEncoding(
      self,
      exclude: Optional[QByteArray] = None,
      include: Optional[QByteArray] = None,
      percent: Union[str, int, bytes] = '%',
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::toPercentEncoding(const QByteArray
    &exclude, const QByteArray &include, char percent) const'.

    Written by hand on 2026-12-14 (the ledger's P49): each argument may be
    left out, as Qt lets it; 'toPercentEncoding()' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toPercentEncoding

    Parameters
    ----------

    exclude : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    include : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    percent : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then '%'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::toPercentEncoding(const QByteArray &exclude,
    #      const QByteArray &include, char percent) const
    percent = char.byteOf('percent', percent)
    if exclude is None:
      exclude = QByteArray()
    if include is None:
      include = QByteArray()
    address = self.uglySide.call(
        'ritual_ZNK10QByteArray17toPercentEncodingERKS_S1_c',
        self._valueOf(exclude), self._valueOf(include),
        percent,
    )
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(char)
  def percentDecoded(
      self,
      percent: Union[str, int, bytes] = '%',
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::percentDecoded(char percent) const'.

    Written by hand on 2026-12-14 (the ledger's P49): 'percent' may be left
    out, as Qt lets it; 'percentDecoded()' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#percentDecoded

    Parameters
    ----------

    percent : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then '%'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::percentDecoded(char percent) const
    percent = char.byteOf('percent', percent)
    address = self.uglySide.call(
        'ritual_ZNKR10QByteArray14percentDecodedEc',
        percent,
    )
    return QByteArray._cuteOwning(address)

  def begin(self) -> bytes:
    """
    Calls Qt's 'const_iterator QByteArray::begin() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    bytes begin, and Python reads every byte of the array from there,
    zero bytes too, as many as 'size()' says, as 'bytes(array)' does. It
    gave text, read to the first zero byte and as UTF-8, which cut
    'QByteArray(b"a\\0b")' short and refused bytes that are no text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#begin

    Returns
    -------

    bytes
      The bytes of the array; b'' of an array that holds none, a null
      one too, for which Qt gives no address.
    """
    #  const_iterator QByteArray::begin() const
    chars = self.uglySide.call('ritual_ZNK10QByteArray5beginEv')
    if not chars:
      return b''
    #  Not 'ctypes.string_at', which takes the size as a C 'int'; see
    #  '__bytes__'.
    return (ctypes.c_char * self.size()).from_address(chars).raw

  def cbegin(self) -> bytes:
    """
    Calls Qt's 'const_iterator QByteArray::cbegin() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    bytes begin, and Python reads every byte of the array from there,
    zero bytes too, as many as 'size()' says, as 'bytes(array)' does. It
    gave text, read to the first zero byte and as UTF-8, which cut
    'QByteArray(b"a\\0b")' short and refused bytes that are no text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#cbegin

    Returns
    -------

    bytes
      The bytes of the array; b'' of an array that holds none, a null
      one too, for which Qt gives no address.
    """
    #  const_iterator QByteArray::cbegin() const
    chars = self.uglySide.call('ritual_ZNK10QByteArray6cbeginEv')
    if not chars:
      return b''
    #  Not 'ctypes.string_at', which takes the size as a C 'int'; see
    #  '__bytes__'.
    return (ctypes.c_char * self.size()).from_address(chars).raw

  def constBegin(self) -> bytes:
    """
    Calls Qt's 'const_iterator QByteArray::constBegin() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    bytes begin, and Python reads every byte of the array from there,
    zero bytes too, as many as 'size()' says, as 'bytes(array)' does. It
    gave text, read to the first zero byte and as UTF-8, which cut
    'QByteArray(b"a\\0b")' short and refused bytes that are no text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#constBegin

    Returns
    -------

    bytes
      The bytes of the array; b'' of an array that holds none, a null
      one too, for which Qt gives no address.
    """
    #  const_iterator QByteArray::constBegin() const
    chars = self.uglySide.call('ritual_ZNK10QByteArray10constBeginEv')
    if not chars:
      return b''
    #  Not 'ctypes.string_at', which takes the size as a C 'int'; see
    #  '__bytes__'.
    return (ctypes.c_char * self.size()).from_address(chars).raw

  def end(self) -> bytes:
    """
    Calls Qt's 'const_iterator QByteArray::end() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    array ends, where none of its bytes is, so there are no bytes to
    give. It read on from there to the first zero byte, memory that is
    not the array's, and gave it as text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#end

    Returns
    -------

    bytes
      No bytes, b'', of every array.
    """
    #  const_iterator QByteArray::end() const
    self.uglySide.call('ritual_ZNK10QByteArray3endEv')
    return b''

  def cend(self) -> bytes:
    """
    Calls Qt's 'const_iterator QByteArray::cend() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    array ends, where none of its bytes is, so there are no bytes to
    give. It read on from there to the first zero byte, memory that is
    not the array's, and gave it as text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#cend

    Returns
    -------

    bytes
      No bytes, b'', of every array.
    """
    #  const_iterator QByteArray::cend() const
    self.uglySide.call('ritual_ZNK10QByteArray4cendEv')
    return b''

  def constEnd(self) -> bytes:
    """
    Calls Qt's 'const_iterator QByteArray::constEnd() const'.

    Written by hand on 2026-12-14 (the ledger's P49): Qt gives where the
    array ends, where none of its bytes is, so there are no bytes to
    give. It read on from there to the first zero byte, memory that is
    not the array's, and gave it as text.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#constEnd

    Returns
    -------

    bytes
      No bytes, b'', of every array.
    """
    #  const_iterator QByteArray::constEnd() const
    self.uglySide.call('ritual_ZNK10QByteArray8constEndEv')
    return b''

  def max_size(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::max_size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#max_size
    """
    #  qsizetype QByteArray::max_size() const
    return self.uglySide.call('ritual_ZNK10QByteArray8max_sizeEv')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#size
    """
    #  qsizetype QByteArray::size() const
    return self.uglySide.call('ritual_ZNK10QByteArray4sizeEv')

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QByteArray::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#length
    """
    #  qsizetype QByteArray::length() const
    return self.uglySide.call('ritual_ZNK10QByteArray6lengthEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QByteArray::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#isNull
    """
    #  bool QByteArray::isNull() const
    return self.uglySide.call('ritual_ZNK10QByteArray6isNullEv')

  def nullTerminated(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::nullTerminated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#nullTerminated

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::nullTerminated() const
    address = self.uglySide.call('ritual_ZNKR10QByteArray14nullTerminatedEv')
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  @overload(int, int)
  def setNum(self, n: int, base: int = 10) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::setNum(qlonglong a0, int base)'.
    Python's int has no size: the number goes to the form for a 'qlonglong',
    and one above 2 ** 63 - 1 to the form for a 'qulonglong'. Qt writes the
    same figures by its narrower forms. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#setNum

    Parameters
    ----------

    n : int
      Passed on as it is.

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.

    ValueError
      'base' is not from 2 to 36, which Qt asks for and does not look at.
    """
    #  QByteArray &QByteArray::setNum(qlonglong a0, int base)
    #  QByteArray &QByteArray::setNum(qulonglong a0, int base)
    self._baseOf(base, 'QByteArray::setNum')
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(n, {
        'qlonglong': 'ritual_ZN10QByteArray6setNumExi',
        'qulonglong': 'ritual_ZN10QByteArray6setNumEyi',
    })
    address = self.uglySide.call(ritual, n, base)
    return QByteArray._cuteAt(address)

  @overload(float)
  @overload(float, str)
  @overload(float, char, int)
  def setNum(
      self,
      n: float,
      format: Union[str, int, bytes] = 'g',
      precision: int = 6,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::setNum(double a0, char format, int
    precision)'. A float of Python is a 'double', of which Qt's form for a
    'float' keeps seven digits. Written by hand on 2026-12-16.

    Written by hand on 2026-12-14 (the ledger's P49): 'format' may be left
    out, as Qt lets it; 'setNum(2.5)' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#setNum

    Parameters
    ----------

    n : float
      Passed on as it is.

    format : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError. May be left out, as in Qt: it is then 'g'.
      A number is taken only with a precision after it: without one,
      'setNum(2.0, 16)' writes the whole number 2 in base 16, and C++ calls
      it ambiguous.

    precision : int
      Passed on as it is. May be left out, as in Qt: it is then 6.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    OverflowError
      'precision' is so near the largest int that Qt's count of the digits
      overflows.

    MemoryError
      The system has no room for so many digits: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::setNum(double a0, char format, int precision)
    self._digitsFor(precision, 'QByteArray::setNum')
    format = char.byteOf('format', format)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6setNumEdci',
        n, format, precision,
    )
    return QByteArray._cuteAt(address)

  @overload(bytes, int)
  @overload(THIS, int)
  @overload(str, int)
  @overload(NoneType, int)
  def setRawData(
      self,
      a: Union[bytes, QByteArray, str, None],
      n: int,
  ) -> Optional[QByteArray]:
    """
    Does what Qt's 'QByteArray &QByteArray::setRawData(const char *a,
    qsizetype n)' does, with a copy of the bytes: 'fromRawData' makes an
    array of the copy, and Qt's 'swap' puts it here in one call, so that this
    array never reads bytes of Python, not even where a signal's handler
    raises in the middle. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#setRawData

    Parameters
    ----------

    a : Union[bytes, QByteArray, str, None]
      Bytes, of any sort, or a text, for its bytes in UTF-8. The array holds
      a copy of the bytes they hold now: in C++ it reads them where they are,
      which Python cannot keep for it; see 'fromRawData'. None is no memory,
      and leaves the array null.

    n : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    ValueError
      'n' is below 0, or more than the bytes of 'a': Qt reads so many bytes
      there.

    MemoryError
      The system has no room for the copy: C++ would end the program.
    """
    #  QByteArray &QByteArray::setRawData(const char *a, qsizetype n)
    if n < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QByteArray::setRawData' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % n).split()))
    if isinstance(a, QByteArray):
      a = bytes(a)
    elif isinstance(a, str):
      a = self._bytesOf(a)
    self._memoryHolds((None, a), n, 1, 'QByteArray::setRawData', True)
    if a is not None and n:
      QByteArray.swap(self, QByteArray.fromRawData(a[:n]))
      return QByteArray._cuteAt(self._valueOf(self))
    address = self.uglySide.call(
        'ritual_ZN10QByteArray10setRawDataEPKcx', a, n,
    )
    return QByteArray._cuteAt(address)

  def __bytes__(self) -> bytes:
    """
    Gives every byte the array holds, zero bytes too, as Python's
    'bytes', as 'bytes(QByteArray(b"a\\0b"))' gives b'a\\0b': what C++
    reads through Qt's 'const char *QByteArray::operator const char *()
    const' and 'std::string_view QByteArray::operator basic_string_view()
    const', which it calls by itself wherever text of C or a
    std::string_view is taken. Written by hand on 2026-11-29, and on
    2026-12-07 on the ritual of the first operator: it gives where the
    bytes begin, as Qt's 'constData', and leaves the array as it is,
    where 'data' makes it a copy of its own when it shares its bytes.
    Python reads as many bytes as 'size' says, the std::string_view of
    the second operator, not up to the first zero byte, where text of C
    ends.

    Qt's own words:
    https://doc.qt.io/qt-6/qbytearray.html#operator-const-char-2a
    """
    size = self.size()
    if not size:
      return b''
    #  const char *QByteArray::operator const char *() const
    address = self.uglySide.call('ritual_ZNK10QByteArraycvPKcEv')
    #  Not 'ctypes.string_at', which takes the size as a C 'int' and cuts
    #  a size of 2 GiB and more without a word.
    return (ctypes.c_char * size).from_address(address).raw

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QByteArray:
    """
    Gives a new QByteArray made by Qt's copy constructor: a C++ QByteArray of
    its own, which Python owns, holding what this one holds.
    """
    return QByteArray(self)

  def __deepcopy__(self, memo: dict) -> QByteArray:
    """As '__copy__': C++ copies a QByteArray whole."""
    return QByteArray(self)

  def __iter__(self) -> Iterator[str]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them. The bytes are read
    at once, as the loop begins. Written by hand.
    """
    return iter(bytes(self).decode('latin-1'))

  def __reversed__(self) -> Iterator[str]:
    """
    Gives each element in turn, as 'at' gives it, from the last down to the
    first. Qt goes through them backwards by 'rbegin()' and 'rend()', and
    so does 'for byte in x.rbegin()'; this is Python's word for it.
    """
    return reversed(bytes(self).decode('latin-1'))

  @overload(int)
  def __getitem__(self, i: int) -> str:
    """
    Calls Qt's 'char QByteArray::operator[](qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own. A
      negative one is counted from the end, as in a list of Python.
    """
    #  char QByteArray::operator[](qsizetype i) const
    i = self._placeFromEnd(i, self.size())
    letter = self.uglySide.call('ritual_ZNK10QByteArrayixEx', i)
    return letter.decode('latin-1')

  @overload(slice)
  def __getitem__(self, index: slice) -> QByteArray:
    """
    Gives a piece, as 'data[1:3]': a new QByteArray, as 'sliced' does.
    By hand.
    """
    places = range(*index.indices(self.size()))
    if places.step == 1:
      return self.sliced(places.start, len(places))
    return QByteArray(bytes(self)[index])

  def __len__(self) -> int:
    """Gives how many bytes it holds, as 'size()'. Written by hand."""
    return self.size()

  @overload(char)
  @overload(THIS)
  @overload(QByteArrayView)
  def __add__(self, other: object) -> QByteArray:
    """
    Gives what Qt's 'QByteArray operator+(const QByteArray &a1, const
    QByteArray &a2)' gives, and its forms with text, a 'char' or a
    QByteArrayView on the right: Qt's own line, a copy of this array with
    '+=' of the other. Written by hand on 2026-12-15, on no ritual of its
    own: Qt's header hides these where QT_USE_QSTRINGBUILDER is set, as the
    ritual files are compiled.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator-2b

    Parameters
    ----------

    other : object
      A QByteArray, a QByteArrayView, Python's bytes, or text, taken as '+='
      takes it: one letter is one byte, as 'at' gives it, a number from 0 to
      255 one byte too, and longer text is its bytes in UTF-8.

    Returns
    -------

    QByteArray
      A new cute QByteArray. Python owns it, and neither side is changed.
    """
    made = QByteArray(self)
    made += other
    return made

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(str)
  @overload(QByteArrayView)
  def __radd__(self, other: object) -> QByteArray:
    """
    Gives what Qt's 'QByteArray operator+(const char *a1, const QByteArray
    &a2)' gives, and its forms with a letter or a QByteArrayView on the left,
    as 'b"ab" + array'; see '__add__'. A number on the left is refused, as
    Python's 'sum' of arrays begins with 0, which would be a byte of them.

    Parameters
    ----------

    other : object
      What stands on the left: a QByteArrayView, Python's bytes, or text.

    Returns
    -------

    QByteArray
      A new cute QByteArray. Python owns it, and neither side is changed.
    """
    made = QByteArray()
    made += other
    made += self
    return made

  @overload.fallback
  def __radd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(char)
  def __iadd__(self, c: Union[str, int, bytes]) -> QByteArray:
    """
    Calls Qt's 'QByteArray &QByteArray::operator+=(char c)'.

    Written by hand on 2026-12-14 (the ledger's P49): text of more than one
    letter is taken as well, as C++ takes it, by Qt's function of the same
    name taking 'const char *'; it was refused. A number is taken since
    2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator+=

    Parameters
    ----------

    c : Union[str, int, bytes]
      Text, or one 'char' as a number from 0 to 255 or as bytes of one. A
      'char' and a single letter are passed on as the one byte C has for
      them, by Qt's function taking a 'char'; other text as its bytes, by
      Qt's function of the same name taking 'const char *'.
    """
    #  QByteArray &QByteArray::operator+=(char c)
    if isinstance(c, str) and len(c) != 1:
      #  QByteArray &QByteArray::operator+=(const char *s)
      self.uglySide.call('ritual_ZN10QByteArraypLEPKc', self._bytesOf(c))
      return self
    self.uglySide.call('ritual_ZN10QByteArraypLEc', char.byteOf('c', c))
    return self

  @overload(NoneType)
  def __iadd__(self, s: Optional[str]) -> QByteArray:
    """
    Calls Qt's 'QByteArray &QByteArray::operator+=(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator+=

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QByteArray &QByteArray::operator+=(const char *s)
    self.uglySide.call('ritual_ZN10QByteArraypLEPKc', self._bytesOf(s))
    return self

  @overload(THIS)
  def __iadd__(self, a: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray &QByteArray::operator+=(const QByteArray &a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator+=

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QByteArray &QByteArray::operator+=(const QByteArray &a)
    self.uglySide.call('ritual_ZN10QByteArraypLERKS_', self._valueOf(a))
    return self

  @overload(QByteArrayView)
  def __iadd__(self, a: QByteArrayView) -> QByteArray:
    """
    Calls Qt's 'QByteArray &QByteArray::operator+=(QByteArrayView a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator+=

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  QByteArray &QByteArray::operator+=(QByteArrayView a)
    self.uglySide.call(
        'ritual_ZN10QByteArraypLE14QByteArrayView', self._valueOf(a),
    )
    return self

  @overload.fallback
  def __iadd__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator==(const QByteArray &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator==

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator==(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __eq__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator==(const
    QByteArray &lhs, const char *const &rhs)'. Written by hand on 2026-12-17:
    a str of one letter alone was taken, any other raised ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator==

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    other = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    # bool operator==(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __eq__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator==(const QByteArray &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator==

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator==(const QByteArray &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QByteArrayRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __eq__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator==(const QByteArray &lhs, const char16_t &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator==

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator==(const QByteArray &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QByteArrayRKDs',
        CuteMixin._valueOf(self), rhs,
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
  def __ne__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator!=(const QByteArray &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator!=

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator!=(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ne__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator!=(const
    QByteArray &lhs, const char *const &rhs)'. Written by hand on 2026-12-17:
    a str of one letter alone was taken, any other raised ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator!=

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    other = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    # bool operator!=(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __ne__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator!=(const QByteArray &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator!=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator!=(const QByteArray &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QByteArrayRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __ne__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator!=(const QByteArray &lhs, const char16_t &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator!=

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator!=(const QByteArray &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QByteArrayRKDs',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator<(const QByteArray &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator<(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __lt__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator<(const
    QByteArray &lhs, const char *const &rhs)'. Written by hand on 2026-12-17:
    a str of one letter alone was taken, any other raised ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    other = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    # bool operator<(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __lt__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator<(const QByteArray &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator<(const QByteArray &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QByteArrayRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __lt__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator<(const QByteArray &lhs, const char16_t &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator<(const QByteArray &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK10QByteArrayRKDs',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator>(const QByteArray &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator>(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __gt__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator>(const
    QByteArray &lhs, const char *const &rhs)'. Written by hand on 2026-12-17:
    a str of one letter alone was taken, any other raised ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    other = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    # bool operator>(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __gt__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator>(const QByteArray &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator>(const QByteArray &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QByteArrayRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __gt__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator>(const QByteArray &lhs, const char16_t &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator>(const QByteArray &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK10QByteArrayRKDs',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator<=(const QByteArray &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<=

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator<=(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __le__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator<=(const
    QByteArray &lhs, const char *const &rhs)'. Written by hand on 2026-12-17:
    a str of one letter alone was taken, any other raised ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<=

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    other = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    # bool operator<=(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __le__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator<=(const QByteArray &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator<=(const QByteArray &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QByteArrayRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __le__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator<=(const QByteArray &lhs, const char16_t &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator<=

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator<=(const QByteArray &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK10QByteArrayRKDs',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QByteArray) -> bool:
    """
    Calls Qt's 'bool operator>=(const QByteArray &lhs, const QByteArray
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>=

    Parameters
    ----------

    rhs : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool operator>=(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ge__(self, rhs: str) -> bool:
    """
    Compares the bytes with those of a text, as Qt's 'bool operator>=(const
    QByteArray &lhs, const char *const &rhs)'. Written by hand on 2026-12-17:
    a str of one letter alone was taken, any other raised ValueError.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>=

    Parameters
    ----------

    rhs : str
      Compared by its bytes in UTF-8, a zero among them too.
    """
    other = QByteArray(rhs.encode('utf-8', 'surrogatepass'))
    # bool operator>=(const QByteArray &lhs, const QByteArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QByteArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(other),
    )

  @overload(QChar)
  def __ge__(self, rhs: QChar) -> bool:
    """
    Calls Qt's 'bool operator>=(const QByteArray &lhs, const QChar &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>=

    Parameters
    ----------

    rhs : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool operator>=(const QByteArray &lhs, const QChar &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QByteArrayRK5QChar',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(int)
  def __ge__(self, rhs: int) -> bool:
    """
    Calls Qt's 'bool operator>=(const QByteArray &lhs, const char16_t &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#operator>=

    Parameters
    ----------

    rhs : int
      Passed on as it is.
    """
    #  bool operator>=(const QByteArray &lhs, const char16_t &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK10QByteArrayRKDs',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QByteArray::QByteArray()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#QByteArray
    """
    #  QByteArray::QByteArray()
    self._noteCreation(QByteArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArrayC1Ev',
    ))

  @overload(bytes)
  def __init__(self, a0: bytes) -> None:
    """
    Notes what was given, for Qt's 'QByteArray::QByteArray(const char *a0,
    qsizetype size)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#QByteArray

    Parameters
    ----------

    a0 : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  QByteArray::QByteArray(const char *a0, qsizetype size)
    self._noteCreation(QByteArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArrayC1EPKcx', a0, len(a0),
    ))

  @overload(int, char)
  def __init__(self, size: int, c: Union[str, int, bytes]) -> None:
    """
    Notes what was given, for Qt's 'QByteArray::QByteArray(qsizetype size,
    char c)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#QByteArray

    Parameters
    ----------

    size : int
      Passed on as it is.

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray::QByteArray(qsizetype size, char c)
    self._roomFor(size, 1, 'QByteArray::QByteArray')
    c = char.byteOf('c', c)
    self._noteCreation(QByteArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArrayC1Exc', size, c,
    ))

  @overload(int, Qt.Initialization)
  def __init__(self, size: int, a1: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's 'QByteArray::QByteArray(qsizetype size,
    Qt::Initialization a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#QByteArray

    Parameters
    ----------

    size : int
      Passed on as it is.

    a1 : Qt.Initialization
      Passed on as its number.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray::QByteArray(qsizetype size, Qt::Initialization a1)
    self._roomFor(size, 1, 'QByteArray::QByteArray')
    self._noteCreation(QByteArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArrayC1ExN2Qt14InitializationE',
        size, a1.value,
    ))

  @overload(QByteArrayView)
  def __init__(self, v: QByteArrayView) -> None:
    """
    Calls Qt's 'QByteArray::QByteArray(QByteArrayView v)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#QByteArray

    Parameters
    ----------

    v : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  QByteArray::QByteArray(QByteArrayView v)
    self._noteCreation(QByteArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArrayC1E14QByteArrayView',
        self._valueOf(v),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, a0: QByteArray) -> None:
    """
    Calls Qt's 'QByteArray::QByteArray(const QByteArray &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#QByteArray

    Parameters
    ----------

    a0 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QByteArray::QByteArray(const QByteArray &a0)
    self._noteCreation(QByteArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QByteArrayC1ERKS_', self._valueOf(a0),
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

  @overload(THIS)
  def swap(self, other: QByteArray) -> None:
    """
    Calls Qt's 'void QByteArray::swap(QByteArray &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#swap

    Parameters
    ----------

    other : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QByteArray::swap(QByteArray &other)
    self.uglySide.call(
        'ritual_ZN10QByteArray4swapERS_', self._valueOf(other),
    )

  @overload(int)
  def resize(self, size: int) -> None:
    """
    Calls Qt's 'void QByteArray::resize(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#resize

    Parameters
    ----------

    size : int
      Passed on as it is.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  void QByteArray::resize(qsizetype size)
    self._roomFor(size, 1, 'QByteArray::resize')
    self.uglySide.call('ritual_ZN10QByteArray6resizeEx', size)

  @overload(int, char)
  def resize(self, size: int, c: Union[str, int, bytes]) -> None:
    """
    Calls Qt's 'void QByteArray::resize(qsizetype size, char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#resize

    Parameters
    ----------

    size : int
      Passed on as it is.

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  void QByteArray::resize(qsizetype size, char c)
    self._roomFor(size, 1, 'QByteArray::resize')
    c = char.byteOf('c', c)
    self.uglySide.call(
        'ritual_ZN10QByteArray6resizeExc', size, c,
    )

  @overload(int)
  def resizeForOverwrite(self, size: int) -> None:
    """
    Calls Qt's 'void QByteArray::resizeForOverwrite(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#resizeForOverwrite

    Parameters
    ----------

    size : int
      Passed on as it is.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  void QByteArray::resizeForOverwrite(qsizetype size)
    self._roomFor(size, 1, 'QByteArray::resizeForOverwrite')
    self.uglySide.call('ritual_ZN10QByteArray18resizeForOverwriteEx', size)

  @overload(char)
  @overload(char, int)
  def fill(
      self,
      c: Union[str, int, bytes],
      size: int = -1,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::fill(char c, qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#fill

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::fill(char c, qsizetype size)
    self._roomFor(size, 1, 'QByteArray::fill')
    c = char.byteOf('c', c)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray4fillEcx', c, size,
    )
    return QByteArray._cuteAt(address)

  @overload(int)
  def reserve(self, size: int) -> None:
    """
    Calls Qt's 'void QByteArray::reserve(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#reserve

    Parameters
    ----------

    size : int
      Passed on as it is.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  void QByteArray::reserve(qsizetype size)
    self._roomFor(size, 1, 'QByteArray::reserve')
    self.uglySide.call('ritual_ZN10QByteArray7reserveEx', size)

  def squeeze(self) -> None:
    """
    Calls Qt's 'void QByteArray::squeeze()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#squeeze
    """
    #  void QByteArray::squeeze()
    self.uglySide.call('ritual_ZN10QByteArray7squeezeEv')

  def detach(self) -> None:
    """
    Calls Qt's 'void QByteArray::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#detach
    """
    #  void QByteArray::detach()
    self.uglySide.call('ritual_ZN10QByteArray6detachEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QByteArray::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#clear
    """
    #  void QByteArray::clear()
    self.uglySide.call('ritual_ZN10QByteArray5clearEv')

  @overload(int)
  def truncate(self, pos: int) -> None:
    """
    Calls Qt's 'void QByteArray::truncate(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#truncate

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  void QByteArray::truncate(qsizetype pos)
    self.uglySide.call('ritual_ZN10QByteArray8truncateEx', pos)

  @overload(int)
  def chop(self, n: int) -> None:
    """
    Calls Qt's 'void QByteArray::chop(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#chop

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QByteArray::chop(qsizetype n)
    self.uglySide.call('ritual_ZN10QByteArray4chopEx', n)

  @overload(int)
  def slice(self, pos: int) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::slice(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray &QByteArray::slice(qsizetype pos)
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZN10QByteArray5sliceEx', pos)
    return QByteArray._cuteAt(address)

  @overload(int, int)
  def slice(self, pos: int, n: int) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::slice(qsizetype pos, qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      The qbytearray has no such piece. Qt itself does not look.
    """
    #  QByteArray &QByteArray::slice(qsizetype pos, qsizetype n)
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call('ritual_ZN10QByteArray5sliceExx', pos, n)
    return QByteArray._cuteAt(address)

  @overload(char)
  def prepend(self, c: Union[str, int, bytes]) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::prepend(char c)'.

    Written by hand on 2026-12-14 (the ledger's P49): text of more than one
    letter is taken as well, as C++ takes it, by Qt's function of the same
    name taking 'const char *'; it was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#prepend

    Parameters
    ----------

    c : Union[str, int, bytes]
      Text, or one 'char' as a number from 0 to 255 or as bytes of one. A
      'char' and a single letter are passed on as the one byte C has for
      them, by Qt's function taking a 'char'; other text as its bytes, by
      Qt's function of the same name taking 'const char *'.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::prepend(char c)
    if isinstance(c, str) and len(c) != 1:
      #  QByteArray &QByteArray::prepend(const char *s)
      address = self.uglySide.call(
          'ritual_ZN10QByteArray7prependEPKc', self._bytesOf(c),
      )
      return QByteArray._cuteAt(address)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7prependEc', char.byteOf('c', c),
    )
    return QByteArray._cuteAt(address)

  @overload(int, char)
  def prepend(
      self,
      count: int,
      c: Union[str, int, bytes],
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::prepend(qsizetype count, char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#prepend

    Parameters
    ----------

    count : int
      Passed on as it is.

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::prepend(qsizetype count, char c)
    self._roomFor(count, 1, 'QByteArray::prepend')
    c = char.byteOf('c', c)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7prependExc', count, c,
    )
    return QByteArray._cuteAt(address)

  @overload(NoneType)
  def prepend(self, s: Optional[str]) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::prepend(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#prepend

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::prepend(const char *s)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7prependEPKc', self._bytesOf(s),
    )
    return QByteArray._cuteAt(address)

  @overload(bytes)
  def prepend(self, s: bytes) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::prepend(const char *s, qsizetype
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#prepend

    Parameters
    ----------

    s : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::prepend(const char *s, qsizetype len)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7prependEPKcx', s, len(s),
    )
    return QByteArray._cuteAt(address)

  @overload(THIS)
  def prepend(self, a: QByteArray) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::prepend(const QByteArray &a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#prepend

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::prepend(const QByteArray &a)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7prependERKS_', self._valueOf(a),
    )
    return QByteArray._cuteAt(address)

  @overload(QByteArrayView)
  def prepend(self, a: QByteArrayView) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::prepend(QByteArrayView a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#prepend

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::prepend(QByteArrayView a)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7prependE14QByteArrayView', self._valueOf(a),
    )
    return QByteArray._cuteAt(address)

  @overload(char)
  def append(self, c: Union[str, int, bytes]) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::append(char c)'.

    Written by hand on 2026-12-14 (the ledger's P49): text of more than one
    letter is taken as well, as C++ takes it, by Qt's function of the same
    name taking 'const char *'; it was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#append

    Parameters
    ----------

    c : Union[str, int, bytes]
      Text, or one 'char' as a number from 0 to 255 or as bytes of one. A
      'char' and a single letter are passed on as the one byte C has for
      them, by Qt's function taking a 'char'; other text as its bytes, by
      Qt's function of the same name taking 'const char *'.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::append(char c)
    if isinstance(c, str) and len(c) != 1:
      #  QByteArray &QByteArray::append(const char *s)
      address = self.uglySide.call(
          'ritual_ZN10QByteArray6appendEPKc', self._bytesOf(c),
      )
      return QByteArray._cuteAt(address)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6appendEc', char.byteOf('c', c),
    )
    return QByteArray._cuteAt(address)

  @overload(int, char)
  def append(
      self,
      count: int,
      c: Union[str, int, bytes],
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::append(qsizetype count, char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#append

    Parameters
    ----------

    count : int
      Passed on as it is.

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::append(qsizetype count, char c)
    self._roomFor(count, 1, 'QByteArray::append')
    c = char.byteOf('c', c)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6appendExc', count, c,
    )
    return QByteArray._cuteAt(address)

  @overload(NoneType)
  def append(self, s: Optional[str]) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::append(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#append

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::append(const char *s)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6appendEPKc', self._bytesOf(s),
    )
    return QByteArray._cuteAt(address)

  @overload(bytes)
  def append(self, s: bytes) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::append(const char *s, qsizetype
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#append

    Parameters
    ----------

    s : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::append(const char *s, qsizetype len)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6appendEPKcx', s, len(s),
    )
    return QByteArray._cuteAt(address)

  @overload(THIS)
  def append(self, a: QByteArray) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::append(const QByteArray &a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#append

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::append(const QByteArray &a)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6appendERKS_', self._valueOf(a),
    )
    return QByteArray._cuteAt(address)

  @overload(QByteArrayView)
  def append(self, a: QByteArrayView) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::append(QByteArrayView a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#append

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::append(QByteArrayView a)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6appendE14QByteArrayView', self._valueOf(a),
    )
    return QByteArray._cuteAt(address)

  @overload(QByteArrayView)
  def assign(self, v: QByteArrayView) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::assign(QByteArrayView v)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#assign

    Parameters
    ----------

    v : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::assign(QByteArrayView v)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6assignE14QByteArrayView', self._valueOf(v),
    )
    return QByteArray._cuteAt(address)

  @overload(int, char)
  def assign(
      self,
      n: int,
      c: Union[str, int, bytes],
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::assign(qsizetype n, char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#assign

    Parameters
    ----------

    n : int
      Passed on as it is.

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::assign(qsizetype n, char c)
    self._roomFor(n, 1, 'QByteArray::assign')
    c = char.byteOf('c', c)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6assignExc', n, c,
    )
    return QByteArray._cuteAt(address)

  @overload(int, QByteArrayView)
  def insert(self, i: int, data: QByteArrayView) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::insert(qsizetype i, QByteArrayView
    data)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::insert(qsizetype i, QByteArrayView data)
    self._roomFor(i, 1, 'QByteArray::insert')
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6insertEx14QByteArrayView',
        i, self._valueOf(data),
    )
    return QByteArray._cuteAt(address)

  @overload(int, NoneType)
  def insert(self, i: int, s: Optional[str]) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::insert(qsizetype i, const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::insert(qsizetype i, const char *s)
    self._roomFor(i, 1, 'QByteArray::insert')
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6insertExPKc', i, self._bytesOf(s),
    )
    return QByteArray._cuteAt(address)

  @overload(int, char)
  def insert(
      self,
      i: int,
      c: Union[str, int, bytes],
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::insert(qsizetype i, char c)'. Written
    by hand on 2026-12-22: a letter past the first 128 went in as its two
    bytes in UTF-8, where 'append' puts in the one of Latin-1.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    c : Union[str, int, bytes]
      Text, or one 'char' as a number from 0 to 255 or as bytes of one. A
      'char' and a single letter are passed on as the one byte C has for
      them, by Qt's function taking a 'char'; other text as its bytes, by
      Qt's function of the same name taking 'const char *'.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::insert(qsizetype i, char c)
    self._roomFor(i, 1, 'QByteArray::insert')
    if isinstance(c, str) and len(c) != 1:
      #  QByteArray &QByteArray::insert(qsizetype i, const char *s)
      address = self.uglySide.call(
          'ritual_ZN10QByteArray6insertExPKc', i, self._bytesOf(c),
      )
      return QByteArray._cuteAt(address)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6insertExc', i, char.byteOf('c', c),
    )
    return QByteArray._cuteAt(address)

  @overload(int, THIS)
  def insert(self, i: int, data: QByteArray) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::insert(qsizetype i, const QByteArray
    &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::insert(qsizetype i, const QByteArray &data)
    self._roomFor(i, 1, 'QByteArray::insert')
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6insertExRKS_', i, self._valueOf(data),
    )
    return QByteArray._cuteAt(address)

  @overload(int, int, char)
  def insert(
      self,
      i: int,
      count: int,
      c: Union[str, int, bytes],
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::insert(qsizetype i, qsizetype count,
    char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    count : int
      Passed on as it is.

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::insert(qsizetype i, qsizetype count, char c)
    self._roomFor(i + count, 1, 'QByteArray::insert')
    c = char.byteOf('c', c)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6insertExxc', i, count, c,
    )
    return QByteArray._cuteAt(address)

  @overload(int, bytes)
  def insert(self, i: int, s: bytes) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::insert(qsizetype i, const char *s,
    qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    s : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QByteArray &QByteArray::insert(qsizetype i, const char *s, qsizetype
    #      len)
    self._roomFor(i, 1, 'QByteArray::insert')
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6insertExPKcx', i, s, len(s),
    )
    return QByteArray._cuteAt(address)

  @overload(int, int)
  def remove(self, index: int, len: int) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::remove(qsizetype index, qsizetype
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#remove

    Parameters
    ----------

    index : int
      Passed on as it is.

    len : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::remove(qsizetype index, qsizetype len)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray6removeExx', index, len,
    )
    return QByteArray._cuteAt(address)

  @overload(int)
  def removeAt(self, pos: int) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::removeAt(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#removeAt

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::removeAt(qsizetype pos)
    address = self.uglySide.call('ritual_ZN10QByteArray8removeAtEx', pos)
    return QByteArray._cuteAt(address)

  def removeFirst(self) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::removeFirst()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#removeFirst

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::removeFirst()
    address = self.uglySide.call('ritual_ZN10QByteArray11removeFirstEv')
    return QByteArray._cuteAt(address)

  def removeLast(self) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::removeLast()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#removeLast

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::removeLast()
    address = self.uglySide.call('ritual_ZN10QByteArray10removeLastEv')
    return QByteArray._cuteAt(address)

  @overload(int, int, str, int)
  @overload(int, int, NoneType, int)
  def replace(
      self,
      index: int,
      len: int,
      s: Optional[str],
      alen: int,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::replace(qsizetype index, qsizetype
    len, const char *s, qsizetype alen)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#replace

    Parameters
    ----------

    index : int
      Passed on as it is.

    len : int
      Passed on as it is.

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    alen : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    ValueError
      'alen' is below 0, or more than the bytes of 's', or 's' is None with
      'alen' above 0: Qt reads so many bytes there.
    """
    #  QByteArray &QByteArray::replace(qsizetype index, qsizetype len, const
    #      char *s, qsizetype alen)
    if alen < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QByteArray::replace' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % alen).split()))
    self._memoryHolds(
        (None, self._bytesOf(s)), alen, 1, 'QByteArray::replace')
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7replaceExxPKcx',
        index, len, self._bytesOf(s), alen,
    )
    return QByteArray._cuteAt(address)

  @overload(int, int, QByteArrayView)
  def replace(
      self,
      index: int,
      len: int,
      s: QByteArrayView,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::replace(qsizetype index, qsizetype
    len, QByteArrayView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#replace

    Parameters
    ----------

    index : int
      Passed on as it is.

    len : int
      Passed on as it is.

    s : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::replace(qsizetype index, qsizetype len,
    #      QByteArrayView s)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7replaceExx14QByteArrayView',
        index, len, self._valueOf(s),
    )
    return QByteArray._cuteAt(address)

  @overload(char, QByteArrayView)
  def replace(
      self,
      before: Union[str, int, bytes],
      after: QByteArrayView,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::replace(char before, QByteArrayView
    after)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#replace

    Parameters
    ----------

    before : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    after : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::replace(char before, QByteArrayView after)
    before = char.byteOf('before', before)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7replaceEc14QByteArrayView',
        before, self._valueOf(after),
    )
    return QByteArray._cuteAt(address)

  @overload(str, int, str, int)
  @overload(str, int, NoneType, int)
  @overload(NoneType, int, str, int)
  @overload(NoneType, int, NoneType, int)
  def replace(
      self,
      before: Optional[str],
      bsize: int,
      after: Optional[str],
      asize: int,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::replace(const char *before, qsizetype
    bsize, const char *after, qsizetype asize)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#replace

    Parameters
    ----------

    before : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    bsize : int
      Passed on as it is.

    after : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    asize : int
      Passed on as it is.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    ValueError
      'bsize' or 'asize' is below 0, or more than the bytes of its text, or a
      text is None with its size above 0: Qt reads so many bytes there.
    """
    #  QByteArray &QByteArray::replace(const char *before, qsizetype bsize,
    #      const char *after, qsizetype asize)
    if min(bsize, asize) < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QByteArray::replace' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % min(bsize, asize)).split()))
    self._memoryHolds(
        (None, self._bytesOf(before)), bsize, 1, 'QByteArray::replace')
    self._memoryHolds(
        (None, self._bytesOf(after)), asize, 1, 'QByteArray::replace')
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7replaceEPKcxS1_x',
        self._bytesOf(before), bsize, self._bytesOf(after), asize,
    )
    return QByteArray._cuteAt(address)

  @overload(QByteArrayView, QByteArrayView)
  def replace(
      self,
      before: QByteArrayView,
      after: QByteArrayView,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::replace(QByteArrayView before,
    QByteArrayView after)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#replace

    Parameters
    ----------

    before : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    after : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::replace(QByteArrayView before, QByteArrayView
    #      after)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7replaceE14QByteArrayViewS0_',
        self._valueOf(before), self._valueOf(after),
    )
    return QByteArray._cuteAt(address)

  @overload(char, char)
  def replace(
      self,
      before: Union[str, int, bytes],
      after: Union[str, int, bytes],
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::replace(char before, char after)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#replace

    Parameters
    ----------

    before : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    after : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::replace(char before, char after)
    before = char.byteOf('before', before)
    after = char.byteOf('after', after)
    address = self.uglySide.call(
        'ritual_ZN10QByteArray7replaceEcc',
        before, after,
    )
    return QByteArray._cuteAt(address)

  @overload(char)
  def push_back(self, c: Union[str, int, bytes]) -> None:
    """
    Calls Qt's 'void QByteArray::push_back(char c)'.

    Written by hand on 2026-12-14 (the ledger's P49): text of more than one
    letter is taken as well, as C++ takes it, by Qt's function of the same
    name taking 'const char *'; it was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_back

    Parameters
    ----------

    c : Union[str, int, bytes]
      Text, or one 'char' as a number from 0 to 255 or as bytes of one. A
      'char' and a single letter are passed on as the one byte C has for
      them, by Qt's function taking a 'char'; other text as its bytes, by
      Qt's function of the same name taking 'const char *'.
    """
    #  void QByteArray::push_back(char c)
    if isinstance(c, str) and len(c) != 1:
      #  void QByteArray::push_back(const char *s)
      self.uglySide.call(
          'ritual_ZN10QByteArray9push_backEPKc', self._bytesOf(c),
      )
      return
    self.uglySide.call(
        'ritual_ZN10QByteArray9push_backEc', char.byteOf('c', c),
    )

  @overload(NoneType)
  def push_back(self, s: Optional[str]) -> None:
    """
    Calls Qt's 'void QByteArray::push_back(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_back

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QByteArray::push_back(const char *s)
    self.uglySide.call(
        'ritual_ZN10QByteArray9push_backEPKc', self._bytesOf(s),
    )

  @overload(THIS)
  def push_back(self, a: QByteArray) -> None:
    """
    Calls Qt's 'void QByteArray::push_back(const QByteArray &a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_back

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QByteArray::push_back(const QByteArray &a)
    self.uglySide.call(
        'ritual_ZN10QByteArray9push_backERKS_', self._valueOf(a),
    )

  @overload(QByteArrayView)
  def push_back(self, a: QByteArrayView) -> None:
    """
    Calls Qt's 'void QByteArray::push_back(QByteArrayView a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_back

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QByteArray::push_back(QByteArrayView a)
    self.uglySide.call(
        'ritual_ZN10QByteArray9push_backE14QByteArrayView', self._valueOf(a),
    )

  @overload(char)
  def push_front(self, c: Union[str, int, bytes]) -> None:
    """
    Calls Qt's 'void QByteArray::push_front(char c)'.

    Written by hand on 2026-12-14 (the ledger's P49): text of more than one
    letter is taken as well, as C++ takes it, by Qt's function of the same
    name taking 'const char *'; it was refused.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_front

    Parameters
    ----------

    c : Union[str, int, bytes]
      Text, or one 'char' as a number from 0 to 255 or as bytes of one. A
      'char' and a single letter are passed on as the one byte C has for
      them, by Qt's function taking a 'char'; other text as its bytes, by
      Qt's function of the same name taking 'const char *'.
    """
    #  void QByteArray::push_front(char c)
    if isinstance(c, str) and len(c) != 1:
      #  void QByteArray::push_front(const char *c)
      self.uglySide.call(
          'ritual_ZN10QByteArray10push_frontEPKc', self._bytesOf(c),
      )
      return
    self.uglySide.call(
        'ritual_ZN10QByteArray10push_frontEc', char.byteOf('c', c),
    )

  @overload(NoneType)
  def push_front(self, c: Optional[str]) -> None:
    """
    Calls Qt's 'void QByteArray::push_front(const char *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_front

    Parameters
    ----------

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QByteArray::push_front(const char *c)
    self.uglySide.call(
        'ritual_ZN10QByteArray10push_frontEPKc', self._bytesOf(c),
    )

  @overload(THIS)
  def push_front(self, a: QByteArray) -> None:
    """
    Calls Qt's 'void QByteArray::push_front(const QByteArray &a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_front

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QByteArray::push_front(const QByteArray &a)
    self.uglySide.call(
        'ritual_ZN10QByteArray10push_frontERKS_', self._valueOf(a),
    )

  @overload(QByteArrayView)
  def push_front(self, a: QByteArrayView) -> None:
    """
    Calls Qt's 'void QByteArray::push_front(QByteArrayView a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#push_front

    Parameters
    ----------

    a : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QByteArray::push_front(QByteArrayView a)
    self.uglySide.call(
        'ritual_ZN10QByteArray10push_frontE14QByteArrayView',
        self._valueOf(a),
    )

  def shrink_to_fit(self) -> None:
    """
    Calls Qt's 'void QByteArray::shrink_to_fit()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#shrink_to_fit
    """
    #  void QByteArray::shrink_to_fit()
    self.uglySide.call('ritual_ZN10QByteArray13shrink_to_fitEv')

  @overload(int)
  @overload(int, int)
  def erase(self, first: int, last: Optional[int] = None) -> int:
    """
    Does what Qt's 'iterator QByteArray::erase(const_iterator it)' and
    'iterator QByteArray::erase(const_iterator first, const_iterator last)'
    do, with places in the array for the iterators of C++, which are
    addresses inside of it: 'erase(0)' for 'erase(begin())', and
    'erase(1, 3)' for the bytes at 1 and 2. It calls Qt's 'remove', as Qt's
    own lines do. Written by hand on 2026-12-22: a text was taken here, whose
    address lies in no array.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#erase

    Parameters
    ----------

    first : int
      The place of the first byte to erase, 0 for the first of all.

    last : Optional[int]
      The place after the last byte to erase, at most 'size()'. May be left
      out: one byte is then erased.

    Returns
    -------

    int
      The place of the byte that came after what was erased, where C++ gives
      an iterator to it: 'size()' where nothing came after it.

    Raises
    ------

    IndexError
      The array has no such place, or 'last' is before 'first'.
    """
    size = self.size()
    if last is None:
      last = self._placeAt(first, size) + 1
    elif not 0 <= first <= last <= size:
      infoSpec = """This 'QByteArray' holds %d and has no piece from %d to
      %d."""
      info = infoSpec % (size, first, last)
      raise IndexError(' '.join(info.split()))
    QByteArray.remove(self, first, last - first)
    return first

  def nullTerminate(self) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QByteArray::nullTerminate()'.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#nullTerminate

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QByteArray::nullTerminate()
    address = self.uglySide.call('ritual_ZN10QByteArray13nullTerminateEv')
    return QByteArray._cuteAt(address)

  def crbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QByteArray::crbegin() const': an
    iterator standing at the last byte, going towards the first, which
    'for byte in x.crbegin()' walks. Written by hand: the iterator, C++'s
    'std::reverse_iterator<const char *>', is the cute
    QByteArray.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#crbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QByteArray::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QByteArray.
    """
    #  const_reverse_iterator QByteArray::crbegin() const
    address = self.uglySide.call('ritual_ZNK10QByteArray7crbeginEv')
    iterator = QByteArray.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QByteArray as long as it lives.
    iterator._standOn(self)
    return iterator

  def crend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QByteArray::crend() const': an
    iterator standing past the first byte, where an iterator going from
    the last byte to the first ends: nothing to walk, and what 'it ==
    x.crend()' compares with. Written by hand: the iterator, C++'s
    'std::reverse_iterator<const char *>', is the cute
    QByteArray.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#crend

    Returns
    -------

    const_reverse_iterator
      A new cute QByteArray::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QByteArray.
    """
    #  const_reverse_iterator QByteArray::crend() const
    address = self.uglySide.call('ritual_ZNK10QByteArray5crendEv')
    iterator = QByteArray.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QByteArray as long as it lives.
    iterator._standOn(self)
    return iterator

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    - Qt's 'const DataPointer &QByteArray::data_ptr() const': gives
      'QArrayDataPointer<char>', which has no cute class yet.
    - Qt's 'DataPointer &QByteArray::data_ptr()': gives
      'QArrayDataPointer<char>', which has no cute class yet.

    Edited by hand on 2026-12-12: why, and what would cover it. Both give
    a reference to the 'QByteArray::DataPointer' inside the QByteArray,
    Qt's QArrayDataPointer<char>, the specialization for 'char' of Qt's
    class template QArrayDataPointer (qarraydatapointer.h, a public
    header), of which no cute class exists yet. Qt's QBitArray::data_ptr
    gives the same specialization, and QString::data_ptr that for
    'char16_t'. What would cover it: a cute class template
    'QArrayDataPointer' in a class file of its own,
    'QtCore/_q_array_data_pointer.py', whose specializations
    'QArrayDataPointer[...]' are made as those of 'QList' are, for 'char'
    and 'char16_t', on rituals of its public members ('data', 'size',
    'd_ptr', 'isShared', 'isMutable', 'needsDetach', 'allocatedCapacity',
    'freeSpaceAtBegin', 'freeSpaceAtEnd', 'detach', ...) in a ritual file
    of its own, and its name in the package of QtCore. 'data_ptr' then
    gives one standing for the member inside this QByteArray, read in
    place as '_cuteInside' reads a member, for both forms.
    """
    raise NotImplementedError(
        "'QByteArray.data_ptr' has no cute function yet. Qt's "
        "'DataPointer &QByteArray::data_ptr()' and 'const DataPointer "
        "&QByteArray::data_ptr() const' give the QArrayDataPointer<char> "
        "inside the QByteArray, a specialization of Qt's class template "
        "QArrayDataPointer, of which no cute class exists yet: one in a "
        "class file of its own, with its specializations for char and "
        "char16_t, would cover it.")

  @staticmethod
  @overload(bytes)
  def fromStdString(s: bytes) -> QByteArray:
    """
    Calls Qt's 'QByteArray QByteArray::fromStdString(const std::string
    &s)': C++'s std::string holds bytes, and is 'bytes' in Python, as
    'fromStdString(b"abc")'. Written by hand: a ritual written by hand
    makes the C++ std::string of the bytes, the ritual of Qt's function
    reads it, and the std::string is removed again.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#fromStdString

    Parameters
    ----------

    s : bytes
      The bytes, every one of them, zero bytes too. What worktoy's
      'overload' casts to bytes is taken as that: a 'bytearray', and a
      'str' in UTF-8. Anything else is refused with 'DispatchException'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QByteArray::fromStdString(const std::string &s)
    string = Rituals.callFrom(
        'QtCore', 'ritual_cute_byte_array_std_string_make', s, len(s))
    try:
      address = Rituals.callFrom(
          'QtCore',
          'ritual_ZN10QByteArray13fromStdStringERKNSt7__cxx1112basic_'
          'stringIcSt11char_traitsIcESaIcEEE',
          string)
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_drop_QByteArray__std_string', string)
    return QByteArray._cuteOwning(address)

  def rbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QByteArray::rbegin() const': an
    iterator standing at the last byte, going towards the first, which
    'for byte in x.rbegin()' walks. Written by hand: the iterator, C++'s
    'std::reverse_iterator<const char *>', is the cute
    QByteArray.const_reverse_iterator. Qt's 'reverse_iterator
    QByteArray::rbegin()', its form for an array that may change, takes
    in Python what this one takes: Python has no const, and changes the
    bytes by the functions of the QByteArray.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#rbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QByteArray::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QByteArray.
    """
    #  const_reverse_iterator QByteArray::rbegin() const
    address = self.uglySide.call('ritual_ZNK10QByteArray6rbeginEv')
    iterator = QByteArray.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QByteArray as long as it lives.
    iterator._standOn(self)
    return iterator

  def removeIf(self, pred: Any) -> QByteArray:
    """
    Removes every byte a function of Python says yes to, as Qt's template
    'QByteArray &QByteArray::removeIf<Predicate>(Predicate pred)':
    'data.removeIf(lambda c: c == " ")'. Written by hand: a ritual written
    by hand runs Qt's public template 'erase_if', which removes as
    'removeIf' does, with a predicate of C++ that asks the function of
    Python.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#removeIf

    Parameters
    ----------

    pred : Any
      Any callable of Python. Qt calls it once for each byte, from the
      first to the last, with the byte as 'at' gives it, a str of the one
      letter C has that byte for, and removes the byte where what comes
      back is true, as 'bool' has it. Qt calls it only while this call
      runs, so nothing holds it afterwards.

    Returns
    -------

    QByteArray
      This cute QByteArray itself, as Qt gives back its own object.

    Raises
    ------

    TypeException
      'pred' is no callable. Nothing reaches C++ then.

    BaseException
      Whatever 'pred' raised, raised here once Qt is done: 'pred' is asked
      no more after it, and the array stays as it was, with every byte.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing this in.
    from collections.abc import Callable
    if not callable(pred):
      raise TypeException('pred', pred, Callable)
    raised = []

    def askPython(unit: bytes) -> int:
      """Asks 'pred' for Qt about the byte 'unit': 1 to remove it, 0 to
      keep it, -1 where 'pred' raised."""
      try:
        return 1 if pred(unit.decode('latin-1')) else 0
      except BaseException as exception:
        raised.append(exception)
        return -1

    #  The function of C Qt's predicate calls, held until the ritual has
    #  run: C++ has its address alone.
    call = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char)(askPython)
    #  qsizetype erase_if<Predicate>(QByteArray &ba, Predicate pred)
    self.uglySide.call(
        'ritual_cute_byte_array_remove_if',
        ctypes.cast(call, ctypes.c_void_p).value,
    )
    if raised:
      raise raised[0]
    return self

  def rend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QByteArray::rend() const': an
    iterator standing past the first byte, where an iterator going from
    the last byte to the first ends: nothing to walk, and what 'it ==
    x.rend()' compares with. Written by hand: the iterator, C++'s
    'std::reverse_iterator<const char *>', is the cute
    QByteArray.const_reverse_iterator. Qt's 'reverse_iterator
    QByteArray::rend()', its form for an array that may change, takes in
    Python what this one takes: Python has no const, and changes the
    bytes by the functions of the QByteArray.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#rend

    Returns
    -------

    const_reverse_iterator
      A new cute QByteArray::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QByteArray.
    """
    #  const_reverse_iterator QByteArray::rend() const
    address = self.uglySide.call('ritual_ZNK10QByteArray4rendEv')
    iterator = QByteArray.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QByteArray as long as it lives.
    iterator._standOn(self)
    return iterator

  def toStdString(self) -> bytes:
    """
    Calls Qt's 'std::string QByteArray::toStdString() const': C++'s
    std::string holds bytes, and is 'bytes' in Python. Written by hand:
    the ritual of Qt's function gives the C++ std::string, two rituals
    written by hand say where its bytes are and how many, Python copies
    them, and the std::string is removed again.

    Qt's own words: https://doc.qt.io/qt-6/qbytearray.html#toStdString

    Returns
    -------

    bytes
      Every byte the array holds, zero bytes too: a copy of Python's own.
    """
    #  std::string QByteArray::toStdString() const
    string = self.uglySide.call(
        'ritual_ZNK10QByteArray11toStdStringB5cxx11Ev')
    try:
      size = Rituals.callFrom(
          'QtCore', 'ritual_cute_byte_array_std_string_size', string)
      if not size:
        return b''
      data = Rituals.callFrom(
          'QtCore', 'ritual_cute_byte_array_std_string_data', string)
      #  Not 'ctypes.string_at', which takes the size as a C 'int' and
      #  cuts a size of 4 GiB and more without a word.
      return (ctypes.c_char * size).from_address(data).raw
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_drop_QByteArray__std_string', string)


#  Qt's 'QList<QByteArray>': the list of QByteArray, which
#  'QList[QByteArray]' gives. It is made here, so that there is one as soon
#  as there can be a QByteArray. Qt has a name of its own for it.
QByteArrayList = QList.createSpecialization(
    QByteArray, 'value',
    name='QByteArrayList',
    make='ritual_list_make_QByteArray',
    add='ritual_list_add_QByteArray',
    size='ritual_list_size_QByteArray',
    at='ritual_list_at_QByteArray',
    drop='ritual_list_drop_QByteArray',
)


#  Qt's 'QSet<QByteArray>': the set of QByteArray, which 'QSet[QByteArray]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QByteArray.
QSet.createSpecialization(
    QByteArray, 'value',
    make='ritual_qset_make_QByteArray',
    add='ritual_qset_add_QByteArray',
    size='ritual_qset_size_QByteArray',
    at='ritual_qset_at_QByteArray',
    drop='ritual_qset_drop_QByteArray',
)


#  Qt's 'QMultiHash<quint16, QByteArray>', which 'QMultiHash['quint16',
#  QByteArray]' gives. It is completed here, in the file of the class whose
#  rituals it has.
QMultiHash.createSpecialization(
    'quint16', QByteArray, 'value',
    make='ritual_map_make_QMultiHash_quint16_QByteArray',
    put='ritual_map_put_QMultiHash_quint16_QByteArray',
    size='ritual_map_size_QMultiHash_quint16_QByteArray',
    key='ritual_map_key_QMultiHash_quint16_QByteArray',
    value='ritual_map_value_QMultiHash_quint16_QByteArray',
    has='ritual_map_has_QMultiHash_quint16_QByteArray',
    get='ritual_map_get_QMultiHash_quint16_QByteArray',
    drop='ritual_map_drop_QMultiHash_quint16_QByteArray',
)


#  Qt's 'QHash<QByteArray, QByteArray>', which 'QHash[QByteArray,
#  QByteArray]' gives. It is completed here, in the file of the class whose
#  rituals it has.
QHash.createSpecialization(
    QByteArray, QByteArray, 'value',
    keyCrossing='value',
    make='ritual_map_make_QHash_QByteArray_QByteArray',
    put='ritual_map_put_QHash_QByteArray_QByteArray',
    size='ritual_map_size_QHash_QByteArray_QByteArray',
    key='ritual_map_key_QHash_QByteArray_QByteArray',
    value='ritual_map_value_QHash_QByteArray_QByteArray',
    has='ritual_map_has_QHash_QByteArray_QByteArray',
    get='ritual_map_get_QHash_QByteArray_QByteArray',
    drop='ritual_map_drop_QHash_QByteArray_QByteArray',
)


#  Qt's 'QMultiHash<QByteArray, QByteArray>', which 'QMultiHash[QByteArray,
#  QByteArray]' gives. It is completed here, in the file of the class whose
#  rituals it has.
QMultiHash.createSpecialization(
    QByteArray, QByteArray, 'value',
    keyCrossing='value',
    make='ritual_map_make_QMultiHash_QByteArray_QByteArray',
    put='ritual_map_put_QMultiHash_QByteArray_QByteArray',
    size='ritual_map_size_QMultiHash_QByteArray_QByteArray',
    key='ritual_map_key_QMultiHash_QByteArray_QByteArray',
    value='ritual_map_value_QMultiHash_QByteArray_QByteArray',
    has='ritual_map_has_QMultiHash_QByteArray_QByteArray',
    get='ritual_map_get_QMultiHash_QByteArray_QByteArray',
    drop='ritual_map_drop_QMultiHash_QByteArray_QByteArray',
)


#  Qt's 'QMultiMap<QByteArray, QByteArray>', which 'QMultiMap[QByteArray,
#  QByteArray]' gives. It is completed here, in the file of the class whose
#  rituals it has.
QMultiMap.createSpecialization(
    QByteArray, QByteArray, 'value',
    keyCrossing='value',
    make='ritual_map_make_QMultiMap_QByteArray_QByteArray',
    put='ritual_map_put_QMultiMap_QByteArray_QByteArray',
    size='ritual_map_size_QMultiMap_QByteArray_QByteArray',
    key='ritual_map_key_QMultiMap_QByteArray_QByteArray',
    value='ritual_map_value_QMultiMap_QByteArray_QByteArray',
    has='ritual_map_has_QMultiMap_QByteArray_QByteArray',
    get='ritual_map_get_QMultiMap_QByteArray_QByteArray',
    drop='ritual_map_drop_QMultiMap_QByteArray_QByteArray',
)


#  Qt's 'QMap<int, QByteArray>', which 'QMap[int, QByteArray]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QMap.createSpecialization(
    int, QByteArray, 'value',
    make='ritual_map_make_QMap_int_QByteArray',
    put='ritual_map_put_QMap_int_QByteArray',
    size='ritual_map_size_QMap_int_QByteArray',
    key='ritual_map_key_QMap_int_QByteArray',
    value='ritual_map_value_QMap_int_QByteArray',
    has='ritual_map_has_QMap_int_QByteArray',
    get='ritual_map_get_QMap_int_QByteArray',
    drop='ritual_map_drop_QMap_int_QByteArray',
)


#  Qt's 'QHash<int, QByteArray>', which 'QHash[int, QByteArray]' gives. It is
#  completed here, in the file of the class whose rituals it has. Qt has a
#  name of its own for it.
QIntHash = QHash.createSpecialization(
    int, QByteArray, 'value',
    name='QIntHash',
    make='ritual_map_make_QHash_int_QByteArray',
    put='ritual_map_put_QHash_int_QByteArray',
    size='ritual_map_size_QHash_int_QByteArray',
    key='ritual_map_key_QHash_int_QByteArray',
    value='ritual_map_value_QHash_int_QByteArray',
    has='ritual_map_has_QHash_int_QByteArray',
    get='ritual_map_get_QHash_int_QByteArray',
    drop='ritual_map_drop_QHash_int_QByteArray',
)


#  Qt's 'QMap<QByteArray, QByteArray>', which 'QMap[QByteArray, QByteArray]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QMap.createSpecialization(
    QByteArray, QByteArray, 'value',
    keyCrossing='value',
    make='ritual_map_make_QMap_QByteArray_QByteArray',
    put='ritual_map_put_QMap_QByteArray_QByteArray',
    size='ritual_map_size_QMap_QByteArray_QByteArray',
    key='ritual_map_key_QMap_QByteArray_QByteArray',
    value='ritual_map_value_QMap_QByteArray_QByteArray',
    has='ritual_map_has_QMap_QByteArray_QByteArray',
    get='ritual_map_get_QMap_QByteArray_QByteArray',
    drop='ritual_map_drop_QMap_QByteArray_QByteArray',
)
