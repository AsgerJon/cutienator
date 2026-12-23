"""
QString binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost, save
#  '__reversed__', 'crbegin', 'crend', 'rbegin', 'rend', written by hand on
#  2026-12-05 (the last four again on 2026-12-12, with
#  'const_reverse_iterator' and 'data_ptr', its docstring and message), and
#  '_findWholeArg', 'arg', '_findChar8', '_nextTokens', '_walkTokens',
#  'removeIf', 'tokenize', '_cutPrintf', '_printfKind', '_printfArgs',
#  'asprintf', '_stdTextEncoding', '_fromStdText', '_toStdText' (changed by
#  hand again on 2026-12-07), 'fromStdString', 'fromStdU16String',
#  'fromStdU32String', 'fromStdWString', 'toStdString', 'toStdU16String',
#  'toStdU32String', 'toStdWString', written by hand on 2026-12-06,
#  '__str__', written by hand on 2026-12-07, 'assign', its form taking an
#  iterable written by hand on 2026-12-08, '__copy__', '__deepcopy__',
#  written by hand on 2026-12-12, 'number', 'setNum', written by hand on
#  2026-12-14, these two and the forms of 'arg' for a number with a fraction
#  and for text on 2026-12-16, and '__add__', '__radd__', '__iadd__', written
#  by hand on 2026-12-15, and '__doc__', written by hand on 2026-12-16, and
#  '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__',
#  '_compareText', 'fromRawData', 'setRawData', 'setUnicode', 'insert',
#  'append', 'prepend', 'replace', written by hand on 2026-12-17, and 'at',
#  '__getitem__', '__len__', written by hand on 2026-12-17, and 'front',
#  'back', 'first', 'last', 'sliced', 'slice', 'chopped', '__getitem__',
#  written by hand on 2026-12-17, and 'leftJustified', 'rightJustified',
#  written by hand on 2026-12-17, and '__init__', 'resize',
#  'resizeForOverwrite', 'reserve', 'fill', 'insert', 'assign',
#  'leftJustified', 'rightJustified', 'repeated', 'number', 'setNum',
#  'replace', 'arg', written by hand on 2026-12-18, and 'toShort',
#  'toUShort', 'toInt', 'toUInt', 'toLong', 'toULong', 'toLongLong',
#  'toULongLong', written by hand on 2026-12-18, and 'fromUtf16', 'fromUcs4',
#  'setUtf16', written by hand on 2026-12-18, and 'number', 'setNum', 'arg',
#  'setRawData', 'erase', '__doc__', written by hand on 2026-12-22, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING
from worktoy.core.sentinels import ARGS, THIS

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT, char
from ..occult import Rituals
from . import Qt, QChar, QList, QStringList, QArrayData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterator, Never, Optional, Tuple, Union

  from . import QByteArray, QByteArrayView, QLatin1String, QRegularExpression
  from . import QRegularExpressionMatch
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QLatin1String = WAIT['QLatin1String']
  QRegularExpression = WAIT['QRegularExpression']
  QRegularExpressionMatch = WAIT['QRegularExpressionMatch']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QString(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QString: a plain Python object standing in front of
  one C++ QString.

  C++ hands a QString around as a copy, so every C++ QString behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QString that has a ritual and that Python can call
  so far, 132 names in all: 'swap', 'maxSize', 'size', 'count', 'length',
  'isEmpty', 'resize', 'resizeForOverwrite', 'fill', 'truncate', 'chop',
  'slice', 'capacity', 'reserve', 'squeeze', 'unicode', 'data', 'constData',
  'detach', 'isDetached', 'isSharedWith', 'clear', 'at', '__getitem__',
  'front', 'back', 'vasprintf', 'indexOf', 'lastIndexOf', 'contains',
  'section', 'left', 'right', 'mid', 'first', 'last', 'sliced', 'chopped',
  'startsWith', 'endsWith', 'isUpper', 'isLower', 'leftJustified',
  'rightJustified', 'toLower', 'toUpper', 'toCaseFolded', 'trimmed',
  'simplified', 'toHtmlEscaped', 'insert', 'append', 'prepend', 'assign',
  '__iadd__', 'remove', 'removeAt', 'removeFirst', 'removeLast', 'replace',
  'split', 'normalized', 'repeated', 'utf16', 'nullTerminated',
  'nullTerminate', 'toLatin1', 'toUtf8', 'toLocal8Bit', 'toUcs4',
  'fromLatin1', 'fromUtf8', 'fromLocal8Bit', 'fromUtf16', 'fromUcs4',
  'fromRawData', 'toWCharArray', 'fromWCharArray', 'setRawData',
  'setUnicode', 'setUtf16', 'compare', 'localeAwareCompare', 'toShort',
  'toUShort', 'toInt', 'toUInt', 'toLong', 'toULong', 'toLongLong',
  'toULongLong', 'toFloat', 'toDouble', 'setNum', 'number', 'begin',
  'cbegin', 'constBegin', 'end', 'cend', 'constEnd', 'push_back',
  'push_front', 'shrink_to_fit', 'erase', 'max_size', 'isNull',
  'isRightToLeft', 'isValidUtf16', 'arg', 'removeIf', 'tokenize', 'asprintf',
  'fromStdString', 'fromStdU16String', 'fromStdU32String', 'fromStdWString',
  'toStdString', 'toStdU16String', 'toStdU32String', 'toStdWString',
  '__str__', 'rbegin', 'rend', 'crbegin', 'crend', '__eq__', '__ne__',
  '__lt__', '__gt__', '__le__', '__ge__'. It can be made from Python, in 7
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QString::QString(QChar c)': takes in Python what
    'QString::QString(const QChar *unicode, qsizetype size)' takes.
  - Qt's 'QString::QString(const QString &a0)': takes in Python what
    'QString::QString(QStringView sv)' takes.
  - Qt's 'QString::~QString()': the destructor: Python removes its C++
    QString by it, and has no other use for it.
  - Qt's 'QString &QString::operator=(QChar c)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QString &QString::operator=(const QString &a0)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QString &QString::operator=(QLatin1StringView latin1)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QString::QString(QString &&other)': takes a type Python has no way
    to hand over yet.
  - Qt's 'QString &QString::operator=(QString &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'const QChar *QString::data() const': takes in Python what 'QChar
    *QString::data()' takes.
  - Qt's 'QChar &QString::operator[](qsizetype i)': takes in Python what
    'const QChar QString::operator[](qsizetype i) const' takes.
  - Qt's 'QChar &QString::front()': takes in Python what 'QChar
    QString::front() const' takes.
  - Qt's 'QChar &QString::back()': takes in Python what 'QChar
    QString::back() const' takes.
  - Qt's 'qsizetype QString::indexOf(QStringView s, qsizetype from,
    Qt::CaseSensitivity cs) const': takes in Python what 'qsizetype
    QString::indexOf(const QString &s, qsizetype from, Qt::CaseSensitivity
    cs) const' takes.
  - Qt's 'qsizetype QString::lastIndexOf(QStringView s, Qt::CaseSensitivity
    cs) const': takes in Python what 'qsizetype QString::lastIndexOf(const
    QString &s, Qt::CaseSensitivity cs) const' takes.
  - Qt's 'qsizetype QString::lastIndexOf(QStringView s, qsizetype from,
    Qt::CaseSensitivity cs) const': takes in Python what 'qsizetype
    QString::lastIndexOf(const QString &s, qsizetype from,
    Qt::CaseSensitivity cs) const' takes.
  - Qt's 'bool QString::contains(QStringView s, Qt::CaseSensitivity cs)
    const': takes in Python what 'bool QString::contains(const QString &s,
    Qt::CaseSensitivity cs) const' takes.
  - Qt's 'qsizetype QString::count(QStringView s, Qt::CaseSensitivity cs)
    const': takes in Python what 'qsizetype QString::count(const QString &s,
    Qt::CaseSensitivity cs) const' takes.
  - Qt's 'bool QString::startsWith(QStringView s, Qt::CaseSensitivity cs)
    const': takes in Python what 'bool QString::startsWith(const QString &s,
    Qt::CaseSensitivity cs) const' takes.
  - Qt's 'bool QString::endsWith(QStringView s, Qt::CaseSensitivity cs)
    const': takes in Python what 'bool QString::endsWith(const QString &s,
    Qt::CaseSensitivity cs) const' takes.
  - Qt's 'QString &QString::insert(qsizetype i, QStringView v)': takes in
    Python what 'QString &QString::insert(qsizetype i, const QString &s)'
    takes.
  - Qt's 'QString &QString::insert(qsizetype i, QUtf8StringView s)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QString &QString::append(QStringView v)': takes in Python what
    'QString &QString::append(const QString &s)' takes.
  - Qt's 'QString &QString::append(QUtf8StringView s)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QString &QString::prepend(QStringView v)': takes in Python what
    'QString &QString::prepend(const QString &s)' takes.
  - Qt's 'QString &QString::prepend(QUtf8StringView s)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QString &QString::operator+=(QStringView v)': takes in Python what
    'QString &QString::operator+=(const QString &s)' takes.
  - Qt's 'QString &QString::operator+=(QUtf8StringView s)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QString QString::fromUtf16(const ushort *str, qsizetype size)':
    takes in Python what 'QString QString::fromUtf16(const char16_t *a0,
    qsizetype size)' takes.
  - Qt's 'QString QString::fromUcs4(const uint *str, qsizetype size)': takes
    in Python what 'QString QString::fromUcs4(const char32_t *a0, qsizetype
    size)' takes.
  - Qt's 'int QString::compare(QStringView s, Qt::CaseSensitivity cs) const':
    takes in Python what 'int QString::compare(const QString &s,
    Qt::CaseSensitivity cs) const' takes.
  - Qt's 'int QString::compare(const QString &s1, QStringView s2,
    Qt::CaseSensitivity cs)': takes in Python what 'int
    QString::compare(const QString &s1, const QString &s2,
    Qt::CaseSensitivity cs)' takes.
  - Qt's 'int QString::compare(QStringView s1, const QString &s2,
    Qt::CaseSensitivity cs)': takes in Python what 'int
    QString::compare(const QString &s1, const QString &s2,
    Qt::CaseSensitivity cs)' takes.
  - Qt's 'int QString::localeAwareCompare(QStringView s) const': takes in
    Python what 'int QString::localeAwareCompare(const QString &s) const'
    takes.
  - Qt's 'int QString::localeAwareCompare(QStringView s1, QStringView s2)':
    takes in Python what 'int QString::localeAwareCompare(const QString &s1,
    const QString &s2)' takes.
  - Qt's 'QString &QString::setNum(short a0, int base)': takes in Python what
    'QString &QString::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QString &QString::setNum(ushort a0, int base)': takes in Python
    what 'QString &QString::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QString &QString::setNum(int a0, int base)': takes in Python what
    'QString &QString::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QString &QString::setNum(uint a0, int base)': takes in Python what
    'QString &QString::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QString &QString::setNum(long a0, int base)': takes in Python what
    'QString &QString::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QString &QString::setNum(ulong a0, int base)': takes in Python what
    'QString &QString::setNum(qlonglong a0, int base)' takes.
  - Qt's 'QString &QString::setNum(float a0, char format, int precision)':
    takes in Python what 'QString &QString::setNum(double a0, char format,
    int precision)' takes.
  - Qt's 'QString QString::number(int a0, int base)': takes in Python what
    'QString QString::number(qlonglong a0, int base)' takes.
  - Qt's 'QString QString::number(uint a0, int base)': takes in Python what
    'QString QString::number(qlonglong a0, int base)' takes.
  - Qt's 'QString QString::number(long a0, int base)': takes in Python what
    'QString QString::number(qlonglong a0, int base)' takes.
  - Qt's 'QString QString::number(ulong a0, int base)': takes in Python what
    'QString QString::number(qlonglong a0, int base)' takes.
  - Qt's 'bool operator==(const QString &lhs, const std::nullptr_t &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator!=(const QString &lhs, const std::nullptr_t &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator<(const QString &lhs, const std::nullptr_t &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator>(const QString &lhs, const std::nullptr_t &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator<=(const QString &lhs, const std::nullptr_t &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator>=(const QString &lhs, const std::nullptr_t &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator==(const std::nullptr_t &lhs, const QString &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator!=(const std::nullptr_t &lhs, const QString &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator<(const std::nullptr_t &lhs, const QString &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator>(const std::nullptr_t &lhs, const QString &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator<=(const std::nullptr_t &lhs, const QString &rhs)': an
    operator Python has no name for.
  - Qt's 'bool operator>=(const std::nullptr_t &lhs, const QString &rhs)': an
    operator Python has no name for.
  - Qt's 'QString::QString(const char *ch)': takes in Python what
    'QString::QString(const QChar *unicode, qsizetype size)' takes.
  - Qt's 'QString &QString::operator=(const char *ch)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QString &QString::operator=(const QByteArray &a)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'const_iterator QString::begin() const': takes in Python what
    'iterator QString::begin()' takes.
  - Qt's 'const_iterator QString::end() const': takes in Python what
    'iterator QString::end()' takes.
  - Qt's 'reverse_iterator QString::rbegin()': takes in Python what
    'const_reverse_iterator QString::rbegin() const' takes.
  - Qt's 'reverse_iterator QString::rend()': takes in Python what
    'const_reverse_iterator QString::rend() const' takes.
  - Qt's 'QString::QString(DataPointer &&dd)': takes a type Python has no way
    to hand over yet.
  - Qt's 'DataPointer &QString::data_ptr()' and 'const DataPointer
    &QString::data_ptr() const': give the QArrayDataPointer<char16_t>
    inside the QString, a specialization of Qt's class template
    QArrayDataPointer, which has no cute class yet; see 'data_ptr' for what
    would cover it.

  What has no ritual
  ------------------

  31 of the 417 functions Qt declares: 14 a template; 17 not a gap.

  What to expect
  --------------

  - The C++ QString is created at the first use, not by 'QString(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QString back gives a copy the ritual made for Python,
    in a new cute QString.
  - Each name of Qt's QString that has no cute function yet, 'data_ptr',
    holds a function that raises 'NotImplementedError', and its docstring
    says why and what would cover it.
  - Qt's 'rbegin', 'rend', 'crbegin' and 'crend' are written by hand: each
    gives a cute 'QString.const_reverse_iterator', C++'s
    'std::reverse_iterator<const QChar *>', with C++'s operators on rituals
    written by hand: 'it[n]', 'it + n', 'it - other', 'it += 1' as C++'s
    '++it', the comparisons, and 'for letter in it'. It holds the text.
  - Qt's function taking any number of arguments, 'asprintf', is written
    by hand: the values come after the format, as in C, as
    'QString.asprintf(b"%d of %s", 3, b"four")', and each is checked
    against what its escape reads before Qt is called. Qt formats the
    format one escape at a time, and the text is the one C++ gives; where
    the format holds '%n', a tuple of the text and the numbers Qt writes.
  - Qt's functions taking or giving a text of C++'s standard library are
    written by hand: a std::string is bytes, as
    'QString.fromStdString(b"abc")', and a std::wstring, std::u16string
    or std::u32string is a str, as 'QString("abc").toStdU16String()'.
  - Qt's template taking a function, 'removeIf', is written by hand: any
    callable of Python is taken, as 'removeIf(lambda c: c.isDigit())'. Qt
    calls it with each element, a QChar, while the call runs; what it
    raises is raised by the call, and the text then stays as it was.
  - Qt's template taking any number of flags, 'tokenize', is written by
    hand: the needle is a str, a QChar, a QLatin1Char or a QLatin1String,
    and after it come at most one Qt.SplitBehavior and one
    Qt.CaseSensitivity, in either order, as 'tokenize(",",
    Qt.SplitBehavior.SkipEmptyParts)'. Qt's 'QStringTokenizer', which has
    no cute class, is an iterator of Python: it gives each token as a str,
    found when it is asked for, and holds a copy of the text.
  - Qt's template taking a pair of iterators, 'assign', is written by
    hand for iterators giving single bytes: the pair is one iterable of
    Python giving single bytes, as 'assign([104, 105])', which Qt reads as
    UTF-8.
  - Qt's template taking its type from an argument, 'arg' for a whole
    number, is written by hand: the type is that of the number given, a
    bool, an int for C++'s 'int', one of cutienator's sized numbers, as
    'arg(quint64(7))', or a member of an enum of Qt. Qt's other templates of
    'arg', for a number with a fraction, for text and for several texts, are
    written by hand too: 'arg(2.5, 0, 'f', 2)', 'arg('text')', 'arg('a',
    'b')'.
  - 'erase' takes places in the text for the iterators of C++, as 'erase(1,
    3)', written by hand; and 'setRawData' copies the letter, which Python
    removes by itself.
  - The letter a number with a fraction is written by, one 'char' of C++, is
    a letter, its number or its byte: 'number(2.5, 'f', 2)' and
    'number(2.5, 102, 2)'. Written by hand, by 'cutienator.cute.char'.
  - Qt's conversion operator 'operator std::u16string_view()', which C++
    calls by itself wherever a std::u16string_view is taken, is '__str__',
    written by hand: 'str(QString("abc"))' gives 'abc', every letter.
  - 'copy.copy' and 'copy.deepcopy' give a new QString of its own holding
    the same letters, written by hand; see '__copy__'.
  """

  #  The enums Qt writes inside QString, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class NormalizationForm(CuteNum):
    """
    The enum 'QString::NormalizationForm' of Qt, with the 4 names Qt gives in
    it.
    """

    NormalizationForm_D = Kee[int](0)
    NormalizationForm_C = Kee[int](1)
    NormalizationForm_KD = Kee[int](2)
    NormalizationForm_KC = Kee[int](3)

  class SectionFlag(CuteFlags):
    """
    The flags enum 'QString::SectionFlag' of Qt, with the 5 names Qt gives in
    it. Qt names the type of its combinations 'QString::SectionFlags'.
    """

    SectionDefault = 0x0
    SectionSkipEmpty = 0x1
    SectionIncludeLeadingSep = 0x2
    SectionIncludeTrailingSep = 0x4
    SectionCaseInsensitiveSeps = 0x8

  SectionFlags = SectionFlag

  class const_reverse_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QString::const_reverse_iterator, C++'s
    'std::reverse_iterator<const QChar *>': a plain Python object standing in
    front of one, which stands at a letter of a QString and goes from the
    last letter to the first. 'rbegin', 'crbegin', 'rend' and 'crend' give
    it. Written by hand on 2026-12-12, on rituals written by hand, each one
    operator C++ writes on such an iterator; no class run writes it.

    A C++ QString::const_reverse_iterator behind a cute one is Python's own,
    made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the QString that
    gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': the letter 'n' steps on, towards the first;
      'it[0]' is C++'s '*it', the letter it stands at. A QChar holding a
      copy of the letter, as 'QString.at' gives it.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or
      back; 'it += n' and 'it -= n' step this one, so C++'s '++it' is
      'it += 1' and '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it'
      stands, so 'x.crend() - x.crbegin()' is the size.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <=
      other' and 'it >= other', as C++ compares them: 'it < other' where
      'it' stands before 'other' on the way from the last letter to the
      first.
    - 'for letter in it': each letter from the one it stands at to the first,
      as C++'s 'for (; it != x.crend(); ++it)' reads them; the iterator
      itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QString gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the letters where the QString kept
      them when it was made: a change of the text that moves them, as one
      making it longer, leaves it reading memory that is gone, and no step
      past the letters of the text is checked. Walk it before changing the
      text.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QString::const_reverse_iterator'

    #  The ritual removing a C++ QString::const_reverse_iterator a ritual
    #  made for Python. Naming it makes Python own every one behind a cute
    #  one.
    __delete_ritual__ = (
        'ritual_drop_QString__QString_const_reverse_iterator')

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
    def __getitem__(self, n: int) -> QChar:
      """
      Calls C++'s 'reference reverse_iterator::operator[](difference_type n)
      const' of 'QString::const_reverse_iterator', by a ritual written by
      hand: the letter 'n' steps on from where the iterator stands, towards
      the first; 'it[0]' is the one it stands at, C++'s '*it'. As in C++, no
      step past the letters of the QString is checked.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QChar
        A new cute QChar around a copy of the letter. Python owns it.
      """
      #  reference reverse_iterator::operator[](difference_type n) const
      address = self.uglySide.call(
          'ritual_cute_string_reverse_iterator_at', n,
      )
      return QChar._cuteOwning(address)

    @overload(THIS)
    def __eq__(self, other: QString.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator==(const reverse_iterator &x, const
      reverse_iterator &y)', by a ritual written by hand: whether both
      stand at the same letter.

      Parameters
      ----------

      other : QString.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const reverse_iterator &x, const reverse_iterator
      #      &y)
      return self.uglySide.call(
          'ritual_cute_string_reverse_iterator_equal',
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
    def __ne__(self, other: QString.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator!=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s '!(x == y)': on the ritual of
      '__eq__'.

      Parameters
      ----------

      other : QString.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const reverse_iterator &x, const reverse_iterator
      #      &y), as !(x == y)
      return not self.uglySide.call(
          'ritual_cute_string_reverse_iterator_equal',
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
    def __lt__(self, other: QString.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator<(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands before 'other'
      on the way from the last letter to the first, which is C++'s 'x - y <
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
    def __gt__(self, other: QString.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator>(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands after 'other'
      on the way from the last letter to the first, which is C++'s 'x - y >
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
    def __le__(self, other: QString.const_reverse_iterator) -> bool:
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
    def __ge__(self, other: QString.const_reverse_iterator) -> bool:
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
    def __add__(self, n: int) -> QString.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator reverse_iterator::operator+(
      difference_type n) const', by a ritual written by hand: a new
      iterator 'n' steps on, towards the first letter, back with 'n' below
      0. It holds the QString this one holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QString.const_reverse_iterator
        A new cute QString::const_reverse_iterator around the one the ritual
        made. Python owns it.
      """
      #  reverse_iterator reverse_iterator::operator+(difference_type n)
      #      const
      address = self.uglySide.call(
          'ritual_cute_string_reverse_iterator_plus', n,
      )
      made = QString.const_reverse_iterator._cuteOwning(address)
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
    def __radd__(self, n: int) -> QString.const_reverse_iterator:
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
    def __sub__(self, other: QString.const_reverse_iterator) -> int:
      """
      Calls C++'s 'difference_type operator-(const reverse_iterator &x,
      const reverse_iterator &y)', by a ritual written by hand: how many
      steps 'other' takes to stand where this iterator stands, below 0
      where this one stands before it.

      Parameters
      ----------

      other : QString.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const reverse_iterator &x, const
      #      reverse_iterator &y)
      return self.uglySide.call(
          'ritual_cute_string_reverse_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QString.const_reverse_iterator:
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
    def __iadd__(self, n: int) -> QString.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator &reverse_iterator::operator+=(
      difference_type n)', by a ritual written by hand: this iterator
      steps 'n' on, towards the first letter, back with 'n' below 0; C++'s
      '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reverse_iterator &reverse_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_string_reverse_iterator_step', n,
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
    def __isub__(self, n: int) -> QString.const_reverse_iterator:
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
          'ritual_cute_string_reverse_iterator_step', -n,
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

    def __iter__(self) -> Iterator[QChar]:
      """
      Gives each letter from the one this iterator stands at to the first of
      the QString, as C++'s 'for (; it != x.crend(); ++it)' reads them, as
      'for letter in x.rbegin()'. Written by hand: '__sub__' counts the steps
      to 'crend()' of the QString the iterator holds, once, and '__getitem__'
      reads each; the iterator itself stays where it stands. As in C++,
      the QString must not change while the walk goes on.

      Returns
      -------

      Iterator[QChar]
        Each letter, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QString: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QString):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so
        where it ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QString').split()))
      count = owner.crend() - self

      def walk() -> Iterator[QChar]:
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
  def maxSize() -> int:
    """
    Calls Qt's 'qsizetype QString::maxSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#maxSize
    """
    #  qsizetype QString::maxSize()
    return Rituals.callFrom('QtCore', 'ritual_ZN7QString7maxSizeEv')

  @staticmethod
  @overload(str, int)
  @overload(str, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def vasprintf(format: Optional[str], ap: Optional[int]) -> str:
    """
    Calls Qt's 'QString QString::vasprintf(const char *format, __va_list_tag
    *ap)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#vasprintf

    Parameters
    ----------

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    ap : Optional[int]
      The address of a '__va_list_tag', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::vasprintf(const char *format, __va_list_tag *ap)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString9vasprintfEPKcP13__va_list_tag',
        CuteMixin._bytesOf(format), CuteMixin._anAddress(ap),
    )

  @staticmethod
  @overload(QByteArrayView)
  def fromLatin1(ba: QByteArrayView) -> str:
    """
    Calls Qt's 'QString QString::fromLatin1(QByteArrayView ba)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromLatin1

    Parameters
    ----------

    ba : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromLatin1(QByteArrayView ba)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString10fromLatin1E14QByteArrayView',
        CuteMixin._valueOf(ba),
    )

  @staticmethod
  @overload(bytes)
  def fromLatin1(str: bytes) -> str:
    """
    Calls Qt's 'QString QString::fromLatin1(const char *str, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromLatin1

    Parameters
    ----------

    str : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromLatin1(const char *str, qsizetype size)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString10fromLatin1EPKcx', str, len(str),
    )

  @staticmethod
  @overload(QByteArrayView)
  def fromUtf8(utf8: QByteArrayView) -> str:
    """
    Calls Qt's 'QString QString::fromUtf8(QByteArrayView utf8)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromUtf8

    Parameters
    ----------

    utf8 : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromUtf8(QByteArrayView utf8)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString8fromUtf8E14QByteArrayView',
        CuteMixin._valueOf(utf8),
    )

  @staticmethod
  @overload(bytes)
  def fromUtf8(utf8: bytes) -> str:
    """
    Calls Qt's 'QString QString::fromUtf8(const char *utf8, qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromUtf8

    Parameters
    ----------

    utf8 : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromUtf8(const char *utf8, qsizetype size)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString8fromUtf8EPKcx', utf8, len(utf8),
    )

  @staticmethod
  @overload(QByteArrayView)
  def fromLocal8Bit(ba: QByteArrayView) -> str:
    """
    Calls Qt's 'QString QString::fromLocal8Bit(QByteArrayView ba)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromLocal8Bit

    Parameters
    ----------

    ba : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromLocal8Bit(QByteArrayView ba)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString13fromLocal8BitE14QByteArrayView',
        CuteMixin._valueOf(ba),
    )

  @staticmethod
  @overload(bytes)
  def fromLocal8Bit(str: bytes) -> str:
    """
    Calls Qt's 'QString QString::fromLocal8Bit(const char *str, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromLocal8Bit

    Parameters
    ----------

    str : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromLocal8Bit(const char *str, qsizetype size)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString13fromLocal8BitEPKcx', str, len(str),
    )

  @staticmethod
  @overload(object)
  @overload(object, int)
  def fromUtf16(unicode: object, size: int = -1) -> str:
    """
    Calls Qt's 'QString QString::fromUtf16(const char16_t *a0, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromUtf16

    Parameters
    ----------

    unicode : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' letters
      of two bytes, or a zero where 'size' is below 0: Qt reads so many there
      without a look, and a smaller one is refused. Qt is handed where it
      begins. A list or tuple of numbers is made into numbers as C has them
      for the call. An int is taken as an address and passed on as it is, as
      in C++. None is taken as no text.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    ValueError
      The memory holds fewer letters than the size says, or, for a size below
      0, which has Qt read until a zero, no zero.
    """
    #  QString QString::fromUtf16(const char16_t *a0, qsizetype size)
    unicode = CuteMixin._memoryOf(unicode, ctypes.c_ushort, False)
    if size < 0:
      CuteMixin._zeroWithin(unicode, 2, 'QString::fromUtf16')
    CuteMixin._memoryHolds(unicode, size, 2, 'QString::fromUtf16', True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString9fromUtf16EPKDsx', unicode[0], size,
    )

  @staticmethod
  @overload(object)
  @overload(object, int)
  def fromUcs4(unicode: object, size: int = -1) -> str:
    """
    Calls Qt's 'QString QString::fromUcs4(const char32_t *a0, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromUcs4

    Parameters
    ----------

    unicode : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' letters
      of four bytes, or a zero where 'size' is below 0: Qt reads so many
      there without a look, and a smaller one is refused. Qt is handed where
      it begins. A list or tuple of numbers is made into numbers as C has
      them for the call. An int is taken as an address and passed on as it
      is, as in C++. None is taken as no text.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    ValueError
      The memory holds fewer letters than the size says, or, for a size below
      0, which has Qt read until a zero, no zero.
    """
    #  QString QString::fromUcs4(const char32_t *a0, qsizetype size)
    unicode = CuteMixin._memoryOf(unicode, ctypes.c_uint, False)
    if size < 0:
      CuteMixin._zeroWithin(unicode, 4, 'QString::fromUcs4')
    CuteMixin._memoryHolds(unicode, size, 4, 'QString::fromUcs4', True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString8fromUcs4EPKDix', unicode[0], size,
    )

  @staticmethod
  @overload(QChar, int)
  @overload(NoneType, int)
  def fromRawData(a0: Optional[QChar], size: int) -> str:
    """
    Calls Qt's 'QString QString::fromRawData(const QChar *a0, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromRawData

    Parameters
    ----------

    a0 : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromRawData(const QChar *a0, qsizetype size)
    from . import QChar as letters
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString11fromRawDataEPK5QCharx',
        letters._oneAt(a0, size), size,
    )

  @staticmethod
  @overload(object, int)
  def fromRawData(unicode: object, size: int) -> str:
    """
    Calls Qt's 'QString QString::fromRawData(const char16_t *unicode,
    qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromRawData

    Parameters
    ----------

    unicode : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' letters
      of two bytes: Qt reads so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is refused.

    size : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    ValueError
      The size is below 0, or the memory holds fewer letters than it says, or
      None is given with a size above 0.
    """
    #  QString QString::fromRawData(const char16_t *unicode, qsizetype size)
    unicode = CuteMixin._memoryOf(unicode, ctypes.c_ushort, False)
    if size < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QString::fromRawData' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % size).split()))
    CuteMixin._memoryHolds(unicode, size, 2, 'QString::fromRawData')
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString11fromRawDataEPKDsx', unicode[0], size,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  @overload(int, int)
  @overload(NoneType, int)
  def fromWCharArray(string: Optional[int], size: int = -1) -> str:
    """
    Calls Qt's 'QString QString::fromWCharArray(const wchar_t *string,
    qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromWCharArray

    Parameters
    ----------

    string : Optional[int]
      The address of a 'wchar_t', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::fromWCharArray(const wchar_t *string, qsizetype size)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString14fromWCharArrayEPKwx',
        CuteMixin._anAddress(string), size,
    )

  @staticmethod
  @overload(int)
  @overload(int, int)
  def number(n: int, base: int = 10) -> str:
    """
    Calls Qt's 'QString QString::number(qlonglong a0, int base)'. Python's
    int has no size: the number goes to the form for a 'qlonglong', and one
    above 2 ** 63 - 1 to the form for a 'qulonglong'. Qt writes the same
    figures by its narrower forms. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#number

    Parameters
    ----------

    n : int
      Passed on as it is.

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.

    ValueError
      'base' is not from 2 to 36, which Qt asks for and does not look at.
    """
    #  QString QString::number(qlonglong a0, int base)
    #  QString QString::number(qulonglong a0, int base)
    QString._baseOf(base, 'QString::number')
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(n, {
        'qlonglong': 'ritual_ZN7QString6numberExi',
        'qulonglong': 'ritual_ZN7QString6numberEyi',
    })
    return Rituals.callFrom('QtCore', ritual, n, base)

  @staticmethod
  @overload(float)
  @overload(float, str)
  @overload(float, char, int)
  def number(
      n: float,
      format: Union[str, int, bytes] = 'g',
      precision: int = 6,
  ) -> str:
    """
    Calls Qt's 'QString QString::number(double a0, char format, int
    precision)'.

    Written by hand on 2026-12-14 (the ledger's P49): 'format' may be left
    out, as Qt lets it; 'number(2.5)' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#number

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

    str
      The text Qt gave back.

    Raises
    ------

    OverflowError
      'precision' is so near the largest int that Qt's count of the digits
      overflows.

    MemoryError
      The system has no room for so many digits: C++ would end the
      program.
    """
    #  QString QString::number(double a0, char format, int precision)
    QString._digitsFor(precision, 'QString::number')
    format = char.byteOf('format', format)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString6numberEdci',
        n, format, precision,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QString'

  #  What C++ makes a QString of, unasked, where a QString is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QString is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QLatin1String', 'QByteArray',)

  #  Qt's '~QString()'. Naming it makes this a value class: Python owns every
  #  C++ QString behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QStringD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QString::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#size
    """
    #  qsizetype QString::size() const
    return self.uglySide.call('ritual_ZNK7QString4sizeEv')

  @overload()
  def count(self) -> int:
    """
    Calls Qt's 'qsizetype QString::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#count
    """
    #  qsizetype QString::count() const
    return self.uglySide.call('ritual_ZNK7QString5countEv')

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def count(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::count(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#count

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::count(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString5countE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def count(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::count(const QString &s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#count

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::count(const QString &s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QString5countERKS_N2Qt15CaseSensitivityE', s, cs.value,
    )

  @overload(QRegularExpression)
  def count(self, re: QRegularExpression) -> int:
    """
    Calls Qt's 'qsizetype QString::count(const QRegularExpression &re)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#count

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.
    """
    #  qsizetype QString::count(const QRegularExpression &re) const
    return self.uglySide.call(
        'ritual_ZNK7QString5countERK18QRegularExpression', self._valueOf(re),
    )

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QString::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#length
    """
    #  qsizetype QString::length() const
    return self.uglySide.call('ritual_ZNK7QString6lengthEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QString::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isEmpty
    """
    #  bool QString::isEmpty() const
    return self.uglySide.call('ritual_ZNK7QString7isEmptyEv')

  def capacity(self) -> int:
    """
    Calls Qt's 'qsizetype QString::capacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#capacity
    """
    #  qsizetype QString::capacity() const
    return self.uglySide.call('ritual_ZNK7QString8capacityEv')

  def unicode(self) -> Optional[QChar]:
    """
    Calls Qt's 'const QChar *QString::unicode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#unicode

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QChar *QString::unicode() const
    address = self.uglySide.call('ritual_ZNK7QString7unicodeEv')
    return QChar._cuteAt(address)

  def constData(self) -> Optional[QChar]:
    """
    Calls Qt's 'const QChar *QString::constData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#constData

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QChar *QString::constData() const
    address = self.uglySide.call('ritual_ZNK7QString9constDataEv')
    return QChar._cuteAt(address)

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QString::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isDetached
    """
    #  bool QString::isDetached() const
    return self.uglySide.call('ritual_ZNK7QString10isDetachedEv')

  @overload(str)
  def isSharedWith(self, other: str) -> bool:
    """
    Calls Qt's 'bool QString::isSharedWith(const QString &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isSharedWith

    Parameters
    ----------

    other : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QString::isSharedWith(const QString &other) const
    return self.uglySide.call('ritual_ZNK7QString12isSharedWithERKS_', other)

  @overload(int)
  def at(self, i: int) -> QChar:
    """
    Calls Qt's 'const QChar QString::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own.
    """
    #  const QChar QString::at(qsizetype i) const
    i = self._placeAt(i, self.size())
    address = self.uglySide.call('ritual_ZNK7QString2atEx', i)
    return QChar._cuteOwning(address)

  def front(self) -> QChar:
    """
    Calls Qt's 'QChar QString::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#front

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QChar QString::front() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK7QString5frontEv')
    return QChar._cuteOwning(address)

  def back(self) -> QChar:
    """
    Calls Qt's 'QChar QString::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#back

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is none, as the text is empty. Qt itself does not look.
    """
    #  QChar QString::back() const
    self._placeAt(0, self.size())
    address = self.uglySide.call('ritual_ZNK7QString4backEv')
    return QChar._cuteOwning(address)

  @overload(QChar)
  @overload(QChar, int)
  @overload(QChar, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      c: QChar,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::indexOf(QChar c, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#indexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::indexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString7indexOfE5QCharxN2Qt15CaseSensitivityE',
        self._valueOf(c), from_, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, int)
  @overload(QLatin1String, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      s: QLatin1String,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::indexOf(QLatin1StringView s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#indexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::indexOf(QLatin1StringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString7indexOfE13QLatin1StringxN2Qt15CaseSensitivityE',
        self._valueOf(s), from_, cs.value,
    )

  @overload(str)
  @overload(str, int)
  @overload(str, int, Qt.CaseSensitivity)
  def indexOf(
      self,
      s: str,
      from_: int = 0,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::indexOf(const QString &s, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#indexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::indexOf(const QString &s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString7indexOfERKS_xN2Qt15CaseSensitivityE',
        s, from_, cs.value,
    )

  @overload(QRegularExpression)
  @overload(QRegularExpression, int)
  @overload(QRegularExpression, int, QRegularExpressionMatch)
  @overload(QRegularExpression, int, NoneType)
  def indexOf(
      self,
      re: QRegularExpression,
      from_: int = 0,
      rmatch: Optional[QRegularExpressionMatch] = None,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::indexOf(const QRegularExpression &re,
    qsizetype from, QRegularExpressionMatch *rmatch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#indexOf

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    rmatch : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qsizetype QString::indexOf(const QRegularExpression &re, qsizetype
    #      from, QRegularExpressionMatch *rmatch) const
    return self.uglySide.call(
        'ritual_ZNK7QString7indexOfERK18QRegularExpressionxP23QRegularExpre'
        'ssionMatch',
        self._valueOf(re), from_, self._addressOf(rmatch),
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(QChar c, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::lastIndexOf(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(QChar, int)
  @overload(QChar, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      c: QChar,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(QChar c, qsizetype from,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::lastIndexOf(QChar c, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfE5QCharxN2Qt15CaseSensitivityE',
        self._valueOf(c), from_, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::lastIndexOf(QLatin1StringView s,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfE13QLatin1StringN2Qt15CaseSensitivi'
        'tyE',
        self._valueOf(s), cs.value,
    )

  @overload(QLatin1String, int)
  @overload(QLatin1String, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: QLatin1String,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(QLatin1StringView s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::lastIndexOf(QLatin1StringView s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfE13QLatin1StringxN2Qt15CaseSensitiv'
        'ityE',
        self._valueOf(s), from_, cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(const QString &s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::lastIndexOf(const QString &s, Qt::CaseSensitivity
    #      cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfERKS_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(str, int)
  @overload(str, int, Qt.CaseSensitivity)
  def lastIndexOf(
      self,
      s: str,
      from_: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(const QString &s, qsizetype
    from, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    from_ : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  qsizetype QString::lastIndexOf(const QString &s, qsizetype from,
    #      Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfERKS_xN2Qt15CaseSensitivityE',
        s, from_, cs.value,
    )

  @overload(QRegularExpression, int)
  @overload(QRegularExpression, int, QRegularExpressionMatch)
  @overload(QRegularExpression, int, NoneType)
  def lastIndexOf(
      self,
      re: QRegularExpression,
      from_: int,
      rmatch: Optional[QRegularExpressionMatch] = None,
  ) -> int:
    """
    Calls Qt's 'qsizetype QString::lastIndexOf(const QRegularExpression &re,
    qsizetype from, QRegularExpressionMatch *rmatch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#lastIndexOf

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    from_ : int
      Passed on as it is.

    rmatch : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  qsizetype QString::lastIndexOf(const QRegularExpression &re, qsizetype
    #      from, QRegularExpressionMatch *rmatch) const
    return self.uglySide.call(
        'ritual_ZNK7QString11lastIndexOfERK18QRegularExpressionxP23QRegular'
        'ExpressionMatch',
        self._valueOf(re), from_, self._addressOf(rmatch),
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def contains(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::contains(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#contains

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::contains(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString8containsE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def contains(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::contains(const QString &s, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#contains

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::contains(const QString &s, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString8containsERKS_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def contains(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::contains(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#contains

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::contains(QLatin1StringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QString8containsE13QLatin1StringN2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QRegularExpression)
  @overload(QRegularExpression, QRegularExpressionMatch)
  @overload(QRegularExpression, NoneType)
  def contains(
      self,
      re: QRegularExpression,
      rmatch: Optional[QRegularExpressionMatch] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QString::contains(const QRegularExpression &re,
    QRegularExpressionMatch *rmatch) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#contains

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    rmatch : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QString::contains(const QRegularExpression &re,
    #      QRegularExpressionMatch *rmatch) const
    return self.uglySide.call(
        'ritual_ZNK7QString8containsERK18QRegularExpressionP23QRegularExpre'
        'ssionMatch',
        self._valueOf(re), self._addressOf(rmatch),
    )

  @overload(QChar, int)
  @overload(QChar, int, int)
  @overload(QChar, int, int, SectionFlags)
  def section(
      self,
      sep: QChar,
      start: int,
      end: int = -1,
      flags: SectionFlags = SectionFlags.SectionDefault,
  ) -> str:
    """
    Calls Qt's 'QString QString::section(QChar sep, qsizetype start,
    qsizetype end, SectionFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#section

    Parameters
    ----------

    sep : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    flags : SectionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      SectionFlags.SectionDefault.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::section(QChar sep, qsizetype start, qsizetype end,
    #      SectionFlags flags) const
    return self.uglySide.call(
        'ritual_ZNK7QString7sectionE5QCharxx6QFlagsINS_11SectionFlagEE',
        self._valueOf(sep), start, end, flags.value,
    )

  @overload(str, int)
  @overload(str, int, int)
  @overload(str, int, int, SectionFlags)
  def section(
      self,
      in_sep: str,
      start: int,
      end: int = -1,
      flags: SectionFlags = SectionFlags.SectionDefault,
  ) -> str:
    """
    Calls Qt's 'QString QString::section(const QString &in_sep, qsizetype
    start, qsizetype end, SectionFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#section

    Parameters
    ----------

    in_sep : str
      Passed on as it is: a QString is made of it for the call.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    flags : SectionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      SectionFlags.SectionDefault.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::section(const QString &in_sep, qsizetype start,
    #      qsizetype end, SectionFlags flags) const
    return self.uglySide.call(
        'ritual_ZNK7QString7sectionERKS_xx6QFlagsINS_11SectionFlagEE',
        in_sep, start, end, flags.value,
    )

  @overload(QRegularExpression, int)
  @overload(QRegularExpression, int, int)
  @overload(QRegularExpression, int, int, SectionFlags)
  def section(
      self,
      re: QRegularExpression,
      start: int,
      end: int = -1,
      flags: SectionFlags = SectionFlags.SectionDefault,
  ) -> str:
    """
    Calls Qt's 'QString QString::section(const QRegularExpression &re,
    qsizetype start, qsizetype end, SectionFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#section

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    flags : SectionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      SectionFlags.SectionDefault.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::section(const QRegularExpression &re, qsizetype
    #      start, qsizetype end, SectionFlags flags) const
    return self.uglySide.call(
        'ritual_ZNK7QString7sectionERK18QRegularExpressionxx6QFlagsINS_11Se'
        'ctionFlagEE',
        self._valueOf(re), start, end, flags.value,
    )

  @overload(int)
  def left(self, n: int) -> str:
    """
    Calls Qt's 'QString QString::left(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#left

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::left(qsizetype n) const
    return self.uglySide.call('ritual_ZNKR7QString4leftEx', n)

  @overload(int)
  def right(self, n: int) -> str:
    """
    Calls Qt's 'QString QString::right(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#right

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::right(qsizetype n) const
    return self.uglySide.call('ritual_ZNKR7QString5rightEx', n)

  @overload(int)
  @overload(int, int)
  def mid(self, position: int, n: int = -1) -> str:
    """
    Calls Qt's 'QString QString::mid(qsizetype position, qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#mid

    Parameters
    ----------

    position : int
      Passed on as it is.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::mid(qsizetype position, qsizetype n) const
    return self.uglySide.call('ritual_ZNKR7QString3midExx', position, n)

  @overload(int)
  def first(self, n: int) -> str:
    """
    Calls Qt's 'QString QString::first(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#first

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString QString::first(qsizetype n) const
    self._checkPart(0, n, self.size())
    return self.uglySide.call('ritual_ZNKR7QString5firstEx', n)

  @overload(int)
  def last(self, n: int) -> str:
    """
    Calls Qt's 'QString QString::last(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#last

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString QString::last(qsizetype n) const
    self._checkPart(0, n, self.size())
    return self.uglySide.call('ritual_ZNKR7QString4lastEx', n)

  @overload(int)
  def sliced(self, pos: int) -> str:
    """
    Calls Qt's 'QString QString::sliced(qsizetype pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString QString::sliced(qsizetype pos) const
    self._checkPart(pos, 0, self.size())
    return self.uglySide.call('ritual_ZNKR7QString6slicedEx', pos)

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> str:
    """
    Calls Qt's 'QString QString::sliced(qsizetype pos, qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString QString::sliced(qsizetype pos, qsizetype n) const
    self._checkPart(pos, n, self.size())
    return self.uglySide.call('ritual_ZNKR7QString6slicedExx', pos, n)

  @overload(int)
  def chopped(self, n: int) -> str:
    """
    Calls Qt's 'QString QString::chopped(qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#chopped

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString QString::chopped(qsizetype n) const
    self._checkPart(0, n, self.size())
    return self.uglySide.call('ritual_ZNKR7QString7choppedEx', n)

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def startsWith(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::startsWith(const QString &s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#startsWith

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::startsWith(const QString &s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QString10startsWithERKS_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def startsWith(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::startsWith(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#startsWith

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::startsWith(QLatin1StringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QString10startsWithE13QLatin1StringN2Qt15CaseSensitivit'
        'yE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def startsWith(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::startsWith(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#startsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::startsWith(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString10startsWithE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def endsWith(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::endsWith(const QString &s, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#endsWith

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::endsWith(const QString &s, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString8endsWithERKS_N2Qt15CaseSensitivityE',
        s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def endsWith(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::endsWith(QLatin1StringView s,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#endsWith

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::endsWith(QLatin1StringView s, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QString8endsWithE13QLatin1StringN2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def endsWith(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """
    Calls Qt's 'bool QString::endsWith(QChar c, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#endsWith

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  bool QString::endsWith(QChar c, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString8endsWithE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )

  def isUpper(self) -> bool:
    """
    Calls Qt's 'bool QString::isUpper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isUpper
    """
    #  bool QString::isUpper() const
    return self.uglySide.call('ritual_ZNK7QString7isUpperEv')

  def isLower(self) -> bool:
    """
    Calls Qt's 'bool QString::isLower() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isLower
    """
    #  bool QString::isLower() const
    return self.uglySide.call('ritual_ZNK7QString7isLowerEv')

  @overload(int)
  @overload(int, QChar)
  @overload(int, QChar, bool)
  def leftJustified(
      self,
      width: int,
      fill: Optional[QChar] = None,
      trunc: bool = False,
  ) -> str:
    """
    Calls Qt's 'QString QString::leftJustified(qsizetype width, QChar fill,
    bool trunc) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#leftJustified

    Parameters
    ----------

    width : int
      Passed on as it is.

    fill : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: a new 'QChar(' ')' is then passed on.

    trunc : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString QString::leftJustified(qsizetype width, QChar fill, bool
    #      trunc) const
    self._roomFor(width, 2, 'QString::leftJustified')
    if fill is None:
      from . import QChar
      fill = QChar(' ')
    return self.uglySide.call(
        'ritual_ZNK7QString13leftJustifiedEx5QCharb',
        width, self._valueOf(fill), trunc,
    )

  @overload(int)
  @overload(int, QChar)
  @overload(int, QChar, bool)
  def rightJustified(
      self,
      width: int,
      fill: Optional[QChar] = None,
      trunc: bool = False,
  ) -> str:
    """
    Calls Qt's 'QString QString::rightJustified(qsizetype width, QChar fill,
    bool trunc) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#rightJustified

    Parameters
    ----------

    width : int
      Passed on as it is.

    fill : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: a new 'QChar(' ')' is then passed on.

    trunc : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString QString::rightJustified(qsizetype width, QChar fill, bool
    #      trunc) const
    self._roomFor(width, 2, 'QString::rightJustified')
    if fill is None:
      from . import QChar
      fill = QChar(' ')
    return self.uglySide.call(
        'ritual_ZNK7QString14rightJustifiedEx5QCharb',
        width, self._valueOf(fill), trunc,
    )

  def toLower(self) -> str:
    """
    Calls Qt's 'QString QString::toLower() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toLower

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::toLower() const
    return self.uglySide.call('ritual_ZNKR7QString7toLowerEv')

  def toUpper(self) -> str:
    """
    Calls Qt's 'QString QString::toUpper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toUpper

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::toUpper() const
    return self.uglySide.call('ritual_ZNKR7QString7toUpperEv')

  def toCaseFolded(self) -> str:
    """
    Calls Qt's 'QString QString::toCaseFolded() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toCaseFolded

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::toCaseFolded() const
    return self.uglySide.call('ritual_ZNKR7QString12toCaseFoldedEv')

  def trimmed(self) -> str:
    """
    Calls Qt's 'QString QString::trimmed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#trimmed

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::trimmed() const
    return self.uglySide.call('ritual_ZNKR7QString7trimmedEv')

  def simplified(self) -> str:
    """
    Calls Qt's 'QString QString::simplified() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#simplified

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::simplified() const
    return self.uglySide.call('ritual_ZNKR7QString10simplifiedEv')

  def toHtmlEscaped(self) -> str:
    """
    Calls Qt's 'QString QString::toHtmlEscaped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toHtmlEscaped

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::toHtmlEscaped() const
    return self.uglySide.call('ritual_ZNK7QString13toHtmlEscapedEv')

  @overload(str)
  @overload(str, Qt.SplitBehavior)
  @overload(str, Qt.SplitBehavior, Qt.CaseSensitivity)
  def split(
      self,
      sep: str,
      behavior: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QString::split(const QString &sep,
    Qt::SplitBehavior behavior, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#split

    Parameters
    ----------

    sep : str
      Passed on as it is: a QString is made of it for the call.

    behavior : Qt.SplitBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SplitBehavior.KeepEmptyParts.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QString::split(const QString &sep, Qt::SplitBehavior
    #      behavior, Qt::CaseSensitivity cs) const
    address = self.uglySide.call(
        'ritual_ZNK7QString5splitERKS_6QFlagsIN2Qt18SplitBehaviorFlagsEENS3'
        '_15CaseSensitivityE',
        sep, behavior.value, cs.value,
    )
    return QStringList._cuteOwning(address)

  @overload(QChar)
  @overload(QChar, Qt.SplitBehavior)
  @overload(QChar, Qt.SplitBehavior, Qt.CaseSensitivity)
  def split(
      self,
      sep: QChar,
      behavior: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QString::split(QChar sep, Qt::SplitBehavior
    behavior, Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#split

    Parameters
    ----------

    sep : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    behavior : Qt.SplitBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SplitBehavior.KeepEmptyParts.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QString::split(QChar sep, Qt::SplitBehavior behavior,
    #      Qt::CaseSensitivity cs) const
    address = self.uglySide.call(
        'ritual_ZNK7QString5splitE5QChar6QFlagsIN2Qt18SplitBehaviorFlagsEEN'
        'S2_15CaseSensitivityE',
        self._valueOf(sep), behavior.value, cs.value,
    )
    return QStringList._cuteOwning(address)

  @overload(QRegularExpression)
  @overload(QRegularExpression, Qt.SplitBehavior)
  def split(
      self,
      sep: QRegularExpression,
      behavior: Qt.SplitBehavior = Qt.SplitBehavior.KeepEmptyParts,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QString::split(const QRegularExpression &sep,
    Qt::SplitBehavior behavior) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#split

    Parameters
    ----------

    sep : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    behavior : Qt.SplitBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SplitBehavior.KeepEmptyParts.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QString::split(const QRegularExpression &sep,
    #      Qt::SplitBehavior behavior) const
    address = self.uglySide.call(
        'ritual_ZNK7QString5splitERK18QRegularExpression6QFlagsIN2Qt18Split'
        'BehaviorFlagsEE',
        self._valueOf(sep), behavior.value,
    )
    return QStringList._cuteOwning(address)

  @overload(NormalizationForm)
  @overload(NormalizationForm, QChar.UnicodeVersion)
  def normalized(
      self,
      mode: NormalizationForm,
      version: QChar.UnicodeVersion = (
          QChar.UnicodeVersion.Unicode_Unassigned),
  ) -> str:
    """
    Calls Qt's 'QString QString::normalized(NormalizationForm mode,
    QChar::UnicodeVersion version) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#normalized

    Parameters
    ----------

    mode : NormalizationForm
      Passed on as its number.

    version : QChar.UnicodeVersion
      Passed on as its number. May be left out, as in Qt: it is then
      QChar.UnicodeVersion.Unicode_Unassigned.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::normalized(NormalizationForm mode,
    #      QChar::UnicodeVersion version) const
    return self.uglySide.call(
        'ritual_ZNK7QString10normalizedENS_17NormalizationFormEN5QChar14Uni'
        'codeVersionE',
        mode.value, version.value,
    )

  @overload(int)
  def repeated(self, times: int) -> str:
    """
    Calls Qt's 'QString QString::repeated(qsizetype times) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#repeated

    Parameters
    ----------

    times : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString QString::repeated(qsizetype times) const
    self._roomFor(times * self.size(), 2, 'QString::repeated')
    return self.uglySide.call('ritual_ZNK7QString8repeatedEx', times)

  def utf16(self) -> Optional[int]:
    """
    Calls Qt's 'const ushort *QString::utf16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#utf16

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const ushort *', as a number; None when Qt
      gave back no address.
    """
    #  const ushort *QString::utf16() const
    return self.uglySide.call('ritual_ZNK7QString5utf16Ev')

  def nullTerminated(self) -> str:
    """
    Calls Qt's 'QString QString::nullTerminated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#nullTerminated

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QString::nullTerminated() const
    return self.uglySide.call('ritual_ZNKR7QString14nullTerminatedEv')

  def toLatin1(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QString::toLatin1() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toLatin1

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QString::toLatin1() const
    address = self.uglySide.call('ritual_ZNKR7QString8toLatin1Ev')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toUtf8(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QString::toUtf8() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toUtf8

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QString::toUtf8() const
    address = self.uglySide.call('ritual_ZNKR7QString6toUtf8Ev')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toLocal8Bit(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QString::toLocal8Bit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toLocal8Bit

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QString::toLocal8Bit() const
    address = self.uglySide.call('ritual_ZNKR7QString11toLocal8BitEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toUcs4(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<uint> QString::toUcs4() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toUcs4

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<uint> QString::toUcs4() const
    address = self.uglySide.call('ritual_ZNK7QString6toUcs4Ev')
    return QList['quint32']._cuteOwning(address)

  @overload(int)
  def toWCharArray(self, array: int) -> int:
    """
    Calls Qt's 'qsizetype QString::toWCharArray(wchar_t *array) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toWCharArray

    Parameters
    ----------

    array : int
      The address of a 'wchar_t', which no cute class stands for, as a
      number: an int, passed on as it is. All of the text is written there.
    """
    #  qsizetype QString::toWCharArray(wchar_t *array) const
    return self.uglySide.call(
        'ritual_ZNK7QString12toWCharArrayEPw',
        self._anAddress(array, True),
    )

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def compare(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QString::compare(const QString &s, Qt::CaseSensitivity
    cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#compare

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QString::compare(const QString &s, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString7compareERKS_N2Qt15CaseSensitivityE', s, cs.value,
    )

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def compare(
      self,
      other: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QString::compare(QLatin1StringView other,
    Qt::CaseSensitivity cs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#compare

    Parameters
    ----------

    other : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QString::compare(QLatin1StringView other, Qt::CaseSensitivity cs)
    #      const
    return self.uglySide.call(
        'ritual_ZNK7QString7compareE13QLatin1StringN2Qt15CaseSensitivityE',
        self._valueOf(other), cs.value,
    )

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def compare(
      self,
      ch: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QString::compare(QChar ch, Qt::CaseSensitivity cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#compare

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QString::compare(QChar ch, Qt::CaseSensitivity cs) const
    return self.uglySide.call(
        'ritual_ZNK7QString7compareE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(ch), cs.value,
    )

  @staticmethod
  @overload(str, str)
  @overload(str, str, Qt.CaseSensitivity)
  def compare(
      s1: str,
      s2: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QString::compare(const QString &s1, const QString &s2,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#compare

    Parameters
    ----------

    s1 : str
      Passed on as it is: a QString is made of it for the call.

    s2 : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QString::compare(const QString &s1, const QString &s2,
    #      Qt::CaseSensitivity cs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString7compareERKS_S1_N2Qt15CaseSensitivityE',
        s1, s2, cs.value,
    )

  @staticmethod
  @overload(str, QLatin1String)
  @overload(str, QLatin1String, Qt.CaseSensitivity)
  def compare(
      s1: str,
      s2: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QString::compare(const QString &s1, QLatin1StringView s2,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#compare

    Parameters
    ----------

    s1 : str
      Passed on as it is: a QString is made of it for the call.

    s2 : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QString::compare(const QString &s1, QLatin1StringView s2,
    #      Qt::CaseSensitivity cs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QString7compareERKS_13QLatin1StringN2Qt15CaseSensitivity'
        'E',
        s1, CuteMixin._valueOf(s2), cs.value,
    )

  @staticmethod
  @overload(QLatin1String, str)
  @overload(QLatin1String, str, Qt.CaseSensitivity)
  def compare(
      s1: QLatin1String,
      s2: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QString::compare(QLatin1StringView s1, const QString &s2,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#compare

    Parameters
    ----------

    s1 : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    s2 : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QString::compare(QLatin1StringView s1, const QString &s2,
    #      Qt::CaseSensitivity cs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN7QString7compareE13QLatin1StringRKS_N2Qt15CaseSensitivity'
        'E',
        CuteMixin._valueOf(s1), s2, cs.value,
    )

  @overload(str, str)
  @overload(str, str, Qt.CaseSensitivity)
  @overload(str, QLatin1String)
  @overload(str, QLatin1String, Qt.CaseSensitivity)
  @overload(QLatin1String, str)
  @overload(QLatin1String, str, Qt.CaseSensitivity)
  def compare(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QString.compare(...)', which calls
    one of:
    - Qt's 'static int QString::compare(const QString &s1, const QString &s2,
      Qt::CaseSensitivity cs)'
    - Qt's 'static int QString::compare(const QString &s1, QLatin1StringView
      s2, Qt::CaseSensitivity cs)'
    - Qt's 'static int QString::compare(QLatin1StringView s1, const QString
      &s2, Qt::CaseSensitivity cs)'
    """
    return QString.compare(*args, **kwargs)

  @overload(str)
  def localeAwareCompare(self, s: str) -> int:
    """
    Calls Qt's 'int QString::localeAwareCompare(const QString &s) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#localeAwareCompare

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QString::localeAwareCompare(const QString &s) const
    return self.uglySide.call(
        'ritual_ZNK7QString18localeAwareCompareERKS_', s,
    )

  @staticmethod
  @overload(str, str)
  def localeAwareCompare(s1: str, s2: str) -> int:
    """
    Calls Qt's 'int QString::localeAwareCompare(const QString &s1, const
    QString &s2)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#localeAwareCompare

    Parameters
    ----------

    s1 : str
      Passed on as it is: a QString is made of it for the call.

    s2 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QString::localeAwareCompare(const QString &s1, const QString &s2)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN7QString18localeAwareCompareERKS_S1_', s1, s2,
    )

  @overload(str, str)
  def localeAwareCompare(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QString.localeAwareCompare(...)',
    which calls Qt's 'static int QString::localeAwareCompare(const QString
    &s1, const QString &s2)'.
    """
    return QString.localeAwareCompare(*args, **kwargs)

  @overload()
  @overload(int)
  def toShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'short QString::toShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toShort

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
    #  short QString::toShort(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString7toShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUShort(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ushort QString::toUShort(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toUShort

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
    #  ushort QString::toUShort(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toUShort')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString8toUShortEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QString::toInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toInt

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
    #  int QString::toInt(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString5toIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toUInt(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'uint QString::toUInt(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toUInt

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
    #  uint QString::toUInt(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toUInt')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString6toUIntEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'long QString::toLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toLong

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
    #  long QString::toLong(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString6toLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'ulong QString::toULong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toULong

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
    #  ulong QString::toULong(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toULong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString7toULongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toLongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qlonglong QString::toLongLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toLongLong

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
    #  qlonglong QString::toLongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toLongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString10toLongLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  @overload()
  @overload(int)
  def toULongLong(self, base: int = 10) -> Tuple[int, bool]:
    """
    Calls Qt's 'qulonglong QString::toULongLong(bool *ok, int base) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toULongLong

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
    #  qulonglong QString::toULongLong(bool *ok, int base) const
    self._readBaseOf(base, 'QString::toULongLong')
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString11toULongLongEPbi', ctypes.addressof(ok), base,
    )
    return given, ok.value

  def toFloat(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QString::toFloat(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toFloat

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QString::toFloat(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString7toFloatEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toDouble(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'double QString::toDouble(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toDouble

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  double QString::toDouble(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK7QString8toDoubleEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def cbegin(self) -> Optional[QChar]:
    """
    Calls Qt's 'const_iterator QString::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#cbegin

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QString::cbegin() const
    address = self.uglySide.call('ritual_ZNK7QString6cbeginEv')
    return QChar._cuteAt(address)

  def constBegin(self) -> Optional[QChar]:
    """
    Calls Qt's 'const_iterator QString::constBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#constBegin

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QString::constBegin() const
    address = self.uglySide.call('ritual_ZNK7QString10constBeginEv')
    return QChar._cuteAt(address)

  def cend(self) -> Optional[QChar]:
    """
    Calls Qt's 'const_iterator QString::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#cend

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QString::cend() const
    address = self.uglySide.call('ritual_ZNK7QString4cendEv')
    return QChar._cuteAt(address)

  def constEnd(self) -> Optional[QChar]:
    """
    Calls Qt's 'const_iterator QString::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#constEnd

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const_iterator QString::constEnd() const
    address = self.uglySide.call('ritual_ZNK7QString8constEndEv')
    return QChar._cuteAt(address)

  def max_size(self) -> int:
    """
    Calls Qt's 'qsizetype QString::max_size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#max_size
    """
    #  qsizetype QString::max_size() const
    return self.uglySide.call('ritual_ZNK7QString8max_sizeEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QString::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isNull
    """
    #  bool QString::isNull() const
    return self.uglySide.call('ritual_ZNK7QString6isNullEv')

  def isRightToLeft(self) -> bool:
    """
    Calls Qt's 'bool QString::isRightToLeft() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isRightToLeft
    """
    #  bool QString::isRightToLeft() const
    return self.uglySide.call('ritual_ZNK7QString13isRightToLeftEv')

  def isValidUtf16(self) -> bool:
    """
    Calls Qt's 'bool QString::isValidUtf16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#isValidUtf16
    """
    #  bool QString::isValidUtf16() const
    return self.uglySide.call('ritual_ZNK7QString12isValidUtf16Ev')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QChar, int)
  @overload(NoneType, int)
  def setRawData(self, unicode: Optional[QChar], size: int) -> str:
    """
    Does what Qt's 'QString &QString::setRawData(const QChar *unicode,
    qsizetype size)' does, with a copy of the letters: a QString is made of
    them, and Qt's 'swap' puts it here in one call. Written by hand on
    2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#setRawData

    Parameters
    ----------

    unicode : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object. The text holds a copy of the letter: in C++ it reads the letter
      where it is, and so does every copy C++ makes of the text, as the one a
      QVariant holds, while Python removes the letter by itself.

    size : int
      How many letters there are: 0 or 1 of a QChar a program made.

    Returns
    -------

    str
      The text the QString holds now.

    Raises
    ------

    ValueError
      The size is below 0, or more than there are; see 'QChar._oneAt'.

    MemoryError
      The system has no room for the copy: C++ would end the program.
    """
    if size < 0:
      infoSpec = """A size of %d is below 0, and Qt's 'QString::setRawData'
      reads past the letters then."""
      raise ValueError(' '.join((infoSpec % size).split()))
    from . import QChar as letters
    if letters._oneAt(unicode, size) is None:
      #  QString &QString::setRawData(const QChar *unicode, qsizetype size)
      return Rituals.takeText(self.uglySide.call(
          'ritual_ZN7QString10setRawDataEPK5QCharx', None, size,
      ))
    self._roomFor(size, 2, 'QString::setRawData')
    held = QString(unicode, size)
    #  void QString::swap(QString &other)
    self.uglySide.call('ritual_ZN7QString4swapERS_', self._valueOf(held))
    return Rituals.takeText(self._valueOf(self, 'QString'))

  @overload(QChar, int)
  @overload(NoneType, int)
  def setUnicode(self, unicode: Optional[QChar], size: int) -> str:
    """
    Calls Qt's 'QString &QString::setUnicode(const QChar *unicode, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#setUnicode

    Parameters
    ----------

    unicode : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::setUnicode(const QChar *unicode, qsizetype size)
    from . import QChar as letters
    address = self.uglySide.call(
        'ritual_ZN7QString10setUnicodeEPK5QCharx',
        letters._oneAt(unicode, size), size,
    )
    return Rituals.takeText(address)

  @overload(object, int)
  def setUtf16(self, utf16: object, size: int) -> str:
    """
    Calls Qt's 'QString &QString::setUtf16(const char16_t *utf16, qsizetype
    size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#setUtf16

    Parameters
    ----------

    utf16 : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' letters
      of two bytes: Qt reads so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken: the text is
      then 'size' letters Qt leaves as they are, as in C++.

    size : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    ValueError
      The size is below 0, or the memory holds fewer letters than it says.
    """
    #  QString &QString::setUtf16(const char16_t *utf16, qsizetype size)
    utf16 = self._memoryOf(utf16, ctypes.c_ushort, False)
    if size < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QString::setUtf16' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % size).split()))
    self._memoryHolds(utf16, size, 2, 'QString::setUtf16', True)
    address = self.uglySide.call(
        'ritual_ZN7QString8setUtf16EPKDsx', utf16[0], size,
    )
    return Rituals.takeText(address)

  @overload(int)
  @overload(int, int)
  def setNum(self, n: int, base: int = 10) -> str:
    """
    Calls Qt's 'QString &QString::setNum(qlonglong a0, int base)'. Python's
    int has no size: the number goes to the form for a 'qlonglong', and one
    above 2 ** 63 - 1 to the form for a 'qulonglong'. Qt writes the same
    figures by its narrower forms. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#setNum

    Parameters
    ----------

    n : int
      Passed on as it is.

    base : int
      Passed on as it is. May be left out, as in Qt: it is then 10.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.

    ValueError
      'base' is not from 2 to 36, which Qt asks for and does not look at.
    """
    #  QString &QString::setNum(qlonglong a0, int base)
    #  QString &QString::setNum(qulonglong a0, int base)
    self._baseOf(base, 'QString::setNum')
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(n, {
        'qlonglong': 'ritual_ZN7QString6setNumExi',
        'qulonglong': 'ritual_ZN7QString6setNumEyi',
    })
    address = self.uglySide.call(ritual, n, base)
    return Rituals.takeText(address)

  @overload(float)
  @overload(float, str)
  @overload(float, char, int)
  def setNum(
      self,
      n: float,
      format: Union[str, int, bytes] = 'g',
      precision: int = 6,
  ) -> str:
    """
    Calls Qt's 'QString &QString::setNum(double a0, char format, int
    precision)'. A float of Python is a 'double', of which Qt's form for a
    'float' keeps seven digits. Written by hand on 2026-12-16.

    Written by hand on 2026-12-14 (the ledger's P49): 'format' may be left
    out, as Qt lets it; 'setNum(2.5)' was refused.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#setNum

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

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    OverflowError
      'precision' is so near the largest int that Qt's count of the digits
      overflows.

    MemoryError
      The system has no room for so many digits: C++ would end the
      program.
    """
    #  QString &QString::setNum(double a0, char format, int precision)
    self._digitsFor(precision, 'QString::setNum')
    format = char.byteOf('format', format)
    address = self.uglySide.call(
        'ritual_ZN7QString6setNumEdci',
        n, format, precision,
    )
    return Rituals.takeText(address)

  @staticmethod
  def _cutPrintf(format: bytes) -> Tuple[Tuple[Any, ...], ...]:
    """
    Cuts a format of 'asprintf' into pieces, each the text before one
    escape and the escape, where Qt's 'QString::vasprintf' ends that
    escape as it reads the format, and the last piece the text after the
    last escape. Written by hand, as Qt's reading of the format: '%%' and
    a '%' at the end are text and end no piece; an escape whose letter
    Qt does not know ends before that letter, which is text again; one
    the format ends in the middle of, as '%5', is text, after Qt has read
    a number for each of its '*'; and so is one whose width or precision
    has more digits than a 'qulonglong' holds, which Qt leaves where they
    stand.

    Returns
    -------

    Tuple[Tuple[Any, ...], ...]
      For each piece: where it ends in the format; how many numbers Qt
      reads for its '*'; the letter of its escape, or '' where it is
      text or has none; the length, as 'll', or ''; the width and the
      precision Qt reads in the format, -1 for none and None for a '*'.
    """
    flags, digits = b"#0- +'", b'0123456789'
    size = len(format)
    pieces = []

    def readNumber(at: int) -> Tuple[Optional[int], int]:
      """Gives the number written in digits from 'at', as Qt's
      'parse_field_width' takes it, and where the digits end: None for
      more than a 'qulonglong' holds, which Qt refuses."""
      after = at
      while after < size and format[after] in digits:
        after += 1
      found = int(format[at:after])
      if found > 2 ** 64 - 1:
        return None, at
      return (found if found < 2 ** 31 - 1 else 0), after

    place = 0
    while True:
      cut = format.find(b'%', place)
      if cut < 0 or cut + 1 == size:
        break
      at = cut + 1
      if format[at] == 0x25:
        place = at + 1
        continue
      while at < size and format[at] in flags:
        at += 1
      stars, width, precision = 0, -1, -1  # type: Any
      if at < size and format[at] in digits:
        width, after = readNumber(at)
        if width is None:
          pieces.append((at, 0, '', '', 0, -1))
          place = at
          continue
        at = after
      elif at < size and format[at] == 0x2a:
        stars, width, at = 1, None, at + 1
      if at < size and format[at] == 0x2e:
        at, precision = at + 1, 0
        if at < size and format[at] in digits:
          precision, after = readNumber(at)
          if precision is None:
            pieces.append((at, stars, '', '', width, 0))
            place = at
            continue
          at = after
        elif at < size and format[at] == 0x2a:
          stars, precision, at = stars + 1, None, at + 1
      length = ''
      if format[at:at + 2] in (b'hh', b'll'):
        length, at = format[at:at + 2].decode(), at + 2
      elif at < size and format[at] in b'hlLjzZt':
        length, at = chr(format[at]), at + 1
      if at >= size:
        pieces.append((size, stars, '', length, width, precision))
        break
      conversion = chr(format[at])
      if conversion in 'diouxXeEfFgGaAcspn':
        at += 1
      else:
        conversion = ''
      pieces.append((at, stars, conversion, length, width, precision))
      place = at
    if not pieces or pieces[-1][0] < size:
      pieces.append((size, 0, '', '', -1, -1))
    return tuple(pieces)

  @staticmethod
  def _printfKind(conversion: str, length: str) -> int:
    """
    Gives the number by which 'ritual_cute_string_asprintf' knows the
    type of C++ Qt's 'QString::vasprintf' reads the value of an escape as:
    0 none; 1 'int'; 2 'long'; 3 'qint64'; 4 'qsizetype'; 5 'uint'; 6
    'ulong'; 7 'quint64'; 8 'size_t'; 9 'double'; 10 'long double'; 11
    text as C has it; 12 text of 'char16_t'; 13 an address; and for '%n',
    which takes the address of the number it writes, 14 'signed char', 15
    'short', 16 'long', 17 'qint64', 18 'int'. Written by hand, as the
    switch of Qt's 'QString::vasprintf'.
    """
    if conversion in ('d', 'i'):
      return {'': 1, 'hh': 1, 'h': 1, 'l': 2, 'j': 2, 'll': 3,
              'z': 4, 'Z': 4, 't': 4}.get(length, 0)
    if conversion in ('o', 'u', 'x', 'X'):
      return {'': 5, 'hh': 5, 'h': 5, 'l': 6, 'll': 7,
              'z': 8, 'Z': 8, 't': 8}.get(length, 0)
    if conversion and conversion in 'eEfFgGaA':
      return 10 if length == 'L' else 9
    if conversion == 'c':
      return 1
    if conversion == 's':
      return 12 if length == 'l' else 11
    if conversion == 'p':
      return 13
    if conversion == 'n':
      return {'hh': 14, 'h': 15, 'l': 16, 'll': 17}.get(length, 18)
    return 0

  @staticmethod
  def _printfArgs(
      kind: int,
      conversion: str,
      length: str,
      value: Any,
      precision: int,
      index: int,
  ) -> Tuple[Any, ...]:
    """
    Gives the arguments 'ritual_cute_string_asprintf' takes for the value
    of one escape of 'asprintf', of the type 'kind' says, see
    '_printfKind': the whole number, the one without a sign, the number
    with a fraction, the text as C has it, the address, and what Python
    holds for as long as Qt reads the address. Written by hand.

    Raises
    ------

    TypeError
      'value', given at place 'index', is of a type the escape does not
      take ('TypeException').

    OverflowError
      'value' does not fit the type of C++ Qt reads it as.

    ValueError
      'value' is a str for 'c' that is not one letter, or is a letter
      beyond what Qt reads; or None for 'ls' with a precision other than
      0.
    """
    import sys
    from worktoy.waitaminute import TypeException
    name = 'args[%d]' % index
    whole, natural, real = 0, 0, 0.0
    chars, address, keep = None, None, None  # type: Any
    if conversion == 'c':
      most = 0xffff if length == 'l' else 0xff
      if isinstance(value, str):
        if len(value) != 1 or ord(value) > most:
          infoSpec = """Qt's 'QString::asprintf' takes for '%%%sc' one
          letter up to U+%04X, not %r, given at place %d."""
          info = infoSpec % (length, most, value, index)
          raise ValueError(' '.join(info.split()))
        return ord(value), natural, real, chars, address, keep
      if not isinstance(value, int):
        raise TypeException(name, value, str, int)
      if not 0 <= value <= most:
        infoSpec = """Qt's 'QString::asprintf' takes for '%%%sc' the
        number of a letter, from 0 to %d, not %d, given at place %d."""
        info = infoSpec % (length, most, value, index)
        raise OverflowError(' '.join(info.split()))
      return int(value), natural, real, chars, address, keep
    if kind <= 8:
      bits = {
          1: 32, 2: 8 * ctypes.sizeof(ctypes.c_long), 3: 64, 4: 64,
          5: 32, 6: 8 * ctypes.sizeof(ctypes.c_ulong), 7: 64,
          8: 8 * ctypes.sizeof(ctypes.c_size_t),
      }[kind]
      if kind <= 4:
        least, most = -2 ** (bits - 1), 2 ** (bits - 1) - 1
      else:
        least, most = 0, 2 ** bits - 1
      if not isinstance(value, int):
        raise TypeException(name, value, int)
      if not least <= value <= most:
        infoSpec = """Qt's 'QString::asprintf' reads the value for
        '%%%s%s' as a whole number from %d to %d, not %d, given at place
        %d."""
        info = infoSpec % (length, conversion, least, most, value, index)
        raise OverflowError(' '.join(info.split()))
      if kind <= 4:
        return int(value), natural, real, chars, address, keep
      return whole, int(value), real, chars, address, keep
    if kind <= 10:
      if not isinstance(value, (int, float)):
        raise TypeException(name, value, float, int)
      return whole, natural, float(value), chars, address, keep
    if kind == 11:
      if isinstance(value, str):
        chars = value.encode('utf-8')
      elif isinstance(value, (bytes, bytearray)):
        chars = bytes(value)
      elif value is not None:
        raise TypeException(name, value, bytes, str, NoneType)
      return whole, natural, real, chars, address, keep
    if kind == 12:
      if value is None:
        if precision != 0:
          infoSpec = """Qt's 'QString::asprintf' reads the text for
          '%%ls' unless its precision is 0, and None, given at place %d,
          is no text."""
          raise ValueError(' '.join((infoSpec % index).split()))
        return whole, natural, real, chars, address, keep
      if not isinstance(value, str):
        raise TypeException(name, value, str, NoneType)
      encoding = 'utf-16-le' if sys.byteorder == 'little' else 'utf-16-be'
      letters = value.encode(encoding, 'surrogatepass') + b'\0\0'
      keep = (ctypes.c_uint16 * (len(letters) // 2)).from_buffer_copy(
          letters)
      return whole, natural, real, chars, ctypes.addressof(keep), keep
    if value is None:
      return whole, natural, real, chars, address, keep
    if not isinstance(value, int):
      raise TypeException(name, value, int, NoneType)
    most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
    if not 0 <= value <= most:
      infoSpec = """Qt's 'QString::asprintf' takes for '%%p' an address,
      from 0 to %d, not %d, given at place %d."""
      info = infoSpec % (most, value, index)
      raise OverflowError(' '.join(info.split()))
    return whole, natural, real, chars, int(value), keep

  @staticmethod
  def _stdTextEncoding(unit: int) -> str:
    """Gives the name of the encoding of Python in which a C++ text of
    units of 'unit' bytes keeps its letters on this machine: 'utf-16-le'
    for C++'s 'char16_t' where the machine keeps the low byte first, and
    'utf-32-le' for 'char32_t'. Written by hand."""
    import sys
    order = 'le' if sys.byteorder == 'little' else 'be'
    return 'utf-%d-%s' % (8 * unit, order)

  @staticmethod
  def _fromStdText(stem: str, data: bytes, unit: int, ritual: str) -> str:
    """Gives the text the ritual of one of Qt's 'QString::fromStd...',
    named 'ritual', makes of a C++ std::basic_string of the bytes 'data',
    in units of 'unit' bytes: the ritual written by hand
    'ritual_cute_string_<stem>_make' makes it, and Qt's ritual
    'ritual_drop_QString__<stem>' removes it again, also where Qt's
    ritual raises. Written by hand."""
    string = Rituals.callFrom(
        'QtCore', 'ritual_cute_string_%s_make' % stem, data,
        len(data) // unit)
    try:
      return Rituals.callFrom('QtCore', ritual, string)
    finally:
      Rituals.callFrom('QtCore', 'ritual_drop_QString__%s' % stem, string)

  def _toStdText(self, stem: str, unit: int, ritual: str) -> bytes:
    """Gives the bytes of the C++ std::basic_string, in units of 'unit'
    bytes, that the ritual of one of Qt's 'QString::toStd...', named
    'ritual', makes of this text: the rituals written by hand
    'ritual_cute_string_<stem>_size' and '_data' say how many units it
    holds and where they begin, Python copies them, and Qt's ritual
    'ritual_drop_QString__<stem>' removes the std::basic_string again.
    Written by hand."""
    string = self.uglySide.call(ritual)
    try:
      size = Rituals.callFrom(
          'QtCore', 'ritual_cute_string_%s_size' % stem, string)
      if not size:
        return b''
      data = Rituals.callFrom(
          'QtCore', 'ritual_cute_string_%s_data' % stem, string)
      #  Not 'ctypes.string_at', which takes the size as a C 'int' and
      #  cuts a size of 2 GiB and more without a word. Changed by hand on
      #  2026-12-07.
      return (ctypes.c_char * (size * unit)).from_address(data).raw
    finally:
      Rituals.callFrom('QtCore', 'ritual_drop_QString__%s' % stem, string)

  def __eq__(self, other: object) -> Any:
    """
    Says whether the text is the same as another, letter by letter: Qt's
    'bool operator==(const QString &lhs, const QString &rhs)', and its forms
    for the other texts. Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator==

    Parameters
    ----------

    other : object
      A QString, a str, a QStringView, a QAnyStringView, a QLatin1String or a
      QChar; a QByteArray, a QByteArrayView or bytes, whose bytes are read as
      UTF-8.

    Returns
    -------

    Any
      True or False; NotImplemented for anything that is no text, as a
      number or None, which Python takes for another thing than this.
    """
    #  bool operator==(const QString &lhs, const QString &rhs)
    return self._compareText(other, {
        'QString': 'ritual_ZeqRK7QStringS1_',
        'QLatin1String': 'ritual_ZeqRK7QStringRK13QLatin1String',
        'QChar': 'ritual_ZeqRK7QStringRK5QChar',
        'QByteArray': 'ritual_ZeqRK7QStringRK10QByteArray',
        'QByteArrayView': 'ritual_ZeqRK7QStringRK14QByteArrayView',
    })

  def __ne__(self, other: object) -> Any:
    """
    Says whether the text is another than the one given: Qt's 'bool
    operator!=(const QString &lhs, const QString &rhs)'. Written by hand on
    2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator!=
    """
    #  bool operator!=(const QString &lhs, const QString &rhs)
    return self._compareText(other, {
        'QString': 'ritual_ZneRK7QStringS1_',
        'QLatin1String': 'ritual_ZneRK7QStringRK13QLatin1String',
        'QChar': 'ritual_ZneRK7QStringRK5QChar',
        'QByteArray': 'ritual_ZneRK7QStringRK10QByteArray',
        'QByteArrayView': 'ritual_ZneRK7QStringRK14QByteArrayView',
    })

  def __lt__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator<(const QString &lhs, const QString
    &rhs)'. 'localeAwareCompare' sorts as people do. Written by hand on
    2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator<
    """
    #  bool operator<(const QString &lhs, const QString &rhs)
    return self._compareText(other, {
        'QString': 'ritual_ZltRK7QStringS1_',
        'QLatin1String': 'ritual_ZltRK7QStringRK13QLatin1String',
        'QChar': 'ritual_ZltRK7QStringRK5QChar',
        'QByteArray': 'ritual_ZltRK7QStringRK10QByteArray',
        'QByteArrayView': 'ritual_ZltRK7QStringRK14QByteArrayView',
    })

  def __gt__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator>(const QString &lhs, const QString
    &rhs)'. 'localeAwareCompare' sorts as people do. Written by hand on
    2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator>
    """
    #  bool operator>(const QString &lhs, const QString &rhs)
    return self._compareText(other, {
        'QString': 'ritual_ZgtRK7QStringS1_',
        'QLatin1String': 'ritual_ZgtRK7QStringRK13QLatin1String',
        'QChar': 'ritual_ZgtRK7QStringRK5QChar',
        'QByteArray': 'ritual_ZgtRK7QStringRK10QByteArray',
        'QByteArrayView': 'ritual_ZgtRK7QStringRK14QByteArrayView',
    })

  def __le__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator<=(const QString &lhs, const QString
    &rhs)'. 'localeAwareCompare' sorts as people do. Written by hand on
    2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator<=
    """
    #  bool operator<=(const QString &lhs, const QString &rhs)
    return self._compareText(other, {
        'QString': 'ritual_ZleRK7QStringS1_',
        'QLatin1String': 'ritual_ZleRK7QStringRK13QLatin1String',
        'QChar': 'ritual_ZleRK7QStringRK5QChar',
        'QByteArray': 'ritual_ZleRK7QStringRK10QByteArray',
        'QByteArrayView': 'ritual_ZleRK7QStringRK14QByteArrayView',
    })

  def __ge__(self, other: object) -> Any:
    """
    Compares the text with another by the numbers of their letters, as C++
    sorts them: Qt's 'bool operator>=(const QString &lhs, const QString
    &rhs)'. 'localeAwareCompare' sorts as people do. Written by hand on
    2026-12-17; see '__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator>=
    """
    #  bool operator>=(const QString &lhs, const QString &rhs)
    return self._compareText(other, {
        'QString': 'ritual_ZgeRK7QStringS1_',
        'QLatin1String': 'ritual_ZgeRK7QStringRK13QLatin1String',
        'QChar': 'ritual_ZgeRK7QStringRK5QChar',
        'QByteArray': 'ritual_ZgeRK7QStringRK10QByteArray',
        'QByteArrayView': 'ritual_ZgeRK7QStringRK14QByteArrayView',
    })

  def _compareText(self, other: object, rituals: Dict[str, str]) -> Any:
    """Compares the text with another by the ritual for its class, or gives
    NotImplemented where there is none: a QStringView and a QAnyStringView
    compare themselves with a QString. Written by hand on 2026-12-17."""
    from . import QByteArray, QByteArrayView, QChar, QLatin1String
    if isinstance(other, (str, QString)):
      #  These rituals take a QString as a text of Python.
      return Rituals.callFrom(
          'QtCore', rituals['QString'], str(self), str(other),
      )
    if isinstance(other, (bytes, bytearray)):
      other = QByteArray(bytes(other))
    for cls in (QLatin1String, QChar, QByteArray, QByteArrayView):
      if isinstance(other, cls):
        return Rituals.callFrom(
            'QtCore', rituals[cls.__name__], str(self),
            self._valueOf(other),
        )
    return NotImplemented

  def __str__(self) -> str:
    """
    Gives the text as a str of Python, as 'str(QString("abc"))' gives
    'abc': Qt's 'std::u16string_view QString::operator basic_string_view()
    const', which C++ calls by itself wherever a std::u16string_view is
    taken, and a std::u16string_view is a str. Written by hand: the ritual
    of the operator gives the C++ std::u16string_view, two rituals written
    by hand say where its units begin and how many there are, Python
    reads them, and the std::u16string_view is removed again.

    Qt's own words:
    https://doc.qt.io/qt-6/qstring.html#operator-std-u16string_view

    Returns
    -------

    str
      The text, every letter of it, '' for an empty or a null QString;
      half of a pair of surrogates the text holds stays as it is.
    """
    #  std::u16string_view QString::operator basic_string_view() const
    data = self._toStdText(
        'std_u16string_view', 2,
        'ritual_ZNK7QStringcvSt17basic_string_viewIDsSt11char_traitsIDsEEE'
        'v')
    return data.decode(QString._stdTextEncoding(2), 'surrogatepass')

  def __copy__(self) -> QString:
    """
    Gives a new QString holding the letters this one holds, a C++ QString
    of its own, which Python owns: 'copy.copy(text)'. Written by hand on
    2026-12-12: Qt's copy constructor has a ritual that takes text, not a
    QString, so the copy is made by Qt's 'QString::QString(const QChar
    *unicode, qsizetype size)' of this one's 'constData()' and 'size()',
    at once, which copies every unit of UTF-16 as it is, half of a pair
    of surrogates included. A null QString gives a null QString.

    Returns
    -------

    QString
      The new QString. A change of either leaves the other as it is.
    """
    if self.isNull():
      return QString()
    made = QString(self.constData(), self.size())
    #  Made at once, while this one's letters stand where 'constData'
    #  said.
    made._getUglySide()
    return made

  def __deepcopy__(self, memo: dict) -> QString:
    """As '__copy__': a QString holds its letters whole, so there is
    nothing deeper to copy. Written by hand on 2026-12-12."""
    return self.__copy__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __iter__(self) -> Iterator[QChar]:
    """
    Gives each element in turn, as 'at' gives it, from the first up to the
    count 'size' gives. Qt goes through them by 'begin()' and 'end()', whose
    iterators have no cute class: this stands in for them.
    """
    for index in range(self.size()):
      yield self.at(index)

  def __reversed__(self) -> Iterator[QChar]:
    """
    Gives each element in turn, as 'at' gives it, from the last down to the
    first. Qt goes through them backwards by 'rbegin()' and 'rend()', and
    so does 'for letter in x.rbegin()'; this is Python's word for it.
    """
    for index in range(self.size() - 1, -1, -1):
      yield self.at(index)

  @overload(int)
  def __getitem__(self, i: int) -> QChar:
    """
    Calls Qt's 'const QChar QString::operator[](qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own. A
      negative one is counted from the end, as in a list of Python.
    """
    #  const QChar QString::operator[](qsizetype i) const
    i = self._placeFromEnd(i, self.size())
    address = self.uglySide.call('ritual_ZNK7QStringixEx', i)
    return QChar._cuteOwning(address)

  @overload(slice)
  def __getitem__(self, index: slice) -> str:
    """
    Gives a piece, as 'text[1:3]': a str, as 'sliced' does.
    By hand.
    """
    places = range(*index.indices(self.size()))
    if places.step == 1:
      return self.sliced(places.start, len(places))
    #  A place is one of UTF-16's units, of which some letters have two.
    units = str(self).encode('utf-16-le', 'surrogatepass')
    return b''.join(units[2 * place:2 * place + 2] for place in places
                    ).decode('utf-16-le', 'surrogatepass')

  def __len__(self) -> int:
    """Gives how many letters it holds, as 'size()'. Written by hand."""
    return self.size()

  @overload(str)
  @overload(THIS)
  @overload(QChar)
  @overload(QLatin1String)
  @overload(WAIT['QStringView'])
  @overload(QByteArray)
  def __add__(self, other: object) -> QString:
    """
    Gives what Qt's 'QString operator+(const QString &s1, const QString &s2)'
    gives, and its forms with a letter, a view of a text or bytes on the
    right: Qt's own line, a copy of this text with '+=' of the other. Written
    by hand on 2026-12-15, on no ritual of its own: Qt's header hides these
    where QT_USE_QSTRINGBUILDER is set, as the ritual files are compiled.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator-2b

    Parameters
    ----------

    other : object
      A str, a QString, a QChar, a QLatin1String, a QStringView, or a
      QByteArray or Python's bytes, read as UTF-8.

    Returns
    -------

    QString
      A new cute QString, as 'a += b' leaves one, where Qt's other functions
      give their text as a str. Python owns it, and neither side is changed.
    """
    made = self.__copy__()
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
  @overload(QChar)
  @overload(QLatin1String)
  @overload(WAIT['QStringView'])
  @overload(QByteArray)
  def __radd__(self, other: object) -> QString:
    """
    Gives what Qt's 'QString operator+(const char *s1, const QString &s2)'
    gives, and its forms with a letter, a view of a text or a QByteArray on
    the left, as '"ab" + text'; see '__add__'.

    Parameters
    ----------

    other : object
      What stands on the left: what '__add__' takes on the right.

    Returns
    -------

    QString
      A new cute QString. Python owns it, and neither side is changed.
    """
    made = QString()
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

  @overload(THIS)
  @overload(WAIT['QStringView'])
  def __iadd__(self, s: object) -> QString:
    """
    Calls Qt's 'QString &QString::operator+=(const QString &s)' with the text
    of another QString, and of a QStringView, for which Qt has a form of its
    own that does the same. Written by hand on 2026-12-15.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator+=

    Parameters
    ----------

    s : object
      A QString or a QStringView, which stays as it is.
    """
    #  QString &QString::operator+=(const QString &s)
    self.uglySide.call('ritual_ZN7QStringpLERKS_', str(s))
    return self

  @overload(QChar)
  def __iadd__(self, c: QChar) -> QString:
    """
    Calls Qt's 'QString &QString::operator+=(QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator+=

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  QString &QString::operator+=(QChar c)
    self.uglySide.call('ritual_ZN7QStringpLE5QChar', self._valueOf(c))
    return self

  @overload(str)
  def __iadd__(self, s: str) -> QString:
    """
    Calls Qt's 'QString &QString::operator+=(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator+=

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QString &QString::operator+=(const QString &s)
    self.uglySide.call('ritual_ZN7QStringpLERKS_', s)
    return self

  @overload(QLatin1String)
  def __iadd__(self, s: QLatin1String) -> QString:
    """
    Calls Qt's 'QString &QString::operator+=(QLatin1StringView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator+=

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QString &QString::operator+=(QLatin1StringView s)
    self.uglySide.call(
        'ritual_ZN7QStringpLE13QLatin1String', self._valueOf(s),
    )
    return self

  @overload(NoneType)
  def __iadd__(self, s: Optional[str]) -> QString:
    """
    Calls Qt's 'QString &QString::operator+=(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator+=

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QString &QString::operator+=(const char *s)
    self.uglySide.call('ritual_ZN7QStringpLEPKc', self._bytesOf(s))
    return self

  @overload(QByteArray)
  def __iadd__(self, s: QByteArray) -> QString:
    """
    Calls Qt's 'QString &QString::operator+=(const QByteArray &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#operator+=

    Parameters
    ----------

    s : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QString &QString::operator+=(const QByteArray &s)
    self.uglySide.call(
        'ritual_ZN7QStringpLERK10QByteArray', self._valueOf(s),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QString::QString()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString
    """
    #  QString::QString()
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1Ev',
    ))

  @overload(QChar)
  def __init__(self, ch: QChar) -> None:
    """
    Calls Qt's 'QString::QString(QChar ch)' at once, as C++ does: a text of
    one letter. Written by hand on 2026-12-17: the letter went to the form
    below, which read on past it.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  QString::QString(QChar ch)
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1E5QChar', self._valueOf(ch),
    ))
    self._getUglySide()

  @overload(NoneType)
  @overload(QChar, int)
  @overload(NoneType, int)
  def __init__(self, unicode: Optional[QChar], size: int = -1) -> None:
    """
    Calls Qt's 'QString::QString(const QChar *unicode, qsizetype size)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

    Parameters
    ----------

    unicode : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QString::QString(const QChar *unicode, qsizetype size)
    from . import QChar as letters
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1EPK5QCharx',
        letters._oneAt(unicode, size), size,
    ))
    self._getUglySide()

  @overload(int, QChar)
  def __init__(self, size: int, c: QChar) -> None:
    """
    Calls Qt's 'QString::QString(qsizetype size, QChar c)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

    Parameters
    ----------

    size : int
      Passed on as it is.

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString::QString(qsizetype size, QChar c)
    self._roomFor(size, 2, 'QString::QString')
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1Ex5QChar', size, self._valueOf(c),
    ))
    self._getUglySide()

  @overload(QLatin1String)
  def __init__(self, latin1: QLatin1String) -> None:
    """
    Calls Qt's 'QString::QString(QLatin1StringView latin1)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

    Parameters
    ----------

    latin1 : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QString::QString(QLatin1StringView latin1)
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1E13QLatin1String',
        self._valueOf(latin1),
    ))
    self._getUglySide()

  @overload(str)
  def __init__(self, sv: str) -> None:
    """
    Notes what was given, for Qt's 'QString::QString(QStringView sv)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

    Parameters
    ----------

    sv : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QString::QString(QStringView sv)
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1E11QStringView', sv,
    ))

  @overload(QByteArray)
  def __init__(self, a: QByteArray) -> None:
    """
    Calls Qt's 'QString::QString(const QByteArray &a)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QString::QString(const QByteArray &a)
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1ERK10QByteArray', self._valueOf(a),
    ))
    self._getUglySide()

  @overload(int, Qt.Initialization)
  def __init__(self, size: int, a1: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's 'QString::QString(qsizetype size,
    Qt::Initialization a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#QString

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
    #  QString::QString(qsizetype size, Qt::Initialization a1)
    self._roomFor(size, 2, 'QString::QString')
    self._noteCreation(QString, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QStringC1ExN2Qt14InitializationE',
        size, a1.value,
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

  @overload(str)
  def swap(self, other: str) -> str:
    """
    Calls Qt's 'void QString::swap(QString &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#swap

    Parameters
    ----------

    other : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    str
      What Qt left in 'other', in that order.
    """
    #  void QString::swap(QString &other)
    other = Rituals.holdText(other)
    self.uglySide.call('ritual_ZN7QString4swapERS_', other)
    return Rituals.releaseText(other)

  @overload(int)
  def resize(self, size: int) -> None:
    """
    Calls Qt's 'void QString::resize(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#resize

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
    #  void QString::resize(qsizetype size)
    self._roomFor(size, 2, 'QString::resize')
    self.uglySide.call('ritual_ZN7QString6resizeEx', size)

  @overload(int, QChar)
  def resize(self, size: int, fillChar: QChar) -> None:
    """
    Calls Qt's 'void QString::resize(qsizetype size, QChar fillChar)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#resize

    Parameters
    ----------

    size : int
      Passed on as it is.

    fillChar : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  void QString::resize(qsizetype size, QChar fillChar)
    self._roomFor(size, 2, 'QString::resize')
    self.uglySide.call(
        'ritual_ZN7QString6resizeEx5QChar', size, self._valueOf(fillChar),
    )

  @overload(int)
  def resizeForOverwrite(self, size: int) -> None:
    """
    Calls Qt's 'void QString::resizeForOverwrite(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#resizeForOverwrite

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
    #  void QString::resizeForOverwrite(qsizetype size)
    self._roomFor(size, 2, 'QString::resizeForOverwrite')
    self.uglySide.call('ritual_ZN7QString18resizeForOverwriteEx', size)

  @overload(QChar)
  @overload(QChar, int)
  def fill(self, c: QChar, size: int = -1) -> str:
    """
    Calls Qt's 'QString &QString::fill(QChar c, qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fill

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::fill(QChar c, qsizetype size)
    self._roomFor(size, 2, 'QString::fill')
    address = self.uglySide.call(
        'ritual_ZN7QString4fillE5QCharx', self._valueOf(c), size,
    )
    return Rituals.takeText(address)

  @overload(int)
  def truncate(self, pos: int) -> None:
    """
    Calls Qt's 'void QString::truncate(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#truncate

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  void QString::truncate(qsizetype pos)
    self.uglySide.call('ritual_ZN7QString8truncateEx', pos)

  @overload(int)
  def chop(self, n: int) -> None:
    """
    Calls Qt's 'void QString::chop(qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#chop

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QString::chop(qsizetype n)
    self.uglySide.call('ritual_ZN7QString4chopEx', n)

  @overload(int)
  def slice(self, pos: int) -> str:
    """
    Calls Qt's 'QString &QString::slice(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString &QString::slice(qsizetype pos)
    self._checkPart(pos, 0, self.size())
    address = self.uglySide.call('ritual_ZN7QString5sliceEx', pos)
    return Rituals.takeText(address)

  @overload(int, int)
  def slice(self, pos: int, n: int) -> str:
    """
    Calls Qt's 'QString &QString::slice(qsizetype pos, qsizetype n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#slice

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    IndexError
      The text has no such piece. Qt itself does not look.
    """
    #  QString &QString::slice(qsizetype pos, qsizetype n)
    self._checkPart(pos, n, self.size())
    address = self.uglySide.call('ritual_ZN7QString5sliceExx', pos, n)
    return Rituals.takeText(address)

  @overload(int)
  def reserve(self, size: int) -> None:
    """
    Calls Qt's 'void QString::reserve(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#reserve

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
    #  void QString::reserve(qsizetype size)
    self._roomFor(size, 2, 'QString::reserve')
    self.uglySide.call('ritual_ZN7QString7reserveEx', size)

  def squeeze(self) -> None:
    """
    Calls Qt's 'void QString::squeeze()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#squeeze
    """
    #  void QString::squeeze()
    self.uglySide.call('ritual_ZN7QString7squeezeEv')

  def data(self) -> Optional[QChar]:
    """
    Calls Qt's 'QChar *QString::data()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#data

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChar *QString::data()
    address = self.uglySide.call('ritual_ZN7QString4dataEv')
    return QChar._cuteAt(address)

  def detach(self) -> None:
    """
    Calls Qt's 'void QString::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#detach
    """
    #  void QString::detach()
    self.uglySide.call('ritual_ZN7QString6detachEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QString::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#clear
    """
    #  void QString::clear()
    self.uglySide.call('ritual_ZN7QString5clearEv')

  @overload(int, QChar)
  def insert(self, i: int, c: QChar) -> str:
    """
    Calls Qt's 'QString &QString::insert(qsizetype i, QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::insert(qsizetype i, QChar c)
    self._roomFor(i, 2, 'QString::insert')
    address = self.uglySide.call(
        'ritual_ZN7QString6insertEx5QChar', i, self._valueOf(c),
    )
    return Rituals.takeText(address)

  @overload(int, QChar, int)
  @overload(int, NoneType, int)
  def insert(self, i: int, uc: Optional[QChar], len: int) -> str:
    """
    Calls Qt's 'QString &QString::insert(qsizetype i, const QChar *uc,
    qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    uc : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::insert(qsizetype i, const QChar *uc, qsizetype len)
    self._roomFor(i, 2, 'QString::insert')
    from . import QChar as letters
    address = self.uglySide.call(
        'ritual_ZN7QString6insertExPK5QCharx', i, letters._oneAt(uc, len),
        len,
    )
    return Rituals.takeText(address)

  @overload(int, str)
  def insert(self, i: int, s: str) -> str:
    """
    Calls Qt's 'QString &QString::insert(qsizetype i, const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::insert(qsizetype i, const QString &s)
    self._roomFor(i, 2, 'QString::insert')
    address = self.uglySide.call('ritual_ZN7QString6insertExRKS_', i, s)
    return Rituals.takeText(address)

  @overload(int, QLatin1String)
  def insert(self, i: int, s: QLatin1String) -> str:
    """
    Calls Qt's 'QString &QString::insert(qsizetype i, QLatin1StringView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::insert(qsizetype i, QLatin1StringView s)
    self._roomFor(i, 2, 'QString::insert')
    address = self.uglySide.call(
        'ritual_ZN7QString6insertEx13QLatin1String', i, self._valueOf(s),
    )
    return Rituals.takeText(address)

  @overload(int, NoneType)
  def insert(self, i: int, s: Optional[str]) -> str:
    """
    Calls Qt's 'QString &QString::insert(qsizetype i, const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::insert(qsizetype i, const char *s)
    self._roomFor(i, 2, 'QString::insert')
    address = self.uglySide.call(
        'ritual_ZN7QString6insertExPKc', i, self._bytesOf(s),
    )
    return Rituals.takeText(address)

  @overload(int, QByteArray)
  def insert(self, i: int, s: QByteArray) -> str:
    """
    Calls Qt's 'QString &QString::insert(qsizetype i, const QByteArray &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#insert

    Parameters
    ----------

    i : int
      Passed on as it is.

    s : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::insert(qsizetype i, const QByteArray &s)
    self._roomFor(i, 2, 'QString::insert')
    address = self.uglySide.call(
        'ritual_ZN7QString6insertExRK10QByteArray', i, self._valueOf(s),
    )
    return Rituals.takeText(address)

  @overload(QChar)
  def append(self, c: QChar) -> str:
    """
    Calls Qt's 'QString &QString::append(QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#append

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::append(QChar c)
    address = self.uglySide.call(
        'ritual_ZN7QString6appendE5QChar', self._valueOf(c),
    )
    return Rituals.takeText(address)

  @overload(QChar, int)
  @overload(NoneType, int)
  def append(self, uc: Optional[QChar], len: int) -> str:
    """
    Calls Qt's 'QString &QString::append(const QChar *uc, qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#append

    Parameters
    ----------

    uc : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::append(const QChar *uc, qsizetype len)
    from . import QChar as letters
    address = self.uglySide.call(
        'ritual_ZN7QString6appendEPK5QCharx', letters._oneAt(uc, len), len,
    )
    return Rituals.takeText(address)

  @overload(str)
  def append(self, s: str) -> str:
    """
    Calls Qt's 'QString &QString::append(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#append

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::append(const QString &s)
    address = self.uglySide.call('ritual_ZN7QString6appendERKS_', s)
    return Rituals.takeText(address)

  @overload(QLatin1String)
  def append(self, s: QLatin1String) -> str:
    """
    Calls Qt's 'QString &QString::append(QLatin1StringView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#append

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::append(QLatin1StringView s)
    address = self.uglySide.call(
        'ritual_ZN7QString6appendE13QLatin1String', self._valueOf(s),
    )
    return Rituals.takeText(address)

  @overload(NoneType)
  def append(self, s: Optional[str]) -> str:
    """
    Calls Qt's 'QString &QString::append(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#append

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::append(const char *s)
    address = self.uglySide.call(
        'ritual_ZN7QString6appendEPKc', self._bytesOf(s),
    )
    return Rituals.takeText(address)

  @overload(QByteArray)
  def append(self, s: QByteArray) -> str:
    """
    Calls Qt's 'QString &QString::append(const QByteArray &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#append

    Parameters
    ----------

    s : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::append(const QByteArray &s)
    address = self.uglySide.call(
        'ritual_ZN7QString6appendERK10QByteArray', self._valueOf(s),
    )
    return Rituals.takeText(address)

  @overload(QChar)
  def prepend(self, c: QChar) -> str:
    """
    Calls Qt's 'QString &QString::prepend(QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#prepend

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::prepend(QChar c)
    address = self.uglySide.call(
        'ritual_ZN7QString7prependE5QChar', self._valueOf(c),
    )
    return Rituals.takeText(address)

  @overload(QChar, int)
  @overload(NoneType, int)
  def prepend(self, uc: Optional[QChar], len: int) -> str:
    """
    Calls Qt's 'QString &QString::prepend(const QChar *uc, qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#prepend

    Parameters
    ----------

    uc : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::prepend(const QChar *uc, qsizetype len)
    from . import QChar as letters
    address = self.uglySide.call(
        'ritual_ZN7QString7prependEPK5QCharx', letters._oneAt(uc, len), len,
    )
    return Rituals.takeText(address)

  @overload(str)
  def prepend(self, s: str) -> str:
    """
    Calls Qt's 'QString &QString::prepend(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#prepend

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::prepend(const QString &s)
    address = self.uglySide.call('ritual_ZN7QString7prependERKS_', s)
    return Rituals.takeText(address)

  @overload(QLatin1String)
  def prepend(self, s: QLatin1String) -> str:
    """
    Calls Qt's 'QString &QString::prepend(QLatin1StringView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#prepend

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::prepend(QLatin1StringView s)
    address = self.uglySide.call(
        'ritual_ZN7QString7prependE13QLatin1String', self._valueOf(s),
    )
    return Rituals.takeText(address)

  @overload(NoneType)
  def prepend(self, s: Optional[str]) -> str:
    """
    Calls Qt's 'QString &QString::prepend(const char *s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#prepend

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::prepend(const char *s)
    address = self.uglySide.call(
        'ritual_ZN7QString7prependEPKc', self._bytesOf(s),
    )
    return Rituals.takeText(address)

  @overload(QByteArray)
  def prepend(self, s: QByteArray) -> str:
    """
    Calls Qt's 'QString &QString::prepend(const QByteArray &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#prepend

    Parameters
    ----------

    s : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::prepend(const QByteArray &s)
    address = self.uglySide.call(
        'ritual_ZN7QString7prependERK10QByteArray', self._valueOf(s),
    )
    return Rituals.takeText(address)

  @overload(str)
  def assign(self, s: str) -> str:
    """
    Calls Qt's 'QString &QString::assign(QAnyStringView s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#assign

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::assign(QAnyStringView s)
    address = self.uglySide.call(
        'ritual_ZN7QString6assignE14QAnyStringView', s,
    )
    return Rituals.takeText(address)

  @overload(int, QChar)
  def assign(self, n: int, c: QChar) -> str:
    """
    Calls Qt's 'QString &QString::assign(qsizetype n, QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#assign

    Parameters
    ----------

    n : int
      Passed on as it is.

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QString &QString::assign(qsizetype n, QChar c)
    self._roomFor(n, 2, 'QString::assign')
    address = self.uglySide.call(
        'ritual_ZN7QString6assignEx5QChar', n, self._valueOf(c),
    )
    return Rituals.takeText(address)

  @overload(object)
  def assign(self, first: Any) -> str:
    """
    Makes this text what a row of single bytes says in UTF-8, as Qt's
    template 'QString &QString::assign<InputIterator>(InputIterator first,
    InputIterator last)' for iterators giving single bytes: the pair of
    iterators of C++ is one iterable of Python, which ends by itself, as
    'assign([104, 105])'. Written by hand: the bytes are gathered and
    checked in Python, and a ritual written by hand runs Qt's template over
    them, one byte at a time.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#assign

    Parameters
    ----------

    first : Any
      A bytes, a bytearray, a cute QByteArray, a list, a generator or any
      other iterable of Python but a str, giving single bytes and nothing
      else. A single byte is an int from 0 to 255, as going through bytes
      gives it, a 'quint8', or a str of one letter up to U+00FF, which is
      C++'s 'char' as going through a cute QByteArray gives it. An empty
      iterable leaves the text empty. Bytes that are no UTF-8 give U+FFFD,
      and a letter cut short at the end gives nothing, as Qt's decoder has
      it when it is handed one byte at a time. A str goes to the form
      taking text.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    TypeError
      'first' is no iterable ('TypeException'); or it gives something that
      is no single byte: a bool, a float, a bytes, a member of an enum, a
      sized number wider than 8 bits. Qt's template refuses each as it is
      compiled.

    OverflowError
      It gives an int that is not from 0 to 255.

    ValueError
      It gives a str that is not one letter, or a letter beyond U+00FF.

    Nothing reaches C++ then, and the text stays as it was.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing these in.
    from collections.abc import Iterable
    from worktoy.waitaminute import TypeException
    try:
      iterator = iter(first)
    except TypeError as typeError:
      raise TypeException('first', first, Iterable) from typeError
    data = bytes(
        QString._findChar8(index, unit)
        for index, unit in enumerate(iterator))
    #  QString &QString::assign<InputIterator>(InputIterator first,
    #      InputIterator last)
    self.uglySide.call(
        'ritual_cute_string_assign_char8', data, len(data),
    )
    return Rituals.takeText(self._valueOf(self, 'QString'))

  @overload(int, int)
  def remove(self, i: int, len: int) -> str:
    """
    Calls Qt's 'QString &QString::remove(qsizetype i, qsizetype len)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#remove

    Parameters
    ----------

    i : int
      Passed on as it is.

    len : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::remove(qsizetype i, qsizetype len)
    address = self.uglySide.call('ritual_ZN7QString6removeExx', i, len)
    return Rituals.takeText(address)

  @overload(QChar)
  @overload(QChar, Qt.CaseSensitivity)
  def remove(
      self,
      c: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::remove(QChar c, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#remove

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::remove(QChar c, Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString6removeE5QCharN2Qt15CaseSensitivityE',
        self._valueOf(c), cs.value,
    )
    return Rituals.takeText(address)

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.CaseSensitivity)
  def remove(
      self,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::remove(QLatin1StringView s,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#remove

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::remove(QLatin1StringView s, Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString6removeE13QLatin1StringN2Qt15CaseSensitivityE',
        self._valueOf(s), cs.value,
    )
    return Rituals.takeText(address)

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def remove(
      self,
      s: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::remove(const QString &s,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#remove

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::remove(const QString &s, Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString6removeERKS_N2Qt15CaseSensitivityE', s, cs.value,
    )
    return Rituals.takeText(address)

  @overload(QRegularExpression)
  def remove(self, re: QRegularExpression) -> str:
    """
    Calls Qt's 'QString &QString::remove(const QRegularExpression &re)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#remove

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::remove(const QRegularExpression &re)
    address = self.uglySide.call(
        'ritual_ZN7QString6removeERK18QRegularExpression', self._valueOf(re),
    )
    return Rituals.takeText(address)

  @overload(int)
  def removeAt(self, pos: int) -> str:
    """
    Calls Qt's 'QString &QString::removeAt(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#removeAt

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::removeAt(qsizetype pos)
    address = self.uglySide.call('ritual_ZN7QString8removeAtEx', pos)
    return Rituals.takeText(address)

  def removeFirst(self) -> str:
    """
    Calls Qt's 'QString &QString::removeFirst()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#removeFirst

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::removeFirst()
    address = self.uglySide.call('ritual_ZN7QString11removeFirstEv')
    return Rituals.takeText(address)

  def removeLast(self) -> str:
    """
    Calls Qt's 'QString &QString::removeLast()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#removeLast

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::removeLast()
    address = self.uglySide.call('ritual_ZN7QString10removeLastEv')
    return Rituals.takeText(address)

  @overload(int, int, QChar)
  def replace(self, i: int, len: int, after: QChar) -> str:
    """
    Calls Qt's 'QString &QString::replace(qsizetype i, qsizetype len, QChar
    after)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    i : int
      Passed on as it is.

    len : int
      Passed on as it is.

    after : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    ValueError
      'len' is below 0, which Qt does not take.
    """
    #  QString &QString::replace(qsizetype i, qsizetype len, QChar after)
    if len < 0:
      #  Qt says the count "must not be negative", and does not look: one
      #  far below 0 asks for room past what there is.
      infoSpec = "Qt's 'QString::replace' takes no count below 0: %d."
      raise ValueError(infoSpec % len)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceExx5QChar', i, len, self._valueOf(after),
    )
    return Rituals.takeText(address)

  @overload(int, int, QChar, int)
  @overload(int, int, NoneType, int)
  def replace(self, i: int, len: int, s: Optional[QChar], slen: int) -> str:
    """
    Calls Qt's 'QString &QString::replace(qsizetype i, qsizetype len, const
    QChar *s, qsizetype slen)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    i : int
      Passed on as it is.

    len : int
      Passed on as it is.

    s : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slen : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    ValueError
      'len' is below 0, which Qt does not take.
    """
    #  QString &QString::replace(qsizetype i, qsizetype len, const QChar *s,
    #      qsizetype slen)
    if len < 0:
      #  Qt says the count "must not be negative", and does not look: one
      #  far below 0 asks for room past what there is.
      infoSpec = "Qt's 'QString::replace' takes no count below 0: %d."
      raise ValueError(infoSpec % len)
    from . import QChar as letters
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceExxPK5QCharx',
        i, len, letters._oneAt(s, slen), slen,
    )
    return Rituals.takeText(address)

  @overload(int, int, str)
  def replace(self, i: int, len: int, after: str) -> str:
    """
    Calls Qt's 'QString &QString::replace(qsizetype i, qsizetype len, const
    QString &after)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    i : int
      Passed on as it is.

    len : int
      Passed on as it is.

    after : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    ValueError
      'len' is below 0, which Qt does not take.
    """
    #  QString &QString::replace(qsizetype i, qsizetype len, const QString
    #      &after)
    if len < 0:
      #  Qt says the count "must not be negative", and does not look: one
      #  far below 0 asks for room past what there is.
      infoSpec = "Qt's 'QString::replace' takes no count below 0: %d."
      raise ValueError(infoSpec % len)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceExxRKS_', i, len, after,
    )
    return Rituals.takeText(address)

  @overload(QChar, QChar)
  @overload(QChar, QChar, Qt.CaseSensitivity)
  def replace(
      self,
      before: QChar,
      after: QChar,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(QChar before, QChar after,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    before : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    after : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(QChar before, QChar after,
    #      Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceE5QCharS0_N2Qt15CaseSensitivityE',
        self._valueOf(before), self._valueOf(after), cs.value,
    )
    return Rituals.takeText(address)

  @overload(QChar, int, QChar, int)
  @overload(QChar, int, NoneType, int)
  @overload(NoneType, int, QChar, int)
  @overload(NoneType, int, NoneType, int)
  @overload(QChar, int, QChar, int, Qt.CaseSensitivity)
  @overload(QChar, int, NoneType, int, Qt.CaseSensitivity)
  @overload(NoneType, int, QChar, int, Qt.CaseSensitivity)
  @overload(NoneType, int, NoneType, int, Qt.CaseSensitivity)
  def replace(
      self,
      before: Optional[QChar],
      blen: int,
      after: Optional[QChar],
      alen: int,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(const QChar *before, qsizetype
    blen, const QChar *after, qsizetype alen, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    before : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    blen : int
      Passed on as it is.

    after : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    alen : int
      Passed on as it is.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(const QChar *before, qsizetype blen, const
    #      QChar *after, qsizetype alen, Qt::CaseSensitivity cs)
    from . import QChar as letters
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceEPK5QCharxS2_xN2Qt15CaseSensitivityE',
        letters._oneAt(before, blen), blen,
        letters._oneAt(after, alen), alen,
        cs.value,
    )
    return Rituals.takeText(address)

  @overload(QLatin1String, QLatin1String)
  @overload(QLatin1String, QLatin1String, Qt.CaseSensitivity)
  def replace(
      self,
      before: QLatin1String,
      after: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(QLatin1StringView before,
    QLatin1StringView after, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    before : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    after : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(QLatin1StringView before, QLatin1StringView
    #      after, Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceE13QLatin1StringS0_N2Qt15CaseSensitivityE',
        self._valueOf(before), self._valueOf(after), cs.value,
    )
    return Rituals.takeText(address)

  @overload(QLatin1String, str)
  @overload(QLatin1String, str, Qt.CaseSensitivity)
  def replace(
      self,
      before: QLatin1String,
      after: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(QLatin1StringView before, const
    QString &after, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    before : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    after : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(QLatin1StringView before, const QString
    #      &after, Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceE13QLatin1StringRKS_N2Qt15CaseSensitivity'
        'E',
        self._valueOf(before), after, cs.value,
    )
    return Rituals.takeText(address)

  @overload(str, QLatin1String)
  @overload(str, QLatin1String, Qt.CaseSensitivity)
  def replace(
      self,
      before: str,
      after: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(const QString &before,
    QLatin1StringView after, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    before : str
      Passed on as it is: a QString is made of it for the call.

    after : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(const QString &before, QLatin1StringView
    #      after, Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceERKS_13QLatin1StringN2Qt15CaseSensitivity'
        'E',
        before, self._valueOf(after), cs.value,
    )
    return Rituals.takeText(address)

  @overload(str, str)
  @overload(str, str, Qt.CaseSensitivity)
  def replace(
      self,
      before: str,
      after: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(const QString &before, const
    QString &after, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    before : str
      Passed on as it is: a QString is made of it for the call.

    after : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(const QString &before, const QString &after,
    #      Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceERKS_S1_N2Qt15CaseSensitivityE',
        before, after, cs.value,
    )
    return Rituals.takeText(address)

  @overload(QChar, str)
  @overload(QChar, str, Qt.CaseSensitivity)
  def replace(
      self,
      c: QChar,
      after: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(QChar c, const QString &after,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    after : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(QChar c, const QString &after,
    #      Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceE5QCharRKS_N2Qt15CaseSensitivityE',
        self._valueOf(c), after, cs.value,
    )
    return Rituals.takeText(address)

  @overload(QChar, QLatin1String)
  @overload(QChar, QLatin1String, Qt.CaseSensitivity)
  def replace(
      self,
      c: QChar,
      after: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> str:
    """
    Calls Qt's 'QString &QString::replace(QChar c, QLatin1StringView after,
    Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    after : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(QChar c, QLatin1StringView after,
    #      Qt::CaseSensitivity cs)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceE5QChar13QLatin1StringN2Qt15CaseSensitivi'
        'tyE',
        self._valueOf(c), self._valueOf(after), cs.value,
    )
    return Rituals.takeText(address)

  @overload(QRegularExpression, str)
  def replace(self, re: QRegularExpression, after: str) -> str:
    """
    Calls Qt's 'QString &QString::replace(const QRegularExpression &re, const
    QString &after)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#replace

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.

    after : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::replace(const QRegularExpression &re, const QString
    #      &after)
    address = self.uglySide.call(
        'ritual_ZN7QString7replaceERK18QRegularExpressionRKS_',
        self._valueOf(re), after,
    )
    return Rituals.takeText(address)

  def nullTerminate(self) -> str:
    """
    Calls Qt's 'QString &QString::nullTerminate()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#nullTerminate

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.
    """
    #  QString &QString::nullTerminate()
    address = self.uglySide.call('ritual_ZN7QString13nullTerminateEv')
    return Rituals.takeText(address)

  def begin(self) -> Optional[QChar]:
    """
    Calls Qt's 'iterator QString::begin()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#begin

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  iterator QString::begin()
    address = self.uglySide.call('ritual_ZN7QString5beginEv')
    return QChar._cuteAt(address)

  def end(self) -> Optional[QChar]:
    """
    Calls Qt's 'iterator QString::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#end

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  iterator QString::end()
    address = self.uglySide.call('ritual_ZN7QString3endEv')
    return QChar._cuteAt(address)

  @overload(QChar)
  def push_back(self, c: QChar) -> None:
    """
    Calls Qt's 'void QString::push_back(QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#push_back

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QString::push_back(QChar c)
    self.uglySide.call(
        'ritual_ZN7QString9push_backE5QChar', self._valueOf(c),
    )

  @overload(str)
  def push_back(self, s: str) -> None:
    """
    Calls Qt's 'void QString::push_back(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#push_back

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QString::push_back(const QString &s)
    self.uglySide.call('ritual_ZN7QString9push_backERKS_', s)

  @overload(QChar)
  def push_front(self, c: QChar) -> None:
    """
    Calls Qt's 'void QString::push_front(QChar c)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#push_front

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QString::push_front(QChar c)
    self.uglySide.call(
        'ritual_ZN7QString10push_frontE5QChar', self._valueOf(c),
    )

  @overload(str)
  def push_front(self, s: str) -> None:
    """
    Calls Qt's 'void QString::push_front(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#push_front

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QString::push_front(const QString &s)
    self.uglySide.call('ritual_ZN7QString10push_frontERKS_', s)

  def shrink_to_fit(self) -> None:
    """
    Calls Qt's 'void QString::shrink_to_fit()'.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#shrink_to_fit
    """
    #  void QString::shrink_to_fit()
    self.uglySide.call('ritual_ZN7QString13shrink_to_fitEv')

  @overload(int)
  @overload(int, int)
  def erase(self, first: int, last: Optional[int] = None) -> int:
    """
    Does what Qt's 'iterator QString::erase(const_iterator it)' and 'iterator
    QString::erase(const_iterator first, const_iterator last)' do, with
    places in the text for the iterators of C++, which are addresses inside
    of it: 'erase(0)' for 'erase(begin())', and 'erase(1, 3)' for the letters
    at 1 and 2. It calls Qt's 'remove', as Qt's own lines do. Written by hand
    on 2026-12-22: any QChar was taken here, whose address lies in no text.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#erase

    Parameters
    ----------

    first : int
      The place of the first letter to erase, 0 for the first of all.

    last : Optional[int]
      The place after the last letter to erase, at most 'size()'. May be left
      out: one letter is then erased.

    Returns
    -------

    int
      The place of the letter that came after what was erased, where C++
      gives an iterator to it: 'size()' where nothing came after it.

    Raises
    ------

    IndexError
      The text has no such place, or 'last' is before 'first'.
    """
    size = self.size()
    if last is None:
      last = self._placeAt(first, size) + 1
    elif not 0 <= first <= last <= size:
      infoSpec = """This 'QString' holds %d and has no piece from %d to
      %d."""
      info = infoSpec % (size, first, last)
      raise IndexError(' '.join(info.split()))
    QString.remove(self, first, last - first)
    return first

  @overload(int)
  @overload(int, int)
  @overload(int, int, int)
  @overload(int, int, int, QChar)
  @overload(CuteNum)
  @overload(CuteNum, int)
  @overload(CuteNum, int, int)
  @overload(CuteNum, int, int, QChar)
  @overload(CuteFlags)
  @overload(CuteFlags, int)
  @overload(CuteFlags, int, int)
  @overload(CuteFlags, int, int, QChar)
  def arg(
      self,
      a: Union[int, CuteNum, CuteFlags],
      fieldWidth: int = 0,
      base: int = 10,
      fillChar: Optional[QChar] = None,
  ) -> str:
    """
    Gives a copy of this text with its lowest numbered place marker, as
    '%1', replaced by a whole number, as Qt's template 'QString
    QString::arg<T>(T a, int fieldWidth, int base, QChar fillChar) const'
    for whole numbers. Written by hand: the type is that of the number
    given, as C++ takes it from the argument, and it decides whether Qt
    writes the number with a sign or without one:

    - An int is C++'s 'int', written with a sign, by the ritual of the
      template for 'int'. One that C++'s 'int' cannot hold is the wider
      number with a sign C++ has there, a 'qlonglong'.
    - A bool is C++'s 'bool', written as 1 or 0, by the ritual of the
      template for 'bool'.
    - One of cutienator's sized numbers is written with a sign, as
      'qint64', or without one, as 'quint64', by the ritual of the
      template for 'qlonglong' or for 'qulonglong'.
    - A member of an enum of Qt, or a value of a flags enum, is written as
      its number, by one of those two as well. C++ refuses a member of a
      scoped enum ('enum class'), and so does this.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#arg

    Parameters
    ----------

    a : Union[int, CuteNum, CuteFlags]
      The whole number.

    fieldWidth : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    base : int
      The base the number is written in, from 2 to 36, passed on as it is.
      May be left out, as in Qt: it is then 10.

    fillChar : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: it is then a space.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    TypeError
      'a' is a member of a scoped enum.

    OverflowError
      'a' is an int that no 'qlonglong' holds, or the number of a member
      that 64 bits do not hold.

    ValueError
      'base' is not from 2 to 36, which Qt asks for.

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    ritualName, number = QString._findWholeArg(a)
    if not 2 <= base <= 36:
      #  Qt says the base "must be between 2 and 36" and checks nothing:
      #  with 0 or 1 its writing of the digits ends the program.
      infoSpec = """Qt's 'QString::arg' writes a whole number in a base
      from 2 to 36, not %d."""
      raise ValueError(' '.join((infoSpec % base).split()))
    self._roomFor(abs(fieldWidth), 2, 'QString::arg')
    fill = QChar(0x20, 0) if fillChar is None else fillChar
    #  QString QString::arg<T>(T a, int fieldWidth, int base, QChar
    #      fillChar) const
    return self.uglySide.call(
        ritualName, number, fieldWidth, base, self._valueOf(fill),
    )

  @overload(float)
  @overload(float, int)
  @overload(float, int, str)
  @overload(float, int, char, int)
  @overload(float, int, char, int, QChar)
  def arg(
      self,
      a: float,
      fieldWidth: int = 0,
      format: Union[str, int, bytes] = 'g',
      precision: int = -1,
      fillChar: Optional[QChar] = None,
  ) -> str:
    """
    Gives a copy of this text with its lowest numbered place marker, as
    '%1', replaced by a number with a fraction, as Qt's template 'QString
    QString::arg<T>(T a, int fieldWidth, char format, int precision, QChar
    fillChar) const': 'QString('%1 m').arg(2.5, 0, 'f', 2)' is '2.50 m'.
    Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#arg-3

    Parameters
    ----------

    a : float
      The number.

    fieldWidth : int
      The least number of letters, filled up in front, or behind where it is
      below 0. May be left out, as in Qt: it is then 0.

    format : Union[str, int, bytes]
      One letter, 'e', 'E', 'f', 'F', 'g' or 'G', as in Qt's
      'QString.number', or its number or its byte. A number is taken only
      with a precision after it: without one it would be the base of a whole
      number. May be left out, as in Qt: it is then 'g'.

    precision : int
      The number of digits, as the format counts them. May be left out, as
      in Qt: it is then -1, for which Qt writes six.

    fillChar : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: it is then a space.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    ValueError
      'format' is none of those six letters.

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.

    OverflowError
      'precision' is so near the largest int that Qt's count of the digits
      overflows.
    """
    letter = char.byteOf('format', format)
    if letter not in b'eEfFgG':
      infoSpec = """Qt's 'QString::arg' writes a number with a fraction in
      one of the formats 'e', 'E', 'f', 'F', 'g' and 'G', not %r."""
      raise ValueError(' '.join((infoSpec % format).split()))
    self._roomFor(abs(fieldWidth), 2, 'QString::arg')
    self._digitsFor(precision, 'QString::arg')
    fill = QChar(0x20, 0) if fillChar is None else fillChar
    #  QString QString::arg<double>(double a, int fieldWidth, char format,
    #      int precision, QChar fillChar) const
    return self.uglySide.call(
        'ritual_ZNK7QString3argIdLb1EEES_T_ici5QChar',
        a, fieldWidth, letter, precision, self._valueOf(fill),
    )

  @overload(float, int, int)
  @overload(float, int, int, QChar)
  def arg(self, a: float, *__: object) -> Never:
    """
    Refuses a base for a number with a fraction, which is no whole number to
    Qt even where it is one, as 2.0: what stands there is the format, as
    'f'. Written by hand.
    """
    infoSpec = """Qt's 'QString::arg' writes a whole number in a base, and
    %r is a number with a fraction: hand over 'int(%r)', or a format, as
    'f', in the place of the base."""
    raise TypeError(' '.join((infoSpec % (a, a)).split()))

  @overload(str)
  @overload(str, int)
  @overload(str, int, QChar)
  def arg(
      self,
      a: str,
      fieldWidth: int = 0,
      fillChar: Optional[QChar] = None,
  ) -> str:
    """
    Gives a copy of this text with its lowest numbered place marker, as
    '%1', replaced by a text, as Qt's template 'QString QString::arg<T>(const
    T &a, int fieldWidth, QChar fillChar) const'. Written by hand on
    2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#arg-1

    Parameters
    ----------

    a : str
      The text.

    fieldWidth : int
      The least number of letters, filled up in front, or behind where it is
      below 0. May be left out, as in Qt: it is then 0.

    fillChar : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: it is then a space.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    self._roomFor(abs(fieldWidth), 2, 'QString::arg')
    fill = QChar(0x20, 0) if fillChar is None else fillChar
    #  QString QString::arg<QString>(const QString &a, int fieldWidth,
    #      QChar fillChar) const
    return self.uglySide.call(
        'ritual_ZNK7QString3argIS_Lb1EEES_RKT_i5QChar',
        a, fieldWidth, self._valueOf(fill),
    )

  @overload(str, str)
  @overload(str, str, ARGS[str])
  def arg(self, *args: str) -> str:
    """
    Gives a copy of this text with its place markers replaced by several
    texts in one go, as Qt's template 'QString QString::arg<Args...>(Args
    &&...args) const': a '%1' inside of one of them stays as it is, where
    'arg' called again and again would replace it. See 'QStringView.arg',
    which Qt's template hands them to. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#arg

    Parameters
    ----------

    *args : str
      The texts: the first replaces every marker of the lowest number, the
      second every one of the next.

    Returns
    -------

    str
      The text Qt gave back.
    """
    from . import QAnyStringView
    return QAnyStringView._argToQStringDispatch(
        'QString::arg', self, args)

  @overload(complex)
  @overload(complex, int)
  @overload(complex, int, int)
  @overload(complex, int, int, QChar)
  def arg(self, a: complex, *__: object) -> Never:
    """
    Refuses a complex number, also one that is a whole number, as 3+0j:
    none of Qt's templates of 'QString::arg' takes one, and the cute
    function for whole numbers would write it as the int 3. Written by
    hand.
    """
    infoSpec = """Qt's 'QString::arg' takes a whole number, a number
    with a fraction or text, not a 'complex'."""
    raise TypeError(' '.join(infoSpec.split()))

  @staticmethod
  def _findWholeArg(a: Any) -> Tuple[str, Any]:
    """Gives the ritual a whole number goes to in Qt's template of 'arg'
    for whole numbers, and the number as that ritual takes it: the ritual
    of the template for 'int' or for 'bool', or the one of Qt's
    template for a whole number with a sign ('qlonglong') or without
    ('qulonglong'): Qt's template hands a whole number of every other
    type to its private 'arg_impl' as one of these two, and the public
    template of these two does the same. Written by hand (on the
    instances for 'qlonglong' and 'qulonglong' since 2026-12-08).

    Raises
    ------

    TypeError
      'a' is a member of a scoped enum, which Qt's template refuses.

    OverflowError
      'a' is an int that no 'qlonglong' holds, or the number of a member
      that 64 bits do not hold.
    """
    from ..cute import CuteNumber
    #  QString QString::arg<qlonglong>(...) and arg<qulonglong>(...) const
    signedRitual = 'ritual_ZNK7QString3argIxLb1EEES_T_ii5QChar'
    unsignedRitual = 'ritual_ZNK7QString3argIyLb1EEES_T_ii5QChar'
    if isinstance(a, (CuteNum, CuteFlags)):
      if type(a).isScoped():
        infoSpec = """Qt's 'QString::arg' takes a member of an enum, but
        not of a scoped one ('enum class'), as '%s': give its number, as
        'member.value'."""
        raise TypeError(' '.join((infoSpec % type(a).__name__).split()))
      #  Qt writes it as the whole number the enum is kept as, with a sign
      #  or without. A number below 0 is kept with a sign; any other reads
      #  the same either way.
      number = a.value
      if not -2 ** 63 <= number <= 2 ** 64 - 1:
        infoSpec = """C++ keeps a member of an enum in 64 bits at most,
        and '%s' has the number %d: 'QString.arg' cannot write it."""
        info = infoSpec % (type(a).__name__, number)
        raise OverflowError(' '.join(info.split()))
      return (signedRitual if number < 0 else unsignedRitual), number
    if type(a) is bool:
      #  QString QString::arg<bool>(bool a, int fieldWidth, int base, QChar
      #      fillChar) const
      return 'ritual_ZNK7QString3argIbLb1EEES_T_ii5QChar', a
    if isinstance(a, CuteNumber):
      signed = type(a).__least__ < 0
      return (signedRitual if signed else unsignedRitual), int(a)
    number = int(a)
    if -2 ** 31 <= number <= 2 ** 31 - 1:
      #  QString QString::arg<int>(int a, int fieldWidth, int base, QChar
      #      fillChar) const
      return 'ritual_ZNK7QString3argIiLb1EEES_T_ii5QChar', number
    if -2 ** 63 <= number <= 2 ** 63 - 1:
      return signedRitual, number
    infoSpec = """Qt's 'QString::arg' takes a whole number that a
    'qlonglong' holds, from -9223372036854775808 to 9223372036854775807,
    not %d: a larger one without a sign is given as 'quint64'."""
    raise OverflowError(' '.join((infoSpec % number).split()))

  @staticmethod
  def asprintf(format: Any, *args: Any) -> Any:
    """
    Calls Qt's 'QString QString::asprintf(const char *format, ...)': the
    text a format of C's 'printf' gives with the values after it, as
    'QString.asprintf(b"%d of %s", 3, b"four")'. Written by hand: C's
    '...' takes any number of values of any type, which no ritual of
    fixed shape hands on. So the format is cut into pieces, one escape
    each, where Qt's own reading of the format ends that escape, and a
    ritual written by hand has Qt's 'asprintf' format each piece with
    what its escape reads, as the type of C++ Qt reads it as. Qt formats
    each escape by itself, so the pieces joined are the text the whole
    format gives in C++. Every value is checked before the first piece
    goes to Qt.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#asprintf

    Parameters
    ----------

    format : Any
      The format, text as C has it: bytes, read as UTF-8 up to the first
      zero byte, as Qt reads it, or a str, which is written in UTF-8
      first. None or an empty format gives an empty text, as in Qt.

    *args : Any
      What the escapes read, in their order, as Qt reads them: first an
      int for each '*' of a width or a precision, which Qt reads as C's
      'int', then the value, by the letter of the escape:

      - 'd', 'i': an int, which Qt reads as C's 'int', or with 'l' or
        'j' as 'long', with 'll' as 'qint64', with 'z' or 't' as
        'qsizetype'.
      - 'o', 'u', 'x', 'X': an int from 0, which Qt reads as C's 'uint',
        or with 'l' as 'ulong', with 'll' as 'quint64', with 'z' or 't'
        as 'size_t'.
      - 'e', 'E', 'f', 'F', 'g', 'G', 'a', 'A': a float or an int.
      - 'c': a str of one letter or its number, up to U+00FF, a letter
        of Latin-1, or with 'l' up to U+FFFF.
      - 's': bytes, which Qt reads as UTF-8 up to the first zero byte or
        for as many bytes as the precision says, a str, written in UTF-8
        first, or None for no text. With 'l', a str, handed to Qt in
        UTF-16 and read up to its first U+0000; None only with the
        precision 0, where Qt reads none of it.
      - 'p': an address, an int, or None for no address.
      - 'n': nothing: see Returns.

      Qt's 'd' and 'i' with 'L', and 'o', 'u', 'x' and 'X' with 'j' or
      'L', read no value and write 0, and take none here either. An
      escape Qt does not know is text, as in Qt, and takes nothing but
      an int for each of its '*'.

    Returns
    -------

    Any
      The text, a str. Where the format holds '%n', at which Qt writes
      into a number how many letters, units of UTF-16, it wrote so far:
      a tuple of the text and those numbers, in their order, each as the
      type of C++ Qt writes it as: with 'hh' a 'signed char', with 'h' a
      'short', with 'l' a 'long', with 'll' a 'qint64', else an 'int'.

    Raises
    ------

    TypeError
      'format' is no bytes, str or None ('TypeException'), more or fewer
      values are given than the format reads, or a value is of a type its
      escape does not take.

    OverflowError
      A whole number does not fit the type of C++ its escape reads it as.

    ValueError
      A str for 'c' is not one letter, or is a letter beyond what Qt
      reads; or None is given for 'ls' with a precision other than 0.
    """
    from worktoy.waitaminute import TypeException
    if isinstance(format, str):
      format = format.encode('utf-8')
    elif isinstance(format, (bytes, bytearray)):
      format = bytes(format)
    elif format is not None:
      raise TypeException('format', format, bytes, str, NoneType)
    if format is None or not format.split(b'\0', 1)[0]:
      return ''
    format = format.split(b'\0', 1)[0]
    pieces = QString._cutPrintf(format)
    needed = sum(
        stars + (1 if 0 < QString._printfKind(conversion, length) < 14
                 else 0)
        for _, stars, conversion, length, _, _ in pieces)
    if len(args) != needed:
      infoSpec = """The format handed to Qt's 'QString::asprintf' reads
      %d values after it, a number for each '*' and a value for each
      escape but '%%n', and %d were given."""
      raise TypeError(' '.join((infoSpec % (needed, len(args))).split()))
    calls = []
    index, start = 0, 0
    for end, stars, conversion, length, width, precision in pieces:
      numbers = []
      for _ in range(stars):
        star = args[index]
        if not isinstance(star, int):
          raise TypeException('*', star, int)
        if not -2 ** 31 <= star <= 2 ** 31 - 1:
          infoSpec = """Qt's 'QString::asprintf' reads the number for a
          '*' as C's 'int', from -2147483648 to 2147483647, not %d."""
          raise OverflowError(' '.join((infoSpec % star).split()))
        numbers.append(int(star))
        index += 1
      if width is None:
        width = max(numbers[0], -1)
      if precision is None:
        precision = max(numbers[-1], -1)
      kind = QString._printfKind(conversion, length)
      given = (0, 0, 0.0, None, None, None)  # type: Tuple[Any, ...]
      if 0 < kind < 14:
        given = QString._printfArgs(
            kind, conversion, length, args[index], precision, index)
        index += 1
      numbers += [0] * (2 - len(numbers))
      calls.append(
          (format[start:end], stars, numbers, kind, width, given))
      start = end
    texts, written = [], []
    units = 0
    for piece, stars, numbers, kind, width, given in calls:
      whole, natural, real, chars, address, keep = given
      #  QString QString::asprintf(const char *format, ...)
      text = Rituals.callFrom(
          'QtCore', 'ritual_cute_string_asprintf', piece, stars,
          numbers[0], numbers[1], kind, whole, natural, real, chars,
          address)
      size = len(text.encode('utf-16-le', 'surrogatepass')) // 2
      if kind >= 14:
        #  Qt writes the size of the text so far, before it pads the
        #  empty text of '%n' out to the width, into the type of C++ of
        #  the length: 14 'hh', 15 'h', 16 'l', 17 'll', 18 any other.
        cls = (ctypes.c_byte, ctypes.c_short, ctypes.c_long,
               ctypes.c_longlong, ctypes.c_int)[kind - 14]
        written.append(cls(units + size - max(width, 0)).value)
      units += size
      texts.append(text)
    if written:
      return (''.join(texts), *written)
    return ''.join(texts)

  @staticmethod
  def _findChar8(index: int, unit: Any) -> int:
    """Gives the number, from 0 to 255, of one single byte that the
    iterable handed to 'assign' gave at the place 'index': an int from 0
    to 255, a sized number of 8 bits, as 'quint8', or a str of one letter
    up to U+00FF, which is C++'s 'char' as a cute QByteArray gives it.
    Written by hand: Qt's template takes 'char', 'uchar', 'signed char'
    and 'char8_t', and refuses every other type as it is compiled.

    Raises
    ------

    TypeError
      'unit' is of a type that is no single byte.

    OverflowError
      'unit' is an int that is not from 0 to 255.

    ValueError
      'unit' is a str that is not one letter, or a letter beyond U+00FF.
    """
    from ..cute import CuteNumber
    cls = type(unit)
    if cls is str:
      if len(unit) == 1 and ord(unit) <= 0xff:
        return ord(unit)
      infoSpec = """Qt's 'QString::assign' takes single bytes here,
      and a str stands for one only where it is one letter up to
      U+00FF: %r, given at place %d, is none."""
      raise ValueError(' '.join((infoSpec % (unit, index)).split()))
    if cls is int:
      if 0 <= unit <= 0xff:
        return unit
      infoSpec = """Qt's 'QString::assign' takes single bytes here,
      from 0 to 255, not %d, given at place %d."""
      raise OverflowError(' '.join((infoSpec % (unit, index)).split()))
    if isinstance(unit, CuteNumber):
      #  A sized number of 8 bits, with a sign or without: C++'s 'signed
      #  char' or 'uchar'. One with a sign below 0 is the byte C++ keeps
      #  it as.
      if cls.__most__ - cls.__least__ == 0xff:
        return int(unit) & 0xff
    infoSpec = """Qt's 'QString::assign' takes single bytes here: an
    int from 0 to 255, a 'quint8' or a str of one letter, not a '%s',
    given at place %d."""
    raise TypeError(' '.join((infoSpec % (cls.__name__, index)).split()))

  def crbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QString::crbegin() const': an
    iterator standing at the last letter, going towards the first, which
    'for letter in x.crbegin()' walks. Written by hand: the iterator,
    C++'s 'std::reverse_iterator<const QChar *>', is the cute
    QString.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#crbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QString::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QString.
    """
    #  const_reverse_iterator QString::crbegin() const
    address = self.uglySide.call('ritual_ZNK7QString7crbeginEv')
    iterator = QString.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QString as long as it lives.
    iterator._standOn(self)
    return iterator

  def crend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QString::crend() const': an
    iterator standing past the first letter, where an iterator going from
    the last letter to the first ends: nothing to walk, and what 'it ==
    x.crend()' compares with. Written by hand: the iterator, C++'s
    'std::reverse_iterator<const QChar *>', is the cute
    QString.const_reverse_iterator.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#crend

    Returns
    -------

    const_reverse_iterator
      A new cute QString::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QString.
    """
    #  const_reverse_iterator QString::crend() const
    address = self.uglySide.call('ritual_ZNK7QString5crendEv')
    iterator = QString.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QString as long as it lives.
    iterator._standOn(self)
    return iterator

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    - Qt's 'DataPointer &QString::data_ptr()': gives
      'QArrayDataPointer<char16_t>', which has no cute class yet.
    - Qt's 'const DataPointer &QString::data_ptr() const': gives
      'QArrayDataPointer<char16_t>', which has no cute class yet.

    Edited by hand on 2026-12-12: why, and what would cover it. Both give
    a reference to the 'QString::DataPointer' inside the QString, Qt's
    QArrayDataPointer<char16_t>, the specialization for 'char16_t' of
    Qt's class template QArrayDataPointer (qarraydatapointer.h, a public
    header), of which no cute class exists yet. Qt's QByteArray::data_ptr
    and QBitArray::data_ptr give the specialization for 'char'. What would
    cover it: a cute class template 'QArrayDataPointer' in a class file of
    its own, 'QtCore/_q_array_data_pointer.py', whose specializations
    'QArrayDataPointer[...]' are made as those of 'QList' are, for 'char'
    and 'char16_t', on rituals of its public members ('data', 'size',
    'd_ptr', 'isShared', 'isMutable', 'needsDetach', 'allocatedCapacity',
    'freeSpaceAtBegin', 'freeSpaceAtEnd', 'detach', ...) in a ritual file
    of its own, and its name in the package of QtCore. 'data_ptr' then
    gives one standing for the member inside this QString, read in place
    as '_cuteInside' reads a member, for both forms.
    """
    raise NotImplementedError(
        "'QString.data_ptr' has no cute function yet. Qt's 'DataPointer "
        "&QString::data_ptr()' and 'const DataPointer "
        "&QString::data_ptr() const' give the QArrayDataPointer<char16_t> "
        "inside the QString, a specialization of Qt's class template "
        "QArrayDataPointer, of which no cute class exists yet: one in a "
        "class file of its own, with its specializations for char and "
        "char16_t, would cover it.")

  @staticmethod
  @overload(bytes)
  def fromStdString(s: bytes) -> str:
    """
    Calls Qt's 'QString QString::fromStdString(const std::string &s)':
    C++'s std::string holds bytes, and is 'bytes' in Python, which Qt
    reads as UTF-8, as 'QString.fromStdString(b"abc")'. Written by hand:
    a ritual written by hand makes the C++ std::string of the bytes, the
    ritual of Qt's function reads it, and the std::string is removed
    again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromStdString

    Parameters
    ----------

    s : bytes
      The bytes, every one of them, zero bytes too. What worktoy's
      'overload' casts to bytes is taken as that: a 'bytearray', and a
      'str' in UTF-8. Anything else is refused with 'DispatchException'.

    Returns
    -------

    str
      The text Qt gave back. Bytes that are no UTF-8 give U+FFFD, and
      Qt reads a byte order mark at the start, b'\\xef\\xbb\\xbf', as
      such and leaves it out.
    """
    #  QString QString::fromStdString(const std::string &s)
    return QString._fromStdText(
        'std_string', s, 1,
        'ritual_ZN7QString13fromStdStringERKNSt7__cxx1112basic_stringIc'
        'St11char_traitsIcESaIcEEE')

  @staticmethod
  @overload(str)
  def fromStdU16String(s: str) -> str:
    """
    Calls Qt's 'QString QString::fromStdU16String(const std::u16string
    &s)': C++'s std::u16string holds text in UTF-16, and is a 'str' in
    Python, as 'QString.fromStdU16String("abc")'. Written by hand: a
    ritual written by hand makes the C++ std::u16string of the letters,
    the ritual of Qt's function reads it, and the std::u16string is
    removed again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromStdU16String

    Parameters
    ----------

    s : str
      The text, every letter of it, U+0000 too. Half of a pair of
      surrogates is handed on as it is, as a std::u16string may hold it.
      What worktoy's 'overload' casts to a str is taken as that: bytes
      and a 'bytearray' in UTF-8. Anything else is refused with
      'DispatchException'.

    Returns
    -------

    str
      The text Qt gave back. Qt reads a byte order mark at the start,
      U+FEFF, as such and leaves it out.
    """
    #  QString QString::fromStdU16String(const std::u16string &s)
    data = s.encode(QString._stdTextEncoding(2), 'surrogatepass')
    return QString._fromStdText(
        'std_u16string', data, 2,
        'ritual_ZN7QString16fromStdU16StringERKNSt7__cxx1112basic_string'
        'IDsSt11char_traitsIDsESaIDsEEE')

  @staticmethod
  @overload(str)
  def fromStdU32String(s: str) -> str:
    """
    Calls Qt's 'QString QString::fromStdU32String(const std::u32string
    &s)': C++'s std::u32string holds text in UTF-32, a unit for each
    letter, and is a 'str' in Python, as 'QString.fromStdU32String("abc")'.
    Written by hand: a ritual written by hand makes the C++
    std::u32string of the letters, the ritual of Qt's function reads it,
    and the std::u32string is removed again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromStdU32String

    Parameters
    ----------

    s : str
      The text, every letter of it, U+0000 too. Half of a pair of
      surrogates is handed on as the unit it is, and Qt reads it as Qt's
      'fromUcs4' does. What worktoy's 'overload' casts to a str is taken
      as that: bytes and a 'bytearray' in UTF-8. Anything else is refused
      with 'DispatchException'.

    Returns
    -------

    str
      The text Qt gave back. Qt reads a byte order mark at the start,
      U+FEFF, as such and leaves it out.
    """
    #  QString QString::fromStdU32String(const std::u32string &s)
    data = s.encode(QString._stdTextEncoding(4), 'surrogatepass')
    return QString._fromStdText(
        'std_u32string', data, 4,
        'ritual_ZN7QString16fromStdU32StringERKNSt7__cxx1112basic_string'
        'IDiSt11char_traitsIDiESaIDiEEE')

  @staticmethod
  @overload(str)
  def fromStdWString(s: str) -> str:
    """
    Calls Qt's 'QString QString::fromStdWString(const std::wstring &s)':
    C++'s std::wstring holds text in units of C++'s 'wchar_t', and is a
    'str' in Python, as 'QString.fromStdWString("abc")'. A 'wchar_t' is
    two bytes on Windows, where the text is UTF-16, and four elsewhere,
    where it is UTF-32, and Qt reads it so. Written by hand: a ritual
    written by hand makes the C++ std::wstring of the letters, the ritual
    of Qt's function reads it, and the std::wstring is removed again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#fromStdWString

    Parameters
    ----------

    s : str
      The text, every letter of it, U+0000 too. Half of a pair of
      surrogates is handed on as the unit it is. What worktoy's
      'overload' casts to a str is taken as that: bytes and a 'bytearray'
      in UTF-8. Anything else is refused with 'DispatchException'.

    Returns
    -------

    str
      The text Qt gave back. Qt reads a byte order mark at the start,
      U+FEFF, as such and leaves it out.
    """
    #  QString QString::fromStdWString(const std::wstring &s)
    unit = ctypes.sizeof(ctypes.c_wchar)
    data = s.encode(QString._stdTextEncoding(unit), 'surrogatepass')
    return QString._fromStdText(
        'std_wstring', data, unit,
        'ritual_ZN7QString14fromStdWStringERKNSt7__cxx1112basic_stringIw'
        'St11char_traitsIwESaIwEEE')

  def rbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QString::rbegin() const': an
    iterator standing at the last letter, going towards the first, which
    'for letter in x.rbegin()' walks. Written by hand: the iterator,
    C++'s 'std::reverse_iterator<const QChar *>', is the cute
    QString.const_reverse_iterator. Qt's 'reverse_iterator
    QString::rbegin()', its form for a text that may change, takes in
    Python what this one takes: Python has no const, and changes the
    letters by the functions of the QString.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#rbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QString::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QString.
    """
    #  const_reverse_iterator QString::rbegin() const
    address = self.uglySide.call('ritual_ZNK7QString6rbeginEv')
    iterator = QString.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QString as long as it lives.
    iterator._standOn(self)
    return iterator

  def removeIf(self, pred: Any) -> str:
    """
    Removes every element a function of Python says yes to, as Qt's
    template 'QString &QString::removeIf<Predicate>(Predicate pred)':
    'text.removeIf(lambda c: c.isDigit())'. Written by hand: a ritual
    written by hand runs Qt's public template 'erase_if', which removes as
    'removeIf' does, with a predicate of C++ that asks the function of
    Python.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#removeIf

    Parameters
    ----------

    pred : Any
      Any callable of Python. Qt calls it once for each element, from the
      first to the last, with the element as a new cute QChar, as 'at'
      gives it, and removes the element where what comes back is true, as
      'bool' has it. Qt calls it only while this call runs, so nothing
      holds it afterwards.

    Returns
    -------

    str
      The text Qt gave back, read from its own QString.

    Raises
    ------

    TypeException
      'pred' is no callable. Nothing reaches C++ then.

    BaseException
      Whatever 'pred' raised, raised here once Qt is done: 'pred' is asked
      no more after it, and the text stays as it was, with every element.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing these in.
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(pred):
      raise TypeException('pred', pred, Callable)
    raised = []

    def askPython(unit: int) -> int:
      """Asks 'pred' for Qt about the element of the number 'unit': 1 to
      remove it, 0 to keep it, -1 where 'pred' raised."""
      try:
        return 1 if pred(QChar.fromUcs2(unit)) else 0
      except BaseException as exception:
        raised.append(exception)
        return -1

    #  The function of C Qt's predicate calls, held until the ritual has
    #  run: C++ has its address alone.
    call = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_ushort)(askPython)
    #  qsizetype erase_if<Predicate>(QString &s, Predicate pred)
    self.uglySide.call(
        'ritual_cute_string_remove_if',
        ctypes.cast(call, ctypes.c_void_p).value,
    )
    if raised:
      raise raised[0]
    return Rituals.takeText(self._valueOf(self, 'QString'))

  def rend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator QString::rend() const': an
    iterator standing past the first letter, where an iterator going from
    the last letter to the first ends: nothing to walk, and what 'it ==
    x.rend()' compares with. Written by hand: the iterator, C++'s
    'std::reverse_iterator<const QChar *>', is the cute
    QString.const_reverse_iterator. Qt's 'reverse_iterator
    QString::rend()', its form for a text that may change, takes in
    Python what this one takes: Python has no const, and changes the
    letters by the functions of the QString.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#rend

    Returns
    -------

    const_reverse_iterator
      A new cute QString::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QString.
    """
    #  const_reverse_iterator QString::rend() const
    address = self.uglySide.call('ritual_ZNK7QString4rendEv')
    iterator = QString.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QString as long as it lives.
    iterator._standOn(self)
    return iterator

  def toStdString(self) -> bytes:
    """
    Calls Qt's 'std::string QString::toStdString() const': C++'s
    std::string holds bytes, here the text in UTF-8, and is 'bytes' in
    Python. Written by hand: the ritual of Qt's function gives the C++
    std::string, two rituals written by hand say where its bytes are and
    how many, Python copies them, and the std::string is removed again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toStdString

    Returns
    -------

    bytes
      The text in UTF-8, every byte of it: a copy of Python's own. Half
      of a pair of surrogates the text holds is left out, as Qt's
      'toUtf8' leaves it out.
    """
    #  std::string QString::toStdString() const
    return self._toStdText(
        'std_string', 1, 'ritual_ZNK7QString11toStdStringB5cxx11Ev')

  def toStdU16String(self) -> str:
    """
    Calls Qt's 'std::u16string QString::toStdU16String() const': C++'s
    std::u16string holds text in UTF-16, and is a 'str' in Python.
    Written by hand: the ritual of Qt's function gives the C++
    std::u16string, two rituals written by hand say where its units are
    and how many, Python reads them, and the std::u16string is removed
    again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toStdU16String

    Returns
    -------

    str
      The text, every letter of it; half of a pair of surrogates the
      text holds stays as it is.
    """
    #  std::u16string QString::toStdU16String() const
    data = self._toStdText(
        'std_u16string', 2, 'ritual_ZNK7QString14toStdU16StringB5cxx11Ev')
    return data.decode(QString._stdTextEncoding(2), 'surrogatepass')

  def toStdU32String(self) -> str:
    """
    Calls Qt's 'std::u32string QString::toStdU32String() const': C++'s
    std::u32string holds text in UTF-32, a unit for each letter, and is a
    'str' in Python. Written by hand: the ritual of Qt's function gives
    the C++ std::u32string, two rituals written by hand say where its
    units are and how many, Python reads them, and the std::u32string is
    removed again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toStdU32String

    Returns
    -------

    str
      The text, every letter of it, as Qt's 'toUcs4' gives it: half of a
      pair of surrogates is U+FFFD.
    """
    #  std::u32string QString::toStdU32String() const
    data = self._toStdText(
        'std_u32string', 4, 'ritual_ZNK7QString14toStdU32StringB5cxx11Ev')
    return data.decode(QString._stdTextEncoding(4), 'surrogatepass')

  def toStdWString(self) -> str:
    """
    Calls Qt's 'std::wstring QString::toStdWString() const': C++'s
    std::wstring holds text in units of C++'s 'wchar_t', UTF-16 on
    Windows and UTF-32 elsewhere, and is a 'str' in Python. Written by
    hand: the ritual of Qt's function gives the C++ std::wstring, two
    rituals written by hand say where its units are and how many, Python
    reads them, and the std::wstring is removed again.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#toStdWString

    Returns
    -------

    str
      The text, every letter of it. Half of a pair of surrogates the
      text holds stays as it is on Windows, and is U+FFFD elsewhere, as
      Qt's 'toUcs4' gives it.
    """
    #  std::wstring QString::toStdWString() const
    unit = ctypes.sizeof(ctypes.c_wchar)
    data = self._toStdText(
        'std_wstring', unit, 'ritual_ZNK7QString12toStdWStringB5cxx11Ev')
    return data.decode(QString._stdTextEncoding(unit), 'surrogatepass')

  @overload(str)
  @overload(str, Qt.SplitBehavior)
  @overload(str, Qt.CaseSensitivity)
  @overload(str, Qt.SplitBehavior, Qt.CaseSensitivity)
  @overload(str, Qt.CaseSensitivity, Qt.SplitBehavior)
  def tokenize(
      self,
      needle: str,
      *flags: Union[Qt.SplitBehavior, Qt.CaseSensitivity],
  ) -> Iterator[str]:
    """
    Gives the parts of this text that lie between the places where another
    text occurs, one at a time, as Qt's template 'auto
    QString::tokenize<Needle, Flags...>(Needle &&needle, Flags...flags)':
    'for token in text.tokenize(",")'. Written by hand: rituals written by
    hand start Qt's tokenizer and ask it for each token.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#tokenize

    What comes back
    ---------------

    Qt gives a 'QStringTokenizer', a class template that has no cute class:
    something to go through from the first token to the last, each token
    found only when it is asked for. In Python that is an iterator, gone
    through once, and each token is a str; '[*text.tokenize(",")]' is its
    'toContainer()'. The iterator holds a copy of the text and of the
    needle, as Qt's tokenizer does for a text about to go: this QString
    may change, or go, while the tokens are gone through, and they stay
    those of the text as it was at the call.

    Parameters
    ----------

    needle : str
      What lies between two tokens, taken as a QString. An empty one lies
      before the first letter, between every two letters and after the
      last.

    *flags : Union[Qt.SplitBehavior, Qt.CaseSensitivity]
      At most one Qt.SplitBehavior and at most one Qt.CaseSensitivity, in
      either order, as in Qt. Left out, they are
      Qt.SplitBehavior.KeepEmptyParts and Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    Iterator[str]
      The tokens, each found when it is asked for.
    """
    #  auto QString::tokenize<QString, Qt::SplitBehavior,
    #      Qt::CaseSensitivity>(QString &&needle, Qt::SplitBehavior sb,
    #      Qt::CaseSensitivity cs) &&
    return self._walkTokens(
        'ritual_cute_string_tokenize', needle, None, flags)

  @overload(QChar)
  @overload(QChar, Qt.SplitBehavior)
  @overload(QChar, Qt.CaseSensitivity)
  @overload(QChar, Qt.SplitBehavior, Qt.CaseSensitivity)
  @overload(QChar, Qt.CaseSensitivity, Qt.SplitBehavior)
  @overload(WAIT['QLatin1Char'])
  @overload(WAIT['QLatin1Char'], Qt.SplitBehavior)
  @overload(WAIT['QLatin1Char'], Qt.CaseSensitivity)
  @overload(WAIT['QLatin1Char'], Qt.SplitBehavior, Qt.CaseSensitivity)
  @overload(WAIT['QLatin1Char'], Qt.CaseSensitivity, Qt.SplitBehavior)
  def tokenize(
      self,
      needle: Any,
      *flags: Union[Qt.SplitBehavior, Qt.CaseSensitivity],
  ) -> Iterator[str]:
    """
    Gives the parts of this text that lie between the places where a
    letter occurs, one at a time, as Qt's template 'auto
    QString::tokenize<Needle, Flags...>(Needle &&needle, Flags...flags)'
    with a QChar for a needle. Written by hand; see 'tokenize' with a str
    for what comes back.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#tokenize

    Parameters
    ----------

    needle : Any
      The letter that lies between two tokens: a QChar, or a QLatin1Char,
      which is taken as the QChar it stands for, as in C++.

    *flags : Union[Qt.SplitBehavior, Qt.CaseSensitivity]
      At most one Qt.SplitBehavior and at most one Qt.CaseSensitivity, in
      either order, as in Qt. Left out, they are
      Qt.SplitBehavior.KeepEmptyParts and Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    Iterator[str]
      The tokens, each found when it is asked for.
    """
    if not isinstance(needle, QChar):
      needle = QChar.fromUcs2(needle.unicode())
    #  auto QString::tokenize<QChar, Qt::SplitBehavior,
    #      Qt::CaseSensitivity>(QChar &&needle, Qt::SplitBehavior sb,
    #      Qt::CaseSensitivity cs) &&
    return self._walkTokens(
        'ritual_cute_string_tokenize_char', self._valueOf(needle), None,
        flags)

  @overload(QLatin1String)
  @overload(QLatin1String, Qt.SplitBehavior)
  @overload(QLatin1String, Qt.CaseSensitivity)
  @overload(QLatin1String, Qt.SplitBehavior, Qt.CaseSensitivity)
  @overload(QLatin1String, Qt.CaseSensitivity, Qt.SplitBehavior)
  def tokenize(
      self,
      needle: QLatin1String,
      *flags: Union[Qt.SplitBehavior, Qt.CaseSensitivity],
  ) -> Iterator[str]:
    """
    Gives the parts of this text that lie between the places where a text
    of Latin-1 occurs, one at a time, as Qt's template 'auto
    QString::tokenize<Needle, Flags...>(Needle &&needle, Flags...flags)'
    with a QLatin1StringView for a needle. Written by hand; see 'tokenize'
    with a str for what comes back.

    Qt's own words: https://doc.qt.io/qt-6/qstring.html#tokenize

    Parameters
    ----------

    needle : QLatin1String
      What lies between two tokens. Qt's tokenizer keeps the view and not
      the letters it shows, so the iterator holds the cute QLatin1String
      for as long as it is gone through.

    *flags : Union[Qt.SplitBehavior, Qt.CaseSensitivity]
      At most one Qt.SplitBehavior and at most one Qt.CaseSensitivity, in
      either order, as in Qt. Left out, they are
      Qt.SplitBehavior.KeepEmptyParts and Qt.CaseSensitivity.CaseSensitive.

    Returns
    -------

    Iterator[str]
      The tokens, each found when it is asked for.
    """
    #  auto QString::tokenize<QLatin1StringView, Qt::SplitBehavior,
    #      Qt::CaseSensitivity>(QLatin1StringView &&needle,
    #      Qt::SplitBehavior sb, Qt::CaseSensitivity cs) &&
    return self._walkTokens(
        'ritual_cute_string_tokenize_latin1', self._valueOf(needle), needle,
        flags)

  def _walkTokens(
      self,
      ritualName: str,
      needle: Any,
      held: Any,
      flags: Tuple[Any, ...],
  ) -> Iterator[str]:
    """Starts Qt's tokenizer on a copy of this text, by the ritual named,
    which takes the needle as 'needle', and gives the iterator of its
    tokens; see '_nextTokens'. Of 'flags', the one that is a
    Qt.CaseSensitivity says whether case counts and the other how empty
    tokens are treated: Qt tells the two apart by their types as well.
    What C++ made for the walk is removed when the iterator goes. Written
    by hand, for 'tokenize'."""
    import weakref
    behavior = Qt.SplitBehavior.KeepEmptyParts
    cs = Qt.CaseSensitivity.CaseSensitive
    for flag in flags:
      if isinstance(flag, Qt.CaseSensitivity):
        cs = flag
      else:
        behavior = flag
    walk = self.uglySide.call(ritualName, needle, behavior.value, cs.value)
    tokens = QString._nextTokens(walk, held)
    dropping = weakref.finalize(
        tokens, Rituals.callFrom,
        'QtCore', 'ritual_cute_string_token_drop', walk)
    dropping.atexit = False
    return tokens

  @staticmethod
  def _nextTokens(walk: int, held: Any) -> Iterator[str]:
    """Gives each token of a walk of Qt's tokenizer as a str, and has Qt
    find the next one only when Python asks for it. 'held' is what the
    walk reads and does not hold itself, a cute QLatin1String or None: it
    is kept here until the last token is given. Written by hand, for
    'tokenize'."""
    while True:
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_string_token_next', walk)
      if address is None:
        return
      yield Rituals.takeText(address)
