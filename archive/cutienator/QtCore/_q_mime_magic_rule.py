"""
QMimeMagicRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimemagicrule_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeMagicRule to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMimeMagicRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeMagicRule: a plain Python object standing in
  front of one C++ QMimeMagicRule.

  C++ hands a QMimeMagicRule around as a copy, so every C++ QMimeMagicRule
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeMagicRule that has a ritual and that Python can
  call so far, 12 names in all: 'swap', '__eq__', 'type', 'value',
  'startPos', 'endPos', 'mask', 'isValid', 'matches', 'typeName',
  'matchSubstring', 'matchString'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QMimeMagicRule that Python can read
  are attributes, 9 in all: 'm_subMatches', 'm_type', 'm_value',
  'm_startPos', 'm_endPos', 'm_mask', 'm_pattern', 'm_number',
  'm_numberMask'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeMagicRule::~QMimeMagicRule()': the destructor: Python removes
    its C++ QMimeMagicRule by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 1 a template; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QMimeMagicRule is created at the first use, not by
    'QMimeMagicRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeMagicRule back gives a copy the ritual made for
    Python, in a new cute QMimeMagicRule.
  - Each name of Qt's QMimeMagicRule that has no cute function yet,
    'matchNumber', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  - Qt's QMimeMagicRule has static functions beside functions of the object
    at 'type'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QMimeMagicRule, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QMimeMagicRule::Type' of Qt, with the 9 names Qt gives in it.
    """

    Invalid = Kee[int](0)
    String = Kee[int](1)
    Host16 = Kee[int](2)
    Host32 = Kee[int](3)
    Big16 = Kee[int](4)
    Big32 = Kee[int](5)
    Little16 = Kee[int](6)
    Little32 = Kee[int](7)
    Byte = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Type)
  def typeName(type: Type) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMimeMagicRule::typeName(Type type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#typeName

    Parameters
    ----------

    type : Type
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMimeMagicRule::typeName(Type type)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMimeMagicRule8typeNameENS_4TypeE', type.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(bytes, int, int, int, str, str)
  @overload(bytes, int, int, int, str, NoneType)
  @overload(bytes, int, int, int, NoneType, str)
  @overload(bytes, int, int, int, NoneType, NoneType)
  def matchSubstring(
      dataPtr: bytes,
      rangeStart: int,
      rangeLength: int,
      valueLength: int,
      valueData: Optional[str],
      mask: Optional[str],
  ) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRule::matchSubstring(const char *dataPtr,
    qsizetype dataSize, quint64 rangeStart, quint64 rangeLength, quint64
    valueLength, const char *valueData, const char *mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#matchSubstring

    Parameters
    ----------

    dataPtr : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    rangeStart : int
      Passed on as it is.

    rangeLength : int
      Passed on as it is.

    valueLength : int
      Passed on as it is.

    valueData : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    mask : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  bool QMimeMagicRule::matchSubstring(const char *dataPtr, qsizetype
    #      dataSize, quint64 rangeStart, quint64 rangeLength, quint64
    #      valueLength, const char *valueData, const char *mask)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMimeMagicRule14matchSubstringEPKcxyyyS1_S1_',
        dataPtr, len(dataPtr), rangeStart, rangeLength, valueLength,
        CuteMixin._bytesOf(valueData), CuteMixin._bytesOf(mask),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeMagicRule'

  #  Qt's '~QMimeMagicRule()'. Naming it makes this a value class: Python
  #  owns every C++ QMimeMagicRule behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QMimeMagicRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeMagicRule, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_subMatches = Field()
  m_type = Field()
  m_value = Field()
  m_startPos = Field()
  m_endPos = Field()
  m_mask = Field()
  m_pattern = Field()
  m_number = Field()
  m_numberMask = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subMatches.GET
  def _getM_subMatches(self) -> QList[QMimeMagicRule]:
    """
    Reads Qt's data member 'QList<QMimeMagicRule>
    QMimeMagicRule::m_subMatches' in place: what it gives stands for the
    member itself, and a change made through it changes this QMimeMagicRule.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMimeMagicRule>
    #      QMimeMagicRule::m_subMatches
    address = self.uglySide.call('ritual_get_14QMimeMagicRule12m_subMatches')
    return QList[QMimeMagicRule]._cuteInside(address, self)

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QMimeMagicRule::Type QMimeMagicRule::m_type'.
    """
    #  reads the data member Type QMimeMagicRule::m_type
    return QMimeMagicRule.Type(self.uglySide.call(
        'ritual_get_14QMimeMagicRule6m_type',
    ))

  @m_value.GET
  def _getM_value(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMimeMagicRule::m_value' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMimeMagicRule. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QMimeMagicRule::m_value
    address = self.uglySide.call('ritual_get_14QMimeMagicRule7m_value')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_startPos.GET
  def _getM_startPos(self) -> int:
    """
    Reads Qt's data member 'int QMimeMagicRule::m_startPos'.
    """
    #  reads the data member int QMimeMagicRule::m_startPos
    return self.uglySide.call('ritual_get_14QMimeMagicRule10m_startPos')

  @m_endPos.GET
  def _getM_endPos(self) -> int:
    """
    Reads Qt's data member 'int QMimeMagicRule::m_endPos'.
    """
    #  reads the data member int QMimeMagicRule::m_endPos
    return self.uglySide.call('ritual_get_14QMimeMagicRule8m_endPos')

  @m_mask.GET
  def _getM_mask(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMimeMagicRule::m_mask' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMimeMagicRule. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QMimeMagicRule::m_mask
    address = self.uglySide.call('ritual_get_14QMimeMagicRule6m_mask')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_pattern.GET
  def _getM_pattern(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMimeMagicRule::m_pattern' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMimeMagicRule. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QMimeMagicRule::m_pattern
    address = self.uglySide.call('ritual_get_14QMimeMagicRule9m_pattern')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_number.GET
  def _getM_number(self) -> int:
    """
    Reads Qt's data member 'quint32 QMimeMagicRule::m_number'.
    """
    #  reads the data member quint32 QMimeMagicRule::m_number
    return self.uglySide.call('ritual_get_14QMimeMagicRule8m_number')

  @m_numberMask.GET
  def _getM_numberMask(self) -> int:
    """
    Reads Qt's data member 'quint32 QMimeMagicRule::m_numberMask'.
    """
    #  reads the data member quint32 QMimeMagicRule::m_numberMask
    return self.uglySide.call('ritual_get_14QMimeMagicRule12m_numberMask')

  @overload()
  def type(self) -> Type:
    """
    Calls Qt's 'Type QMimeMagicRule::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QMimeMagicRule::type() const
    return QMimeMagicRule.Type(self.uglySide.call(
        'ritual_ZNK14QMimeMagicRule4typeEv',
    ))

  @staticmethod
  @overload(QByteArray)
  def type(type: QByteArray) -> Type:
    """
    Calls Qt's 'Type QMimeMagicRule::type(const QByteArray &type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#type

    Parameters
    ----------

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QMimeMagicRule::type(const QByteArray &type)
    return QMimeMagicRule.Type(Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMimeMagicRule4typeERK10QByteArray',
        CuteMixin._valueOf(type),
    ))

  @overload(QByteArray)
  def type(self, *args: object, **kwargs: object) -> Type:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMimeMagicRule.type(...)', which
    calls Qt's 'static Type QMimeMagicRule::type(const QByteArray &type)'.
    """
    return QMimeMagicRule.type(*args, **kwargs)

  def value(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMimeMagicRule::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#value

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMimeMagicRule::value() const
    address = self.uglySide.call('ritual_ZNK14QMimeMagicRule5valueEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def startPos(self) -> int:
    """
    Calls Qt's 'int QMimeMagicRule::startPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#startPos
    """
    #  int QMimeMagicRule::startPos() const
    return self.uglySide.call('ritual_ZNK14QMimeMagicRule8startPosEv')

  def endPos(self) -> int:
    """
    Calls Qt's 'int QMimeMagicRule::endPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#endPos
    """
    #  int QMimeMagicRule::endPos() const
    return self.uglySide.call('ritual_ZNK14QMimeMagicRule6endPosEv')

  def mask(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMimeMagicRule::mask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#mask

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMimeMagicRule::mask() const
    address = self.uglySide.call('ritual_ZNK14QMimeMagicRule4maskEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRule::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#isValid
    """
    #  bool QMimeMagicRule::isValid() const
    return self.uglySide.call('ritual_ZNK14QMimeMagicRule7isValidEv')

  @overload(QByteArray)
  def matches(self, data: QByteArray) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRule::matches(const QByteArray &data) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#matches

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QMimeMagicRule::matches(const QByteArray &data) const
    return self.uglySide.call(
        'ritual_ZNK14QMimeMagicRule7matchesERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QByteArray)
  def matchString(self, data: QByteArray) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRule::matchString(const QByteArray &data)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#matchString

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QMimeMagicRule::matchString(const QByteArray &data) const
    return self.uglySide.call(
        'ritual_ZNK14QMimeMagicRule11matchStringERK10QByteArray',
        self._valueOf(data),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subMatches.SET
  def _setM_subMatches(self, value: QList[QMimeMagicRule]) -> None:
    """
    Writes Qt's data member 'QList<QMimeMagicRule>
    QMimeMagicRule::m_subMatches'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QMimeMagicRule](value)
    if not isinstance(value, QList[QMimeMagicRule]):
      raise TypeException('m_subMatches', value, QList[QMimeMagicRule])
    #  writes the data member QList<QMimeMagicRule>
    #      QMimeMagicRule::m_subMatches
    self.uglySide.call(
        'ritual_set_14QMimeMagicRule12m_subMatches', self._valueOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QMimeMagicRule::Type QMimeMagicRule::m_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMimeMagicRule.Type):
      raise TypeException('m_type', value, QMimeMagicRule.Type)
    #  writes the data member Type QMimeMagicRule::m_type
    self.uglySide.call('ritual_set_14QMimeMagicRule6m_type', value.value)

  @m_value.SET
  def _setM_value(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMimeMagicRule::m_value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_value', value, QByteArray)
    #  writes the data member QByteArray QMimeMagicRule::m_value
    self.uglySide.call(
        'ritual_set_14QMimeMagicRule7m_value', self._valueOf(value),
    )

  @m_startPos.SET
  def _setM_startPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMimeMagicRule::m_startPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startPos', value, int)
    #  writes the data member int QMimeMagicRule::m_startPos
    self.uglySide.call('ritual_set_14QMimeMagicRule10m_startPos', value)

  @m_endPos.SET
  def _setM_endPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMimeMagicRule::m_endPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endPos', value, int)
    #  writes the data member int QMimeMagicRule::m_endPos
    self.uglySide.call('ritual_set_14QMimeMagicRule8m_endPos', value)

  @m_mask.SET
  def _setM_mask(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMimeMagicRule::m_mask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_mask', value, QByteArray)
    #  writes the data member QByteArray QMimeMagicRule::m_mask
    self.uglySide.call(
        'ritual_set_14QMimeMagicRule6m_mask', self._valueOf(value),
    )

  @m_pattern.SET
  def _setM_pattern(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMimeMagicRule::m_pattern'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_pattern', value, QByteArray)
    #  writes the data member QByteArray QMimeMagicRule::m_pattern
    self.uglySide.call(
        'ritual_set_14QMimeMagicRule9m_pattern', self._valueOf(value),
    )

  @m_number.SET
  def _setM_number(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QMimeMagicRule::m_number'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_number', value, int)
    #  writes the data member quint32 QMimeMagicRule::m_number
    self.uglySide.call('ritual_set_14QMimeMagicRule8m_number', value)

  @m_numberMask.SET
  def _setM_numberMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QMimeMagicRule::m_numberMask'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numberMask', value, int)
    #  writes the data member quint32 QMimeMagicRule::m_numberMask
    self.uglySide.call('ritual_set_14QMimeMagicRule12m_numberMask', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeMagicRule:
    """
    Gives a new QMimeMagicRule made by Qt's copy constructor: a C++
    QMimeMagicRule of its own, which Python owns, holding what this one
    holds.
    """
    return QMimeMagicRule(self)

  def __deepcopy__(self, memo: dict) -> QMimeMagicRule:
    """As '__copy__': C++ copies a QMimeMagicRule whole."""
    return QMimeMagicRule(self)

  @overload(THIS)
  def __eq__(self, other: QMimeMagicRule) -> bool:
    """
    Calls Qt's 'bool QMimeMagicRule::operator==(const QMimeMagicRule &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#operator==

    Parameters
    ----------

    other : QMimeMagicRule
      Passed on as a value: Qt reads the C++ QMimeMagicRule, which stays
      Python's own.
    """
    #  bool QMimeMagicRule::operator==(const QMimeMagicRule &other) const
    return self.uglySide.call(
        'ritual_ZNK14QMimeMagicRuleeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QMimeMagicRule) -> None:
    """
    Notes what was given, for Qt's 'QMimeMagicRule::QMimeMagicRule(const
    QMimeMagicRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#QMimeMagicRule

    Parameters
    ----------

    other : QMimeMagicRule
      Passed on as a value: Qt reads the C++ QMimeMagicRule, which stays
      Python's own.
    """
    #  QMimeMagicRule::QMimeMagicRule(const QMimeMagicRule &other)
    self._noteCreation(QMimeMagicRule, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMimeMagicRuleC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QMimeMagicRule) -> None:
    """
    Calls Qt's 'void QMimeMagicRule::swap(QMimeMagicRule &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimemagicrule.html#swap

    Parameters
    ----------

    other : QMimeMagicRule
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMimeMagicRule::swap(QMimeMagicRule &other)
    self.uglySide.call(
        'ritual_ZN14QMimeMagicRule4swapERS_', self._addressOf(other),
    )

  @staticmethod
  def matchNumber(*__, **_) -> Never:
    """
    Qt's 'QMimeMagicRule::matchNumber': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QMimeMagicRule.matchNumber' has no cute function yet. Qt's "
        "'QMimeMagicRule::matchNumber': a template: a pattern and no single "
        "function.")


#  Qt's 'QList<QMimeMagicRule>': the list of QMimeMagicRule, which
#  'QList[QMimeMagicRule]' gives. It is made here, so that there is one as
#  soon as there can be a QMimeMagicRule.
QList.createSpecialization(
    QMimeMagicRule, 'value',
    make='ritual_list_make_QMimeMagicRule',
    add='ritual_list_add_QMimeMagicRule',
    size='ritual_list_size_QMimeMagicRule',
    at='ritual_list_at_QMimeMagicRule',
    drop='ritual_list_drop_QMimeMagicRule',
)
