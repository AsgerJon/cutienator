"""
QUtf8 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qstringconverter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QUtf8 to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QByteArray, QByteArrayView, QChar, QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QChar = WAIT['QChar']
  QLatin1String = WAIT['QLatin1String']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUtf8(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUtf8: a plain Python object standing in front of one
  C++ QUtf8.

  C++ hands a QUtf8 around as a copy, so every C++ QUtf8 behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUtf8 that has a ritual and that Python can call so
  far, 5 names in all: 'convertToUnicode', 'convertFromUnicode',
  'convertFromLatin1', 'isValidUtf8', 'compareUtf8'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUtf8::~QUtf8()': the destructor: Python removes its C++ QUtf8 by
    it, and has no other use for it.

  What has no ritual
  ------------------

  6 of the 20 functions Qt declares: 2 takes or gives a type that cannot be
  passed yet; 2 a template; 1 Qt's library has no name for it, and its code
  in Qt's source does not compile apart from its file; 1 leans on 'char*
  QUtf8.

  What to expect
  --------------

  - The C++ QUtf8 is created at the first use, not by 'QUtf8(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUtf8 back gives a copy the ritual made for Python,
    in a new cute QUtf8.
  """

  #  The classes Qt writes inside QUtf8, each a class in here as in C++.

  class ValidUtf8Result(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QUtf8::ValidUtf8Result: a plain Python object
    standing in front of one C++ QUtf8::ValidUtf8Result.

    C++ hands a QUtf8::ValidUtf8Result around as a copy, so every C++
    QUtf8::ValidUtf8Result behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QUtf8::ValidUtf8Result yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QUtf8::ValidUtf8Result that Python can read are attributes, 2 in all:
    'isValidUtf8', 'isValidAscii'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QUtf8::ValidUtf8Result::~ValidUtf8Result()': the destructor:
      Python removes its C++ QUtf8::ValidUtf8Result by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QUtf8::ValidUtf8Result is created at the first use, not by
      'QUtf8::ValidUtf8Result(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QUtf8::ValidUtf8Result back gives a copy the ritual
      made for Python, in a new cute QUtf8::ValidUtf8Result.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QUtf8::ValidUtf8Result'

    #  Qt's '~QUtf8::ValidUtf8Result()'. Naming it makes this a value class:
    #  Python owns every C++ QUtf8::ValidUtf8Result behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN5QUtf815ValidUtf8ResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QUtf8::ValidUtf8Result, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    isValidUtf8 = Field()
    isValidAscii = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isValidUtf8.GET
    def _getIsValidUtf8(self) -> bool:
      """
      Reads Qt's data member 'bool QUtf8::ValidUtf8Result::isValidUtf8'.
      """
      #  reads the data member bool QUtf8::ValidUtf8Result::isValidUtf8
      return self.uglySide.call(
          'ritual_get_5QUtf815ValidUtf8Result11isValidUtf8',
      )

    @isValidAscii.GET
    def _getIsValidAscii(self) -> bool:
      """
      Reads Qt's data member 'bool QUtf8::ValidUtf8Result::isValidAscii'.
      """
      #  reads the data member bool QUtf8::ValidUtf8Result::isValidAscii
      return self.uglySide.call(
          'ritual_get_5QUtf815ValidUtf8Result12isValidAscii',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isValidUtf8.SET
    def _setIsValidUtf8(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QUtf8::ValidUtf8Result::isValidUtf8'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isValidUtf8', value, bool)
      #  writes the data member bool QUtf8::ValidUtf8Result::isValidUtf8
      self.uglySide.call(
          'ritual_set_5QUtf815ValidUtf8Result11isValidUtf8', value,
      )

    @isValidAscii.SET
    def _setIsValidAscii(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QUtf8::ValidUtf8Result::isValidAscii'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isValidAscii', value, bool)
      #  writes the data member bool QUtf8::ValidUtf8Result::isValidAscii
      self.uglySide.call(
          'ritual_set_5QUtf815ValidUtf8Result12isValidAscii', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ValidUtf8Result:
      """
      Gives a new QUtf8::ValidUtf8Result made by Qt's copy constructor: a C++
      QUtf8::ValidUtf8Result of its own, which Python owns, holding what this
      one holds.
      """
      return QUtf8.ValidUtf8Result(self)

    def __deepcopy__(self, memo: dict) -> ValidUtf8Result:
      """As '__copy__': C++ copies a QUtf8::ValidUtf8Result whole."""
      return QUtf8.ValidUtf8Result(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QUtf8::ValidUtf8Result::ValidUtf8Result()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qutf8-validutf8result.html#ValidUtf8Result
      """
      #  QUtf8::ValidUtf8Result::ValidUtf8Result()
      self._noteCreation(QUtf8.ValidUtf8Result, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN5QUtf815ValidUtf8ResultC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QUtf8.ValidUtf8Result) -> None:
      """
      Notes what was given, for Qt's
      'QUtf8::ValidUtf8Result::ValidUtf8Result(const QUtf8::ValidUtf8Result
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qutf8-validutf8result.html#ValidUtf8Result

      Parameters
      ----------

      other : QUtf8.ValidUtf8Result
        Passed on as a value: Qt reads the C++ QUtf8::ValidUtf8Result, which
        stays Python's own.
      """
      #  QUtf8::ValidUtf8Result::ValidUtf8Result(const QUtf8::ValidUtf8Result
      #      &other)
      self._noteCreation(QUtf8.ValidUtf8Result, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN5QUtf815ValidUtf8ResultC1ERKS0_',
          self._valueOf(other),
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
  @overload(QChar, QByteArrayView)
  @overload(NoneType, QByteArrayView)
  def convertToUnicode(
      buffer: Optional[QChar],
      in_: QByteArrayView,
  ) -> Optional[QChar]:
    """
    Calls Qt's 'QChar *QUtf8::convertToUnicode(QChar *buffer, QByteArrayView
    in)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertToUnicode

    Parameters
    ----------

    buffer : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChar *QUtf8::convertToUnicode(QChar *buffer, QByteArrayView in)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QUtf816convertToUnicodeEP5QChar14QByteArrayView',
        CuteMixin._addressOf(buffer), CuteMixin._valueOf(in_),
    )
    from . import QChar
    return QChar._cuteAt(address)

  @staticmethod
  @overload(QByteArrayView)
  def convertToUnicode(in_: QByteArrayView) -> str:
    """
    Calls Qt's 'QString QUtf8::convertToUnicode(QByteArrayView in)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertToUnicode

    Parameters
    ----------

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUtf8::convertToUnicode(QByteArrayView in)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf816convertToUnicodeE14QByteArrayView',
        CuteMixin._valueOf(in_),
    )

  @staticmethod
  @overload(QByteArrayView, int)
  @overload(QByteArrayView, NoneType)
  def convertToUnicode(in_: QByteArrayView, state: Optional[int]) -> str:
    """
    Calls Qt's 'QString QUtf8::convertToUnicode(QByteArrayView in,
    QStringConverter::State *state)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertToUnicode

    Parameters
    ----------

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUtf8::convertToUnicode(QByteArrayView in,
    #      QStringConverter::State *state)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QUtf816convertToUnicodeE14QByteArrayViewPN20QStringConve'
        'rterBase5StateE',
        CuteMixin._valueOf(in_), state,
    )

  @staticmethod
  @overload(QChar, QByteArrayView, int)
  @overload(QChar, QByteArrayView, NoneType)
  @overload(NoneType, QByteArrayView, int)
  @overload(NoneType, QByteArrayView, NoneType)
  def convertToUnicode(
      out: Optional[QChar],
      in_: QByteArrayView,
      state: Optional[int],
  ) -> Optional[QChar]:
    """
    Calls Qt's 'QChar *QUtf8::convertToUnicode(QChar *out, QByteArrayView in,
    QStringConverter::State *state)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertToUnicode

    Parameters
    ----------

    out : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChar *QUtf8::convertToUnicode(QChar *out, QByteArrayView in,
    #      QStringConverter::State *state)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QUtf816convertToUnicodeEP5QChar14QByteArrayViewPN20QStri'
        'ngConverterBase5StateE',
        CuteMixin._addressOf(out), CuteMixin._valueOf(in_), state,
    )
    from . import QChar
    return QChar._cuteAt(address)

  @staticmethod
  @overload(str)
  def convertFromUnicode(in_: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUtf8::convertFromUnicode(QStringView in)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertFromUnicode

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUtf8::convertFromUnicode(QStringView in)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf818convertFromUnicodeE11QStringView', in_,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(object, str)
  def convertFromUnicode(dst: object, in_: str) -> Optional[int]:
    """
    Calls Qt's 'char *QUtf8::convertFromUnicode(char *dst, QStringView in)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertFromUnicode

    Parameters
    ----------

    dst : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QUtf8::convertFromUnicode(char *dst, QStringView in)
    dst = CuteMixin._memoryOf(dst, ctypes.c_char, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf818convertFromUnicodeEPc11QStringView',
        dst[0], in_,
    )

  @staticmethod
  @overload(str, int)
  @overload(str, NoneType)
  def convertFromUnicode(in_: str, state: Optional[int]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUtf8::convertFromUnicode(QStringView in,
    QStringConverter::State *state)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertFromUnicode

    Parameters
    ----------

    in_ : str
      Passed on as it is: a QString is made of it for the call.

    state : Optional[int]
      The address of a 'QStringConverter::State', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUtf8::convertFromUnicode(QStringView in,
    #      QStringConverter::State *state)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QUtf818convertFromUnicodeE11QStringViewPN20QStringConver'
        'terBase5StateE',
        in_, state,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(object, QLatin1String)
  def convertFromLatin1(out: object, in_: QLatin1String) -> Optional[int]:
    """
    Calls Qt's 'char *QUtf8::convertFromLatin1(char *out, QLatin1StringView
    in)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#convertFromLatin1

    Parameters
    ----------

    out : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    in_ : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QUtf8::convertFromLatin1(char *out, QLatin1StringView in)
    out = CuteMixin._memoryOf(out, ctypes.c_char, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf817convertFromLatin1EPc13QLatin1String',
        out[0], CuteMixin._valueOf(in_),
    )

  @staticmethod
  @overload(QByteArrayView)
  def isValidUtf8(in_: QByteArrayView) -> ValidUtf8Result:
    """
    Calls Qt's 'ValidUtf8Result QUtf8::isValidUtf8(QByteArrayView in)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#isValidUtf8

    Parameters
    ----------

    in_ : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    ValidUtf8Result
      A new cute QUtf8::ValidUtf8Result around the copy Qt gave back. Python
      owns it.
    """
    #  ValidUtf8Result QUtf8::isValidUtf8(QByteArrayView in)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf811isValidUtf8E14QByteArrayView',
        CuteMixin._valueOf(in_),
    )
    return QUtf8.ValidUtf8Result._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView, str)
  @overload(QByteArrayView, str, Qt.CaseSensitivity)
  def compareUtf8(
      utf8: QByteArrayView,
      utf16: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QUtf8::compareUtf8(QByteArrayView utf8, QStringView
    utf16, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#compareUtf8

    Parameters
    ----------

    utf8 : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    utf16 : str
      Passed on as it is: a QString is made of it for the call.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QUtf8::compareUtf8(QByteArrayView utf8, QStringView utf16,
    #      Qt::CaseSensitivity cs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QUtf811compareUtf8E14QByteArrayView11QStringViewN2Qt15Ca'
        'seSensitivityE',
        CuteMixin._valueOf(utf8), utf16, cs.value,
    )

  @staticmethod
  @overload(QByteArrayView, QLatin1String)
  @overload(QByteArrayView, QLatin1String, Qt.CaseSensitivity)
  def compareUtf8(
      utf8: QByteArrayView,
      s: QLatin1String,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> int:
    """
    Calls Qt's 'int QUtf8::compareUtf8(QByteArrayView utf8, QLatin1StringView
    s, Qt::CaseSensitivity cs)'.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#compareUtf8

    Parameters
    ----------

    utf8 : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  int QUtf8::compareUtf8(QByteArrayView utf8, QLatin1StringView s,
    #      Qt::CaseSensitivity cs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN5QUtf811compareUtf8E14QByteArrayView13QLatin1StringN2Qt15'
        'CaseSensitivityE',
        CuteMixin._valueOf(utf8), CuteMixin._valueOf(s), cs.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUtf8'

  #  Qt's '~QUtf8()'. Naming it makes this a value class: Python owns every
  #  C++ QUtf8 behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QUtf8D1Ev'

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

  def __copy__(self) -> QUtf8:
    """
    Gives a new QUtf8 made by Qt's copy constructor: a C++ QUtf8 of its own,
    which Python owns, holding what this one holds.
    """
    return QUtf8(self)

  def __deepcopy__(self, memo: dict) -> QUtf8:
    """As '__copy__': C++ copies a QUtf8 whole."""
    return QUtf8(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUtf8::QUtf8()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#QUtf8
    """
    #  QUtf8::QUtf8()
    self._noteCreation(QUtf8, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf8C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUtf8) -> None:
    """
    Notes what was given, for Qt's 'QUtf8::QUtf8(const QUtf8 &other)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qutf8.html#QUtf8

    Parameters
    ----------

    other : QUtf8
      Passed on as a value: Qt reads the C++ QUtf8, which stays Python's own.
    """
    #  QUtf8::QUtf8(const QUtf8 &other)
    self._noteCreation(QUtf8, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUtf8C1ERKS_', self._valueOf(other),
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
