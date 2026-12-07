"""
QDebug binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/qdebug.h,
#  Qt 6.12.0. Changes made here are lost, save '_refuseWide', '_streamBy',
#  'toBytes', 'toString', 'putTupleLike', 'putTupleLikeImpl',
#  'streamTypeErased', '_findErased', '_streamErasedBy', written by hand
#  on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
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
from . import QtMsgType, QtOrderingPrivate, QIODeviceBase, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from . import QByteArray, QByteArrayView, QChar, QIODevice, QLatin1String
  from . import QString, QTextStreamManipulator, qfloat16
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']
  QIODevice = WAIT['QIODevice']
  QLatin1String = WAIT['QLatin1String']
  QString = WAIT['QString']
  QTextStreamManipulator = WAIT['QTextStreamManipulator']
  qfloat16 = WAIT['qfloat16']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDebug(QIODeviceBase):
  """
  The cute side of Qt's QDebug: a plain Python object standing in front of
  one C++ QDebug.

  It is built on the cute 'QIODeviceBase', as Qt's QDebug is built on Qt's
  QIODeviceBase, and has everything that class has.

  C++ hands a QDebug around as a copy, so every C++ QDebug behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDebug that has a ritual and that Python can call so
  far, 29 names in all: 'putUcs4', 'putString', 'putByteArray',
  'putTimeUnit', 'putInt128', 'putUInt128', 'putQtOrdering', 'swap',
  'resetFormat', 'space', 'nospace', 'maybeSpace', 'verbosity',
  'setVerbosity', 'autoInsertSpaces', 'setAutoInsertSpaces', 'quoteStrings',
  'setQuoteStrings', 'quote', 'noquote', 'maybeQuote', '__lshift__',
  'toStringImpl', 'toBytesImpl', 'putTupleLikeImplImpl', 'toBytes',
  'toString', 'putTupleLikeImpl', 'streamTypeErased'. It can be made from
  Python, in 5 ways; see '__init__'. The data members of Qt's QDebug that
  Python can read are attributes, 1 in all: 'stream'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDebug::QDebug(QDebug &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QDebug &QDebug::operator=(const QDebug &other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QDebug &QDebug::operator=(QDebug &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QDebug::~QDebug()': the destructor: Python removes its C++ QDebug
    by it, and has no other use for it.
  - Qt's 'QDebug &QDebug::operator<<(unsigned short t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char16_t t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(char32_t t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(int t)': takes in Python what 'QDebug
    &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned int t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(long t)': takes in Python what 'QDebug
    &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(unsigned long t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(qint64 t)': takes in Python what 'QDebug
    &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(quint64 t)': takes in Python what
    'QDebug &QDebug::operator<<(short t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(double t)': takes in Python what 'QDebug
    &QDebug::operator<<(float t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(const QString &t)': takes in Python what
    'QDebug &QDebug::operator<<(char t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(QStringView s)': takes in Python what
    'QDebug &QDebug::operator<<(char t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(QUtf8StringView s)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDebug &QDebug::operator<<(const void *t)': takes in Python what
    'QDebug &QDebug::operator<<(const char16_t *t)' takes.
  - Qt's 'QDebug &QDebug::operator<<(std::nullptr_t a0)': an operator Python
    has no name for.
  - Qt's 'QDebug &QDebug::operator<<(std::nullopt_t a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDebug &QDebug::operator<<(QTextStreamFunction f)': takes in Python
    what 'QDebug &QDebug::operator<<(const char *t)' takes.
  - Qt's 'writes the data member struct Stream * QDebug::stream': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  14 of the 81 functions Qt declares: 14 a template. Its template
  'putTupleLike' is one of them and can be called: it is written in
  Python, as Qt writes it, on 'putTupleLikeImpl'.

  What to expect
  --------------

  - The C++ QDebug is created at the first use, not by 'QDebug(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDebug back gives a copy the ritual made for Python,
    in a new cute QDebug.
  - Qt's templates taking the type from the argument, 'toBytes',
    'toString', are written by hand: the type is that of the value given,
    as C++ takes it, so 'QDebug.toString(5)' is 'QDebug::toString<int>(5)'.
    They stand on the rituals of Qt's own 'toString<T>' and 'toBytes<T>'
    for an int, a float, a bool, text and bytes, and on two rituals
    written by hand for any other type. A type with no operator writing
    it to a QDebug is refused with 'TypeError', as C++ does not compile
    it.
  - Qt's template choosing a type at the call, 'streamTypeErased', is
    written by hand: the type is an argument after the value, and the
    value stands in the place of its address, so
    'streamTypeErased<QUrl>(d, &url)' is 'QDebug.streamTypeErased(d, url,
    QUrl)'. It stands on the rituals of Qt's own 'streamTypeErased<T>'
    for an int, a float, a bool, text and bytes, and on a ritual written
    by hand for any other type. A value that is none of the type is
    refused with 'TypeError', where C++ would read it as one.
  - Qt's templates of a tuple-like, 'putTupleLike' and its inner step
    'putTupleLikeImpl', are written by hand: the tuple-like is a tuple of
    Python, each element of its own type, as 'd.putTupleLike('std',
    'pair', (1, 'a'))' writes 'std::pair(1, "a")'. The places of the
    elements, which C++ counts as it compiles, are 'range(len(t))', the
    last argument of 'putTupleLikeImpl'. A ritual written by hand hands
    the elements to Qt's own 'putTupleLikeImplImpl'.
  """

  #  The enums Qt writes inside QDebug, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Latin1Content(CuteNum):
    """
    The enum 'QDebug::Latin1Content' of Qt, with the 2 names Qt gives in it.
    """

    ContainsBinary = Kee[int](0)
    ContainsLatin1 = Kee[int](1)

  class VerbosityLevel(CuteNum):
    """
    The enum 'QDebug::VerbosityLevel' of Qt, with the 3 names Qt gives in it.
    """

    MinimumVerbosity = Kee[int](0)
    DefaultVerbosity = Kee[int](2)
    MaximumVerbosity = Kee[int](7)

  #  The classes Qt writes inside QDebug, each a class in here as in C++.

  class Stream(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDebug::Stream: a plain Python object standing in
    front of one C++ QDebug::Stream.

    What exists
    -----------

    No function of Qt's QDebug::Stream yet. It can be made from Python, in 4
    ways; see '__init__'. The data members of Qt's QDebug::Stream that Python
    can read are attributes, 7 in all: 'buffer', 'ref', 'type', 'space',
    'noQuotes', 'message_output', 'verbosity'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QDebug::Stream is created at the first use, not by
      'QDebug::Stream(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QDebug::Stream.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']
      QIODevice = WAIT['QIODevice']
      QString = WAIT['QString']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDebug::Stream'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDebug::Stream, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    buffer = Field()
    ref = Field()
    type = Field()
    space = Field()
    noQuotes = Field()
    message_output = Field()
    verbosity = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.GET
    def _getBuffer(self) -> str:
      """
      Reads Qt's data member 'QString QDebug::Stream::buffer'.
      """
      #  reads the data member QString QDebug::Stream::buffer
      return self.uglySide.call('ritual_get_6QDebug6Stream6buffer')

    @ref.GET
    def _getRef(self) -> int:
      """
      Reads Qt's data member 'int QDebug::Stream::ref'.
      """
      #  reads the data member int QDebug::Stream::ref
      return self.uglySide.call('ritual_get_6QDebug6Stream3ref')

    @type.GET
    def _getType(self) -> QtMsgType:
      """
      Reads Qt's data member 'QtMsgType QDebug::Stream::type'.
      """
      #  reads the data member QtMsgType QDebug::Stream::type
      return QtMsgType(self.uglySide.call('ritual_get_6QDebug6Stream4type'))

    @space.GET
    def _getSpace(self) -> bool:
      """
      Reads Qt's data member 'bool QDebug::Stream::space'.
      """
      #  reads the data member bool QDebug::Stream::space
      return self.uglySide.call('ritual_get_6QDebug6Stream5space')

    @noQuotes.GET
    def _getNoQuotes(self) -> bool:
      """
      Reads Qt's data member 'bool QDebug::Stream::noQuotes'.
      """
      #  reads the data member bool QDebug::Stream::noQuotes
      return self.uglySide.call('ritual_get_6QDebug6Stream8noQuotes')

    @message_output.GET
    def _getMessage_output(self) -> bool:
      """
      Reads Qt's data member 'bool QDebug::Stream::message_output'.
      """
      #  reads the data member bool QDebug::Stream::message_output
      return self.uglySide.call('ritual_get_6QDebug6Stream14message_output')

    @verbosity.GET
    def _getVerbosity(self) -> int:
      """
      Reads Qt's data member 'int QDebug::Stream::verbosity'.
      """
      #  reads the data member int QDebug::Stream::verbosity
      return self.uglySide.call('ritual_get_6QDebug6Stream9verbosity')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.SET
    def _setBuffer(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDebug::Stream::buffer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('buffer', value, str)
      #  writes the data member QString QDebug::Stream::buffer
      self.uglySide.call('ritual_set_6QDebug6Stream6buffer', value)

    @ref.SET
    def _setRef(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDebug::Stream::ref'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ref', value, int)
      #  writes the data member int QDebug::Stream::ref
      self.uglySide.call('ritual_set_6QDebug6Stream3ref', value)

    @type.SET
    def _setType(self, value: QtMsgType) -> None:
      """
      Writes Qt's data member 'QtMsgType QDebug::Stream::type'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtMsgType):
        raise TypeException('type', value, QtMsgType)
      #  writes the data member QtMsgType QDebug::Stream::type
      self.uglySide.call('ritual_set_6QDebug6Stream4type', value.value)

    @space.SET
    def _setSpace(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QDebug::Stream::space'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('space', value, bool)
      #  writes the data member bool QDebug::Stream::space
      self.uglySide.call('ritual_set_6QDebug6Stream5space', value)

    @noQuotes.SET
    def _setNoQuotes(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QDebug::Stream::noQuotes'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('noQuotes', value, bool)
      #  writes the data member bool QDebug::Stream::noQuotes
      self.uglySide.call('ritual_set_6QDebug6Stream8noQuotes', value)

    @message_output.SET
    def _setMessage_output(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QDebug::Stream::message_output'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('message_output', value, bool)
      #  writes the data member bool QDebug::Stream::message_output
      self.uglySide.call('ritual_set_6QDebug6Stream14message_output', value)

    @verbosity.SET
    def _setVerbosity(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDebug::Stream::verbosity'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('verbosity', value, int)
      #  writes the data member int QDebug::Stream::verbosity
      self.uglySide.call('ritual_set_6QDebug6Stream9verbosity', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QIODevice)
    @overload(NoneType)
    def __init__(self, device: Optional[QIODevice]) -> None:
      """
      Notes what was given, for Qt's 'QDebug::Stream::Stream(QIODevice
      *device)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdebug-stream.html#Stream

      Parameters
      ----------

      device : Optional[QIODevice]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QDebug::Stream::Stream(QIODevice *device)
      self._noteCreation(QDebug.Stream, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QDebug6StreamC1EP9QIODevice',
          self._addressOf(device),
      ))

    @overload(QString)
    def __init__(self, string: Optional[QString]) -> None:
      """
      Notes what was given, for Qt's 'QDebug::Stream::Stream(QString
      *string)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdebug-stream.html#Stream

      Parameters
      ----------

      string : Optional[QString]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QDebug::Stream::Stream(QString *string)
      self._noteCreation(QDebug.Stream, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QDebug6StreamC1EP7QString',
          self._addressOf(string),
      ))

    @overload(QByteArray)
    def __init__(self, ba: Optional[QByteArray]) -> None:
      """
      Notes what was given, for Qt's 'QDebug::Stream::Stream(QByteArray
      *ba)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdebug-stream.html#Stream

      Parameters
      ----------

      ba : Optional[QByteArray]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QDebug::Stream::Stream(QByteArray *ba)
      self._noteCreation(QDebug.Stream, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QDebug6StreamC1EP10QByteArray',
          self._addressOf(ba),
      ))

    @overload(QtMsgType)
    def __init__(self, t: QtMsgType) -> None:
      """
      Notes what was given, for Qt's 'QDebug::Stream::Stream(QtMsgType t)',
      which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdebug-stream.html#Stream

      Parameters
      ----------

      t : QtMsgType
        Passed on as its number.
      """
      #  QDebug::Stream::Stream(QtMsgType t)
      self._noteCreation(QDebug.Stream, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QDebug6StreamC1E9QtMsgType', t.value,
      ))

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
  @overload(int, object)
  @overload(NoneType, object)
  def toStringImpl(s: Optional[int], obj: object) -> str:
    """
    Calls Qt's 'QString QDebug::toStringImpl(StreamTypeErased s, const void
    *obj)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#toStringImpl

    Parameters
    ----------

    s : Optional[int]
      The address of a 'void (*)(QDebug &, const void *)', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    obj : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDebug::toStringImpl(StreamTypeErased s, const void *obj)
    obj = CuteMixin._memoryOf(obj, None, False)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebug12toStringImplEPFvRS_PKvES2_', s, obj[0],
    )

  @staticmethod
  @overload(int, object)
  @overload(NoneType, object)
  def toBytesImpl(s: Optional[int], obj: object) -> QByteArray:
    """
    Calls Qt's 'QByteArray QDebug::toBytesImpl(StreamTypeErased s, const void
    *obj)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#toBytesImpl

    Parameters
    ----------

    s : Optional[int]
      The address of a 'void (*)(QDebug &, const void *)', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    obj : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QDebug::toBytesImpl(StreamTypeErased s, const void *obj)
    obj = CuteMixin._memoryOf(obj, None, False)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebug11toBytesImplEPFvRS_PKvES2_', s, obj[0],
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDebug'

  #  Qt's '~QDebug()'. Naming it makes this a value class: Python owns every
  #  C++ QDebug behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QDebugD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDebug, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  stream = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stream.GET
  def _getStream(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct QDebug::Stream * QDebug::stream'.
    """
    #  reads the data member struct Stream * QDebug::stream
    return self.uglySide.call('ritual_get_6QDebug6stream')

  def autoInsertSpaces(self) -> bool:
    """
    Calls Qt's 'bool QDebug::autoInsertSpaces() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#autoInsertSpaces
    """
    #  bool QDebug::autoInsertSpaces() const
    return self.uglySide.call('ritual_ZNK6QDebug16autoInsertSpacesEv')

  def quoteStrings(self) -> bool:
    """
    Calls Qt's 'bool QDebug::quoteStrings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#quoteStrings
    """
    #  bool QDebug::quoteStrings() const
    return self.uglySide.call('ritual_ZNK6QDebug12quoteStringsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setVerbosity(self, verbosityLevel: int) -> None:
    """
    Calls Qt's 'void QDebug::setVerbosity(int verbosityLevel)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#setVerbosity

    Parameters
    ----------

    verbosityLevel : int
      Passed on as it is.
    """
    #  void QDebug::setVerbosity(int verbosityLevel)
    self.uglySide.call('ritual_ZN6QDebug12setVerbosityEi', verbosityLevel)

  @overload(bool)
  def setAutoInsertSpaces(self, b: bool) -> None:
    """
    Calls Qt's 'void QDebug::setAutoInsertSpaces(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#setAutoInsertSpaces

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QDebug::setAutoInsertSpaces(bool b)
    self.uglySide.call('ritual_ZN6QDebug19setAutoInsertSpacesEb', b)

  @overload(bool)
  def setQuoteStrings(self, b: bool) -> None:
    """
    Calls Qt's 'void QDebug::setQuoteStrings(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#setQuoteStrings

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QDebug::setQuoteStrings(bool b)
    self.uglySide.call('ritual_ZN6QDebug15setQuoteStringsEb', b)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDebug:
    """
    Gives a new QDebug made by Qt's copy constructor: a C++ QDebug of its
    own, which Python owns, holding what this one holds.
    """
    return QDebug(self)

  def __deepcopy__(self, memo: dict) -> QDebug:
    """As '__copy__': C++ copies a QDebug whole."""
    return QDebug(self)

  @overload(QChar)
  def __lshift__(self, t: QChar) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QChar t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QChar t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE5QChar', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(bool)
  def __lshift__(self, t: bool) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(bool t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(bool t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEb', t)
    return QDebug._cuteAt(address)

  @overload(str)
  def __lshift__(self, t: str) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(char t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(char t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEc', t.encode('latin-1'))
    return QDebug._cuteAt(address)

  @overload(int)
  def __lshift__(self, t: int) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(short t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : int
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(short t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEs', t)
    return QDebug._cuteAt(address)

  @overload(qfloat16)
  def __lshift__(self, t: qfloat16) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(qfloat16 t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : qfloat16
      Passed on as a value: Qt reads the C++ qfloat16, which stays Python's
      own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(qfloat16 t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE8qfloat16', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(float)
  def __lshift__(self, t: float) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(float t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : float
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(float t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEf', t)
    return QDebug._cuteAt(address)

  @overload(NoneType)
  def __lshift__(self, t: Optional[str]) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const char *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const char *t)
    address = self.uglySide.call('ritual_ZN6QDebuglsEPKc', self._bytesOf(t))
    return QDebug._cuteAt(address)

  @overload(QLatin1String)
  def __lshift__(self, t: QLatin1String) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QLatin1StringView t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QLatin1StringView t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE13QLatin1String', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(QByteArray)
  def __lshift__(self, t: QByteArray) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const QByteArray &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const QByteArray &t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsERK10QByteArray', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(QByteArrayView)
  def __lshift__(self, t: QByteArrayView) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QByteArrayView t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QByteArrayView t)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE14QByteArrayView', self._valueOf(t),
    )
    return QDebug._cuteAt(address)

  @overload(QTextStreamManipulator)
  def __lshift__(self, m: QTextStreamManipulator) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(QTextStreamManipulator m)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    m : QTextStreamManipulator
      Passed on as a value: Qt reads the C++ QTextStreamManipulator, which
      stays Python's own.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(QTextStreamManipulator m)
    address = self.uglySide.call(
        'ritual_ZN6QDebuglsE22QTextStreamManipulator', self._valueOf(m),
    )
    return QDebug._cuteAt(address)

  @overload(object)
  def __lshift__(self, t: object) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::operator<<(const char16_t *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#operator<<

    Parameters
    ----------

    t : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::operator<<(const char16_t *t)
    t = self._memoryOf(t, ctypes.c_ushort, False)
    address = self.uglySide.call('ritual_ZN6QDebuglsEPKDs', t[0])
    return QDebug._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QIODevice)
  @overload(NoneType)
  def __init__(self, device: Optional[QIODevice]) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QIODevice *device)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QIODevice *device)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1EP9QIODevice', self._addressOf(device),
    ))

  @overload(QString)
  def __init__(self, string: Optional[QString]) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QString *string)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QString *string)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1EP7QString', self._addressOf(string),
    ))

  @overload(QByteArray)
  def __init__(self, bytes: Optional[QByteArray]) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QByteArray *bytes)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    bytes : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDebug::QDebug(QByteArray *bytes)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1EP10QByteArray', self._addressOf(bytes),
    ))

  @overload(QtMsgType)
  def __init__(self, t: QtMsgType) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(QtMsgType t)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    t : QtMsgType
      Passed on as its number.
    """
    #  QDebug::QDebug(QtMsgType t)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1E9QtMsgType', t.value,
    ))

  @overload(THIS)
  def __init__(self, o: QDebug) -> None:
    """
    Notes what was given, for Qt's 'QDebug::QDebug(const QDebug &o)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#QDebug

    Parameters
    ----------

    o : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.
    """
    #  QDebug::QDebug(const QDebug &o)
    self._noteCreation(QDebug, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QDebugC1ERKS_', self._valueOf(o),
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

  @overload(int)
  def putUcs4(self, ucs4: int) -> None:
    """
    Calls Qt's 'void QDebug::putUcs4(uint ucs4)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putUcs4

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """
    #  void QDebug::putUcs4(uint ucs4)
    self.uglySide.call('ritual_ZN6QDebug7putUcs4Ej', ucs4)

  @overload(QChar, int)
  @overload(NoneType, int)
  def putString(self, begin: Optional[QChar], length: int) -> None:
    """
    Calls Qt's 'void QDebug::putString(const QChar *begin, size_t length)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putString

    Parameters
    ----------

    begin : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    length : int
      Passed on as it is.
    """
    #  void QDebug::putString(const QChar *begin, size_t length)
    self.uglySide.call(
        'ritual_ZN6QDebug9putStringEPK5QCharm',
        self._addressOf(begin), length,
    )

  @overload(bytes, Latin1Content)
  def putByteArray(self, begin: bytes, content: Latin1Content) -> None:
    """
    Calls Qt's 'void QDebug::putByteArray(const char *begin, size_t length,
    Latin1Content content)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putByteArray

    Parameters
    ----------

    begin : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    content : Latin1Content
      Passed on as its number.
    """
    #  void QDebug::putByteArray(const char *begin, size_t length,
    #      Latin1Content content)
    self.uglySide.call(
        'ritual_ZN6QDebug12putByteArrayEPKcmNS_13Latin1ContentE',
        begin, len(begin), content.value,
    )

  @overload(int, int)
  def putTimeUnit(self, num: int, den: int) -> None:
    """
    Calls Qt's 'void QDebug::putTimeUnit(qint64 num, qint64 den)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putTimeUnit

    Parameters
    ----------

    num : int
      Passed on as it is.

    den : int
      Passed on as it is.
    """
    #  void QDebug::putTimeUnit(qint64 num, qint64 den)
    self.uglySide.call('ritual_ZN6QDebug11putTimeUnitExx', num, den)

  @overload(object)
  def putInt128(self, i: object) -> None:
    """
    Calls Qt's 'void QDebug::putInt128(const void *i)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putInt128

    Parameters
    ----------

    i : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QDebug::putInt128(const void *i)
    i = self._memoryOf(i, None, False)
    self.uglySide.call('ritual_ZN6QDebug9putInt128EPKv', i[0])

  @overload(object)
  def putUInt128(self, i: object) -> None:
    """
    Calls Qt's 'void QDebug::putUInt128(const void *i)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putUInt128

    Parameters
    ----------

    i : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QDebug::putUInt128(const void *i)
    i = self._memoryOf(i, None, False)
    self.uglySide.call('ritual_ZN6QDebug10putUInt128EPKv', i[0])

  @overload(
      QtOrderingPrivate.QtOrderingTypeFlag, WAIT['Qt.partial_ordering'],
  )
  def putQtOrdering(
      self,
      flags: QtOrderingPrivate.QtOrderingTypeFlag,
      order: Qt.partial_ordering,
  ) -> None:
    """
    Calls Qt's 'void
    QDebug::putQtOrdering(QtOrderingPrivate::QtOrderingTypeFlag flags,
    Qt::partial_ordering order)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putQtOrdering

    Parameters
    ----------

    flags : QtOrderingPrivate.QtOrderingTypeFlag
      Passed on as its number.

    order : Qt.partial_ordering
      Passed on as a value: Qt reads the C++ Qt::partial_ordering, which
      stays Python's own.
    """
    #  void QDebug::putQtOrdering(QtOrderingPrivate::QtOrderingTypeFlag
    #      flags, Qt::partial_ordering order)
    self.uglySide.call(
        'ritual_ZN6QDebug13putQtOrderingE6QFlagsIN17QtOrderingPrivate14QtOr'
        'deringTypeEEN2Qt16partial_orderingE',
        flags.value, self._valueOf(order),
    )

  @overload(THIS)
  def swap(self, other: QDebug) -> None:
    """
    Calls Qt's 'void QDebug::swap(QDebug &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#swap

    Parameters
    ----------

    other : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDebug::swap(QDebug &other)
    self.uglySide.call('ritual_ZN6QDebug4swapERS_', self._addressOf(other))

  def resetFormat(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::resetFormat()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#resetFormat

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::resetFormat()
    address = self.uglySide.call('ritual_ZN6QDebug11resetFormatEv')
    return QDebug._cuteAt(address)

  def space(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::space()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#space

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::space()
    address = self.uglySide.call('ritual_ZN6QDebug5spaceEv')
    return QDebug._cuteAt(address)

  def nospace(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::nospace()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#nospace

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::nospace()
    address = self.uglySide.call('ritual_ZN6QDebug7nospaceEv')
    return QDebug._cuteAt(address)

  def maybeSpace(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::maybeSpace()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#maybeSpace

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::maybeSpace()
    address = self.uglySide.call('ritual_ZN6QDebug10maybeSpaceEv')
    return QDebug._cuteAt(address)

  @overload(int)
  def verbosity(self, verbosityLevel: int) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::verbosity(int verbosityLevel)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#verbosity

    Parameters
    ----------

    verbosityLevel : int
      Passed on as it is.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::verbosity(int verbosityLevel)
    address = self.uglySide.call(
        'ritual_ZN6QDebug9verbosityEi', verbosityLevel,
    )
    return QDebug._cuteAt(address)

  @overload()
  def verbosity(self) -> int:
    """
    Calls Qt's 'int QDebug::verbosity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#verbosity
    """
    #  int QDebug::verbosity() const
    return self.uglySide.call('ritual_ZNK6QDebug9verbosityEv')

  def quote(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::quote()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#quote

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::quote()
    address = self.uglySide.call('ritual_ZN6QDebug5quoteEv')
    return QDebug._cuteAt(address)

  def noquote(self) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::noquote()'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#noquote

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::noquote()
    address = self.uglySide.call('ritual_ZN6QDebug7noquoteEv')
    return QDebug._cuteAt(address)

  @overload(str)
  def maybeQuote(self, c: str) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::maybeQuote(char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#maybeQuote

    Parameters
    ----------

    c : str
      A single letter, a 'str' of one letter, passed on as the one byte C has
      for it.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::maybeQuote(char c)
    address = self.uglySide.call(
        'ritual_ZN6QDebug10maybeQuoteEc', c.encode('latin-1'),
    )
    return QDebug._cuteAt(address)

  @overload(str, str, int, int, object)
  @overload(str, str, int, NoneType, object)
  @overload(str, NoneType, int, int, object)
  @overload(str, NoneType, int, NoneType, object)
  @overload(NoneType, str, int, int, object)
  @overload(NoneType, str, int, NoneType, object)
  @overload(NoneType, NoneType, int, int, object)
  @overload(NoneType, NoneType, int, NoneType, object)
  def putTupleLikeImplImpl(
      self,
      ns: Optional[str],
      what: Optional[str],
      n: int,
      ops: Optional[int],
      data: object,
  ) -> Optional[QDebug]:
    """
    Calls Qt's 'QDebug &QDebug::putTupleLikeImplImpl(const char *ns, const
    char *what, size_t n, StreamTypeErased *ops, const void **data)'.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putTupleLikeImplImpl

    Parameters
    ----------

    ns : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    what : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    n : int
      Passed on as it is.

    ops : Optional[int]
      The address of a 'QDebug::StreamTypeErased', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[QDebug]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDebug &QDebug::putTupleLikeImplImpl(const char *ns, const char *what,
    #      size_t n, StreamTypeErased *ops, const void **data)
    data = self._memoryOf(data, ctypes.c_void_p, True)
    address = self.uglySide.call(
        'ritual_ZN6QDebug20putTupleLikeImplImplEPKcS1_mPPFvRS_PKvEPS4_',
        self._bytesOf(ns), self._bytesOf(what), n, ops, data[0],
    )
    return QDebug._cuteAt(address)

  @overload(str, str, tuple)
  @overload(str, NoneType, tuple)
  @overload(NoneType, str, tuple)
  @overload(NoneType, NoneType, tuple)
  def putTupleLike(
      self,
      ns: Optional[str],
      what: Optional[str],
      t: tuple,
  ) -> QDebug:
    """
    Writes a tuple as C++ writes a tuple-like, its name and then its
    elements in brackets, as 'std::pair(1, "a")', as Qt's template 'QDebug
    &QDebug::putTupleLike<TupleLike>(const char *ns, const char *what,
    const TupleLike &t)' does. Written by hand, in Python as Qt writes
    it: 'putTupleLikeImpl' with the place of every element, which C++
    counts as it compiles and Python reads off the tuple,
    'range(len(t))'. Python's form of a tuple-like of C++ is a tuple; the
    type of each element is that of the element, as C++ takes it.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putTupleLike

    Parameters
    ----------

    ns : Optional[str]
      The namespace of the name, as 'std', written with '::' after it.
      Passed on as the bytes of the text. None, as no text, and '' leave
      it out.

    what : Optional[str]
      The name, as 'pair'. Passed on as the bytes of the text. None is
      passed on as no text.

    t : tuple
      The tuple-like: a tuple, of any length. What each element is taken
      as is said at 'putTupleLikeImpl'.

    Returns
    -------

    QDebug
      This QDebug, as Qt gives it back.

    Raises
    ------

    TypeError
      As 'putTupleLikeImpl'. Nothing is written then.

    OverflowError
      As 'putTupleLikeImpl'.

    ValueError
      As 'putTupleLikeImpl'.
    """
    #  QDebug &QDebug::putTupleLike<TupleLike>(const char *ns, const char
    #      *what, const TupleLike &t)
    return self.putTupleLikeImpl(ns, what, t, range(len(t)))

  @overload(str, str, tuple, object)
  @overload(str, NoneType, tuple, object)
  @overload(NoneType, str, tuple, object)
  @overload(NoneType, NoneType, tuple, object)
  def putTupleLikeImpl(
      self,
      ns: Optional[str],
      what: Optional[str],
      t: tuple,
      indexes: Any,
  ) -> QDebug:
    """
    Writes elements of a tuple as C++ writes a tuple-like, as Qt's
    template 'QDebug &QDebug::putTupleLikeImpl<TupleLike, Is...>(const
    char *ns, const char *what, const TupleLike &t,
    std::index_sequence<Is...>)' does: the inner step of Qt's
    'putTupleLike', which hands it the place of every element. Written by
    hand. Qt's template makes, for each place, the function writing an
    element of that type ('streamTypeErased<T>') and the address of the
    element, and hands both rows to its 'putTupleLikeImplImpl'. So does a
    ritual written by hand, with the QMetaType of each element standing
    for its type.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#putTupleLikeImpl

    What an element is taken as
    ---------------------------

    The type of each element is that of the element, as C++ takes it,
    found as for 'toString': a bool, an int ('int', or 'qlonglong' where
    it does not fit in one), a float, a str, bytes, one of cutienator's
    sized numbers, a value of a class of Qt, a QObject ('QObject *'), a
    QVariant, a list or a dict. A tuple among the elements is taken as a
    list is, a 'QVariantList', and not as a tuple-like again.

    Parameters
    ----------

    ns : Optional[str]
      The namespace of the name, as for 'putTupleLike'.

    what : Optional[str]
      The name, as for 'putTupleLike'.

    t : tuple
      The tuple-like: a tuple.

    indexes : Any
      The places of the elements to write, in the order they are written:
      a range, a tuple or a list of ints, each from 0 to below 'len(t)'.
      It stands for C++'s 'std::index_sequence<Is...>', the numbers C++
      fixes as it compiles; 'putTupleLike' gives 'range(len(t))'.

    Returns
    -------

    QDebug
      This QDebug, as Qt gives it back.

    Raises
    ------

    TypeException
      'indexes' is no range, tuple or list.

    TypeError
      A place is no int; or an element is of a type Qt has no QMetaType
      of, as None or a member of an enum, or of one with no operator
      writing it to a QDebug, where C++ does not compile. Nothing is
      written then.

    IndexError
      A place is outside the tuple, where C++ does not compile.

    OverflowError
      An element is an int that no 'qlonglong' holds, or holds one in a
      list or a dict.

    ValueError
      'ns' or 'what' holds a zero character, where C's text ends: Qt
      would write only what is before it.
    """
    if not isinstance(indexes, (range, tuple, list)):
      raise TypeException('indexes', indexes, range, tuple, list)
    for text in (ns, what):
      if text is not None and '\x00' in text:
        infoSpec = """Qt's 'QDebug::putTupleLikeImpl' reads text as C
        has it, which ends at its first zero character: %r would be cut
        there."""
        raise ValueError(' '.join((infoSpec % text).split()))
    erased = []
    for index in indexes:
      if isinstance(index, bool) or not isinstance(index, int):
        infoSpec = """Qt's 'QDebug::putTupleLikeImpl' takes the places
        of the elements as whole numbers, not a '%s'."""
        info = infoSpec % type(index).__name__
        raise TypeError(' '.join(info.split()))
      if not 0 <= index < len(t):
        infoSpec = """Qt's 'QDebug::putTupleLikeImpl' was given the place
        %d, which is outside the tuple: its length is %d."""
        info = infoSpec % (index, len(t))
        raise IndexError(' '.join(info.split()))
      #  What is held until the ritual has read it, the QMetaType and the
      #  address of the element.
      erased.append(QDebug._findErased(t[index]))
    count = len(erased)
    types = (ctypes.c_void_p * count)(
        *[QDebug._valueOf(each[1]) for each in erased])
    objects = (ctypes.c_void_p * count)(*[each[2] for each in erased])
    #  QDebug &QDebug::putTupleLikeImpl<TupleLike, Is...>(const char *ns,
    #      const char *what, const TupleLike &t, std::index_sequence<Is...>)
    self.uglySide.call(
        'ritual_cute_debug_put_tuple_like',
        self._bytesOf(ns), self._bytesOf(what), count,
        ctypes.addressof(types), ctypes.addressof(objects),
    )
    return self

  @staticmethod
  @overload(THIS, object, type)
  def streamTypeErased(d: QDebug, obj: Any, cls: type) -> None:
    """
    Writes a value to a QDebug as its type writes it, as 'd << value', as
    Qt's template 'static void QDebug::streamTypeErased<T>(QDebug &d,
    const void *obj)' does, which reads a 'T' at an address and is what
    Qt's 'toString', 'toBytes' and 'putTupleLike' write each value by:
    'streamTypeErased<QUrl>(d, &url)' is 'QDebug.streamTypeErased(d, url,
    QUrl)'. Written by hand. C++ writes the type in angle brackets, so it
    comes after the value. The value stands in the place of its address,
    and has to be one of the type: C++ reads whatever lies at the address
    as one, and Python refuses anything else. An 'int', a 'double', a
    'bool', a 'QString' and a 'QByteArray' go by the rituals of Qt's own
    'streamTypeErased<T>' for them; any other type by a ritual written
    by hand, with the operator its QMetaType has
    ('QMetaType::debugStream').

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#streamTypeErased

    What the type stands for
    ------------------------

    - bool, int, float, str, bytes: 'bool', 'int', 'double', 'QString',
      'QByteArray'. The value is one of that class of Python; for int, a
      whole number that C++'s 'int' holds, and no bool.
    - One of cutienator's sized numbers, as 'quint8' or 'qint64': the
      number of C++ of that width and sign. The value is a whole number
      it holds, a plain int too, and no bool.
    - A cute class of a value of Qt, as QUrl, QVariant or 'QList[int]':
      that class of Qt. The value is an object of it.
    - A QObject class: the address of one, as 'QTimer *', written by Qt's
      operator for 'const QObject *'. The value is an object of it, or
      None for the null address, written 'QObject(0x0)' as in C++.
    - list, dict: 'QVariantList', 'QVariantMap'. The value is a list or a
      tuple, or a dict with text keys; a list of text alone is a
      'QVariantList' too. QStringList takes a list of text, an empty one
      too.

    Parameters
    ----------

    d : QDebug
      The QDebug written to. Qt reads and changes the C++ QDebug, which
      stays Python's own.

    obj : Any
      The value.

    cls : type
      The type the value is written as.

    Raises
    ------

    TypeError
      The value is none of the type; Qt has no QMetaType of the type, as
      of a tuple or an enum; or the type has no operator writing it to a
      QDebug, where C++ does not compile. Nothing is written then.

    OverflowError
      The value is a whole number the type cannot hold.
    """
    from ..cute import CuteNumber, CuteValue
    from . import QMetaType, QObject, QStringList, QVariant
    sized = issubclass(cls, CuteNumber) and cls.__qt_type__ is not None
    value = obj
    if cls is int or sized:
      if isinstance(obj, bool) or not isinstance(obj, int):
        infoSpec = """Qt's 'QDebug::streamTypeErased<%s>' reads a whole
        number, not a '%s'."""
        info = infoSpec % (cls.__name__, type(obj).__name__)
        raise TypeError(' '.join(info.split()))
      if sized:
        value = cls(obj)
      elif not -2 ** 31 <= obj < 2 ** 31:
        infoSpec = """C++'s 'int' holds %d to %d, not %d."""
        raise OverflowError(infoSpec % (-2 ** 31, 2 ** 31 - 1, obj))
      else:
        value = int(obj)
    elif cls is QStringList and isinstance(obj, (list, tuple)):
      #  The 'QStringList' asked for, an empty one too; an element that is
      #  no text is refused by QStringList with TypeError.
      value = QStringList(list(obj))
    if cls in (list, dict):
      kinds = (list, tuple) if cls is list else (dict,)
      if not isinstance(obj, kinds):
        infoSpec = """Qt's 'QDebug::streamTypeErased<%s>' reads a '%s',
        not a '%s'."""
        wanted = 'QVariantList' if cls is list else 'QVariantMap'
        info = infoSpec % (cls.__name__, wanted, type(obj).__name__)
        raise TypeError(' '.join(info.split()))
      #  The 'QVariantList' or 'QVariantMap' asked for, a list of text
      #  alone too, which 'QVariant.fromValue' makes a 'QStringList'.
      QDebug._refuseWide(obj)
      held = CuteValue._variantOfKind(cls, obj)
      QDebug._streamErasedBy(d, held.metaType(), held.constData())
      return
    if obj is None and issubclass(cls, QObject):
      #  The null address of the class, which C++ writes as
      #  'QObject(0x0)'.
      null = ctypes.c_void_p(None)
      held = QVariant._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', QVariant.__qobject_star__,
          ctypes.addressof(null)))
      QDebug._streamErasedBy(d, held.metaType(), held.constData())
      return
    held, target, place = QDebug._findErased(value)
    if issubclass(cls, QObject):
      wanted = '%s *' % cls.__name__
      fits = isinstance(obj, cls)
    elif sized:
      wanted = cls.__qt_type__
      fits = target.name() == wanted
    else:
      asked = QMetaType.fromType(cls)
      wanted = asked.name()
      fits = True if target == asked else False
    if not fits:
      infoSpec = """Qt's 'QDebug::streamTypeErased<%s>' reads C++'s '%s',
      and the '%s' given is C++'s '%s'."""
      found = target.name()
      if isinstance(obj, QObject):
        found = '%s *' % type(obj).__name__
      info = infoSpec % (cls.__name__, wanted, type(obj).__name__, found)
      raise TypeError(' '.join(info.split()))
    QDebug._streamErasedBy(d, target, place)

  @staticmethod
  def _streamErasedBy(d: QDebug, target: Any, place: int) -> None:
    """Writes the value at an address to a QDebug by its QMetaType: by
    the ritual of Qt's own 'streamTypeErased<T>' where there is one for
    the type, else by the ritual written by hand for any type. The
    caller holds what is at the address until it is written. Written by
    hand, for 'streamTypeErased'."""
    #  The rituals of Qt's own 'streamTypeErased<T>', by the name
    #  QMetaType has for T (written by hand on 2026-11-25).
    own = {
        'int': 'ritual_ZN6QDebug16streamTypeErasedIiEEvRS_PKv',
        'double': 'ritual_ZN6QDebug16streamTypeErasedIdEEvRS_PKv',
        'bool': 'ritual_ZN6QDebug16streamTypeErasedIbEEvRS_PKv',
        'QString': 'ritual_ZN6QDebug16streamTypeErasedI7QStringEEvRS_PKv',
        'QByteArray':
            'ritual_ZN6QDebug16streamTypeErasedI10QByteArrayEEvRS_PKv',
    }.get(target.name(), None)
    if own is not None:
      #  static void QDebug::streamTypeErased<T>(QDebug &d, const void
      #      *obj)
      Rituals.callFrom('QtCore', own, QDebug._valueOf(d), place)
      return
    Rituals.callFrom(
        'QtCore', 'ritual_cute_debug_stream_erased',
        QDebug._valueOf(d), QDebug._valueOf(target), place)

  @staticmethod
  def _findErased(value: Any) -> Tuple[Any, Any, int]:
    """Gives what a ritual writing a value to a QDebug by its type takes:
    what is held until the ritual has read it, the QMetaType of the value
    and the address of the value. The type is found as C++ takes 'T'
    from an argument, as 'toString' says it. A value of a class of Qt, a
    QVariant too, is read where it is; a QObject, and a value Python has
    as its own, in the QVariant 'QVariant.fromValue' makes of it.
    Written by hand, for 'streamTypeErased' and 'putTupleLikeImpl'.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value, or its type has no operator
      writing it to a QDebug.

    OverflowError
      An int in the value is one that no 'qlonglong' holds."""
    from . import QMetaType, QObject, QVariant
    QDebug._refuseWide(value)
    qtClass = getattr(type(value), '__qt_class__', None)
    if isinstance(qtClass, str) and not isinstance(value, QObject):
      held = value
      target = QMetaType.fromType(type(value))
      place = value._addressAs(qtClass)
    else:
      held = QVariant.fromValue(value)
      target, place = held.metaType(), held.constData()
    if not (isinstance(value, QObject)
            or target.hasRegisteredDebugStreamOperator()):
      infoSpec = """Qt has no operator writing a '%s' to a QDebug, so
      'QDebug' has no text of it; C++ does not compile it either."""
      raise TypeError(' '.join((infoSpec % target.name()).split()))
    return held, target, place

  @staticmethod
  def toBytes(object: Any) -> QByteArray:
    """
    Gives a value as the bytes QDebug writes for it, the text in UTF-8, as
    Qt's template 'static QByteArray QDebug::toBytes<T>(const T &object)'.
    Written by hand, as 'toString', which says what is taken and how.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#toBytes

    Parameters
    ----------

    object : Any
      The value.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      As 'toString'.

    OverflowError
      As 'toString'.
    """
    from . import QByteArray
    return QByteArray._cuteOwning(QDebug._streamBy(1, object))

  @staticmethod
  def toString(object: Any) -> str:
    """
    Gives a value as the text QDebug writes for it, as Qt's template
    'static QString QDebug::toString<T>(const T &object)'. Written by
    hand. C++ takes 'T' from the argument, and so does Python: it is the
    type of the value given, so 'QDebug.toString(5)' is
    'QDebug::toString<int>(5)'. An 'int', a 'double', a 'bool', a
    'QString' and a 'QByteArray' go by the rituals of Qt's own
    'toString<T>' for them. Any other type goes as Qt's 'toStringImpl'
    writes it: streamed to a QDebug with no spaces ('nospace') by the
    operator its QMetaType has ('QMetaType::debugStream'), by a ritual
    written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qdebug.html#toString

    What the value is taken as
    --------------------------

    - bool, float, str, bytes: 'bool', 'double', 'QString', 'QByteArray'.
    - int: 'int', or 'qlonglong' where it does not fit in one, as C++
      types a literal. One of cutienator's sized numbers, as 'quint8' or
      'qint64': the type of C++ it stands for.
    - A value of a class of Qt, as a QUrl or a 'QList[int]': its class.
      Qt reads it where it is, as C++ reads 'const T &'.
    - A QObject: 'QObject *', written by Qt's operator for 'const QObject
      *', as 'QTimer(0x55d0, name = "tick")', also where the class has an
      operator of its own in C++, as QWidget has.
    - A list or a tuple (of text alone as a 'QStringList') and a dict
      with text keys: 'QVariantList' and 'QVariantMap'.
    - A QVariant: 'QVariant', as 'QVariant(int, 5)'.

    Parameters
    ----------

    object : Any
      The value.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    TypeError
      Qt has no QMetaType of the type of the value, as of None or of a
      member of an enum, or the type has no operator writing it to a
      QDebug, where C++ does not compile.

    OverflowError
      The value is an int that no 'qlonglong' holds, or holds one in a
      list or a dict; a 'quint64' is taken as 'qulonglong'.
    """
    return QDebug._streamBy(0, object)

  #  The rituals of Qt's own 'toString<T>' and 'toBytes<T>', in that
  #  order, by the name QMetaType has for T; and the two rituals for any
  #  other type (by hand, 2026-12-06).
  __stream_rituals__ = {
      'int': ('ritual_ZN6QDebug8toStringIiEE7QStringRKT_',
              'ritual_ZN6QDebug7toBytesIiEE10QByteArrayRKT_'),
      'double': ('ritual_ZN6QDebug8toStringIdEE7QStringRKT_',
                 'ritual_ZN6QDebug7toBytesIdEE10QByteArrayRKT_'),
      'bool': ('ritual_ZN6QDebug8toStringIbEE7QStringRKT_',
               'ritual_ZN6QDebug7toBytesIbEE10QByteArrayRKT_'),
      'QString': ('ritual_ZN6QDebug8toStringI7QStringEES1_RKT_',
                  'ritual_ZN6QDebug7toBytesI7QStringEE10QByteArrayRKT_'),
      'QByteArray': ('ritual_ZN6QDebug8toStringI10QByteArrayEE7QStringRKT_',
                     'ritual_ZN6QDebug7toBytesI10QByteArrayEES1_RKT_'),
  }

  __stream_by_type__ = (
      'ritual_cute_debug_to_string', 'ritual_cute_debug_to_bytes')

  @staticmethod
  def _refuseWide(value: Any) -> None:
    """Refuses an int that no 'qlonglong' holds, the value itself or one
    in a list, a tuple or a dict in it: 'QVariant.fromValue' takes such
    an int as another number. Written by hand, for 'toString' and
    'toBytes'.

    Raises
    ------

    OverflowError
      There is such an int."""
    from ..cute import CuteNumber, qint64
    if isinstance(value, dict):
      value = [*value.values()]
    if isinstance(value, (list, tuple)):
      for each in value:
        QDebug._refuseWide(each)
    elif isinstance(value, int) and not isinstance(
        value, (bool, CuteNumber)):
      qint64(value)

  @staticmethod
  def _streamBy(which: int, object: Any) -> Any:
    """Gives what the ritual of 'toString' (0) or 'toBytes' (1) gives for
    a value: that of Qt's own instance of the template where the ritual
    file has one for its type, else the one written by hand, with the
    QMetaType and the address of the value. The type is found as C++
    takes 'T' from the argument. A value of a class of Qt, a QVariant
    too, is read where it is, as C++ reads 'const T &'; a QObject, and a
    value Python has as its own, in the QVariant 'QVariant.fromValue'
    makes of it. Written by hand.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value, or its type has no operator
      writing it to a QDebug.

    OverflowError
      An int in the value is one that no 'qlonglong' holds."""
    from . import QMetaType, QObject, QVariant
    QDebug._refuseWide(object)
    qtClass = getattr(type(object), '__qt_class__', None)
    if isinstance(qtClass, str) and not isinstance(object, QObject):
      held = object
      target = QMetaType.fromType(type(object))
      place = object._addressAs(qtClass)
    else:
      #  The QVariant is held until the ritual has read what is in it.
      held = QVariant.fromValue(object)
      target, place = held.metaType(), held.constData()
    own = QDebug.__stream_rituals__.get(target.name(), None)
    if own is not None:
      return Rituals.callFrom('QtCore', own[which], place)
    if not (isinstance(object, QObject)
            or target.hasRegisteredDebugStreamOperator()):
      infoSpec = """Qt has no operator writing a '%s' to a QDebug, so
      'QDebug' has no text of it; C++ does not compile it either."""
      raise TypeError(' '.join((infoSpec % target.name()).split()))
    return Rituals.callFrom(
        'QtCore', QDebug.__stream_by_type__[which],
        QDebug._valueOf(target), place)
