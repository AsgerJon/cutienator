"""
QBinaryJsonPrivate::Latin1String binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBinaryJsonPrivate::Latin1String to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QLatin1String

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Latin1String(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBinaryJsonPrivate::Latin1String: a plain Python
  object standing in front of one C++ QBinaryJsonPrivate::Latin1String.

  C++ hands a QBinaryJsonPrivate::Latin1String around as a copy, so every C++
  QBinaryJsonPrivate::Latin1String behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QBinaryJsonPrivate::Latin1String that has a ritual
  and that Python can call so far, 5 names in all: 'byteSize', 'isValid',
  'copy', 'toQLatin1String', 'toString'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  QBinaryJsonPrivate::Latin1String that Python can read are attributes, 1 in
  all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBinaryJsonPrivate::Latin1String::~Latin1String()': the destructor:
    Python removes its C++ QBinaryJsonPrivate::Latin1String by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QBinaryJsonPrivate::Latin1String is created at the first use, not
    by 'QBinaryJsonPrivate::Latin1String(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBinaryJsonPrivate::Latin1String back gives a copy
    the ritual made for Python, in a new cute
    QBinaryJsonPrivate::Latin1String.
  """

  #  The classes Qt writes inside QBinaryJsonPrivate::Latin1String, each a
  #  class in here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QBinaryJsonPrivate::Latin1String::Data: a plain
    Python object standing in front of one C++
    QBinaryJsonPrivate::Latin1String::Data.

    C++ hands a QBinaryJsonPrivate::Latin1String::Data around as a copy, so
    every C++ QBinaryJsonPrivate::Latin1String::Data behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QBinaryJsonPrivate::Latin1String::Data yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBinaryJsonPrivate::Latin1String::Data::~Data()': the destructor:
      Python removes its C++ QBinaryJsonPrivate::Latin1String::Data by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QBinaryJsonPrivate::Latin1String::Data is created at the first
      use, not by 'QBinaryJsonPrivate::Latin1String::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBinaryJsonPrivate::Latin1String::Data back gives a
      copy the ritual made for Python, in a new cute
      QBinaryJsonPrivate::Latin1String::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBinaryJsonPrivate::Latin1String::Data'

    #  Qt's '~QBinaryJsonPrivate::Latin1String::Data()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QBinaryJsonPrivate::Latin1String::Data behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18QBinaryJsonPrivate12Latin1String4DataD1Ev')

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

    def __copy__(self) -> Data:
      """
      Gives a new QBinaryJsonPrivate::Latin1String::Data made by Qt's copy
      constructor: a C++ QBinaryJsonPrivate::Latin1String::Data of its own,
      which Python owns, holding what this one holds.
      """
      return Latin1String.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QBinaryJsonPrivate::Latin1String::Data whole."""
      return Latin1String.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QBinaryJsonPrivate::Latin1String::Data::Data()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string-data.html#Data
      """
      #  QBinaryJsonPrivate::Latin1String::Data::Data()
      self._noteCreation(Latin1String.Data, lambda: Rituals.callFrom(
          'QtCore5Compat',
          'ritual_ZN18QBinaryJsonPrivate12Latin1String4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Latin1String.Data) -> None:
      """
      Notes what was given, for Qt's
      'QBinaryJsonPrivate::Latin1String::Data::Data(const
      QBinaryJsonPrivate::Latin1String::Data &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string-data.html#Data

      Parameters
      ----------

      other : Latin1String.Data
        Passed on as a value: Qt reads the C++
        QBinaryJsonPrivate::Latin1String::Data, which stays Python's own.
      """
      #  QBinaryJsonPrivate::Latin1String::Data::Data(const
      #      QBinaryJsonPrivate::Latin1String::Data &other)
      self._noteCreation(Latin1String.Data, lambda: Rituals.callFrom(
          'QtCore5Compat',
          'ritual_ZN18QBinaryJsonPrivate12Latin1String4DataC1ERKS1_',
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
  @overload(object, str)
  def copy(dest: object, src: str) -> None:
    """
    Calls Qt's 'void QBinaryJsonPrivate::Latin1String::copy(char *dest,
    QStringView src)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html#copy

    Parameters
    ----------

    dest : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    src : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QBinaryJsonPrivate::Latin1String::copy(char *dest, QStringView
    #      src)
    dest = CuteMixin._memoryOf(dest, ctypes.c_char, True)
    Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN18QBinaryJsonPrivate12Latin1String4copyEPc11QStringView',
        dest[0], src,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBinaryJsonPrivate::Latin1String'

  #  Qt's '~QBinaryJsonPrivate::Latin1String()'. Naming it makes this a value
  #  class: Python owns every C++ QBinaryJsonPrivate::Latin1String behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18QBinaryJsonPrivate12Latin1StringD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBinaryJsonPrivate::Latin1String, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[Data]:
    """
    Reads Qt's data member 'const QBinaryJsonPrivate::Latin1String::Data *
    QBinaryJsonPrivate::Latin1String::d'.
    """
    #  reads the data member const Data * QBinaryJsonPrivate::Latin1String::d
    address = self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate12Latin1String1d',
    )
    return QBinaryJsonPrivate.Latin1String.Data._cuteAt(address)

  def byteSize(self) -> int:
    """
    Calls Qt's 'uint QBinaryJsonPrivate::Latin1String::byteSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html#byteSize
    """
    #  uint QBinaryJsonPrivate::Latin1String::byteSize() const
    return self.uglySide.call(
        'ritual_ZNK18QBinaryJsonPrivate12Latin1String8byteSizeEv',
    )

  @overload(int)
  def isValid(self, maxSize: int) -> bool:
    """
    Calls Qt's 'bool QBinaryJsonPrivate::Latin1String::isValid(uint maxSize)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html#isValid

    Parameters
    ----------

    maxSize : int
      Passed on as it is.
    """
    #  bool QBinaryJsonPrivate::Latin1String::isValid(uint maxSize) const
    return self.uglySide.call(
        'ritual_ZNK18QBinaryJsonPrivate12Latin1String7isValidEj', maxSize,
    )

  def toQLatin1String(self) -> QLatin1String:
    """
    Calls Qt's 'QLatin1String
    QBinaryJsonPrivate::Latin1String::toQLatin1String() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html

    Returns
    -------

    QLatin1String
      A new cute QLatin1String around the copy Qt gave back. Python owns it.
    """
    #  QLatin1String QBinaryJsonPrivate::Latin1String::toQLatin1String()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QBinaryJsonPrivate12Latin1String15toQLatin1StringEv',
    )
    from ..QtCore import QLatin1String
    return QLatin1String._cuteOwning(address)

  def toString(self) -> str:
    """
    Calls Qt's 'QString QBinaryJsonPrivate::Latin1String::toString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QBinaryJsonPrivate::Latin1String::toString() const
    return self.uglySide.call(
        'ritual_ZNK18QBinaryJsonPrivate12Latin1String8toStringEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: Data) -> None:
    """
    Writes Qt's data member 'const QBinaryJsonPrivate::Latin1String::Data *
    QBinaryJsonPrivate::Latin1String::d'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QBinaryJsonPrivate.Latin1String.Data, NoneType)):
      raise TypeException(
          'd', value, QBinaryJsonPrivate.Latin1String.Data, NoneType)
    #  writes the data member const Data *
    #      QBinaryJsonPrivate::Latin1String::d
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate12Latin1String1d',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Latin1String:
    """
    Gives a new QBinaryJsonPrivate::Latin1String made by Qt's copy
    constructor: a C++ QBinaryJsonPrivate::Latin1String of its own, which
    Python owns, holding what this one holds.
    """
    return Latin1String(self)

  def __deepcopy__(self, memo: dict) -> Latin1String:
    """As '__copy__': C++ copies a QBinaryJsonPrivate::Latin1String whole."""
    return Latin1String(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(NoneType)
  def __init__(self, data: Optional[str]) -> None:
    """
    Notes what was given, for Qt's
    'QBinaryJsonPrivate::Latin1String::Latin1String(const char *data)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html#Latin1String

    Parameters
    ----------

    data : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QBinaryJsonPrivate::Latin1String::Latin1String(const char *data)
    self._noteCreation(Latin1String, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN18QBinaryJsonPrivate12Latin1StringC1EPKc',
        self._bytesOf(data),
    ))

  @overload(THIS)
  def __init__(self, other: Latin1String) -> None:
    """
    Notes what was given, for Qt's
    'QBinaryJsonPrivate::Latin1String::Latin1String(const
    QBinaryJsonPrivate::Latin1String &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-latin1string.html#Latin1String

    Parameters
    ----------

    other : Latin1String
      Passed on as a value: Qt reads the C++
      QBinaryJsonPrivate::Latin1String, which stays Python's own.
    """
    #  QBinaryJsonPrivate::Latin1String::Latin1String(const
    #      QBinaryJsonPrivate::Latin1String &other)
    self._noteCreation(Latin1String, lambda: Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN18QBinaryJsonPrivate12Latin1StringC1ERKS0_',
        self._valueOf(other),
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
