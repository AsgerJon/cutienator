"""
QLoggingRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qloggingregistry_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLoggingRule to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from . import QtMsgType, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLatin1String = WAIT['QLatin1String']


class QLoggingRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLoggingRule: a plain Python object standing in front
  of one C++ QLoggingRule.

  C++ hands a QLoggingRule around as a copy, so every C++ QLoggingRule behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLoggingRule that has a ritual and that Python can
  call so far, 2 names in all: 'pass_', 'parse'. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QLoggingRule that
  Python can read are attributes, 4 in all: 'category', 'messageType',
  'flags', 'enabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLoggingRule::~QLoggingRule()': the destructor: Python removes its
    C++ QLoggingRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLoggingRule is created at the first use, not by
    'QLoggingRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLoggingRule back gives a copy the ritual made for
    Python, in a new cute QLoggingRule.
  """

  #  The enums Qt writes inside QLoggingRule, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class PatternFlag(CuteFlags):
    """
    The flags enum 'QLoggingRule::PatternFlag' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'QLoggingRule::PatternFlags'.
    """

    FullText = 0x1
    LeftFilter = 0x2
    RightFilter = 0x4
    MidFilter = 0x6

  PatternFlags = PatternFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLoggingRule'

  #  Qt's '~QLoggingRule()'. Naming it makes this a value class: Python owns
  #  every C++ QLoggingRule behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QLoggingRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLoggingRule, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  category = Field()
  messageType = Field()
  flags = Field()
  enabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @category.GET
  def _getCategory(self) -> str:
    """
    Reads Qt's data member 'QString QLoggingRule::category'.
    """
    #  reads the data member QString QLoggingRule::category
    return self.uglySide.call('ritual_get_12QLoggingRule8category')

  @messageType.GET
  def _getMessageType(self) -> int:
    """
    Reads Qt's data member 'int QLoggingRule::messageType'.
    """
    #  reads the data member int QLoggingRule::messageType
    return self.uglySide.call('ritual_get_12QLoggingRule11messageType')

  @flags.GET
  def _getFlags(self) -> PatternFlags:
    """
    Reads Qt's data member 'QLoggingRule::PatternFlags QLoggingRule::flags'.
    """
    #  reads the data member PatternFlags QLoggingRule::flags
    return QLoggingRule.PatternFlags(self.uglySide.call(
        'ritual_get_12QLoggingRule5flags',
    ))

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QLoggingRule::enabled'.
    """
    #  reads the data member bool QLoggingRule::enabled
    return self.uglySide.call('ritual_get_12QLoggingRule7enabled')

  @overload(QLatin1String, QtMsgType)
  def pass_(self, categoryName: QLatin1String, type: QtMsgType) -> int:
    """
    Calls Qt's 'int QLoggingRule::pass(QLatin1StringView categoryName,
    QtMsgType type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingrule.html#pass

    Parameters
    ----------

    categoryName : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    type : QtMsgType
      Passed on as its number.
    """
    #  int QLoggingRule::pass(QLatin1StringView categoryName, QtMsgType type)
    #      const
    return self.uglySide.call(
        'ritual_ZNK12QLoggingRule4passE13QLatin1String9QtMsgType',
        self._valueOf(categoryName), type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @category.SET
  def _setCategory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLoggingRule::category'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('category', value, str)
    #  writes the data member QString QLoggingRule::category
    self.uglySide.call('ritual_set_12QLoggingRule8category', value)

  @messageType.SET
  def _setMessageType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLoggingRule::messageType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageType', value, int)
    #  writes the data member int QLoggingRule::messageType
    self.uglySide.call('ritual_set_12QLoggingRule11messageType', value)

  @flags.SET
  def _setFlags(self, value: PatternFlags) -> None:
    """
    Writes Qt's data member 'QLoggingRule::PatternFlags QLoggingRule::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLoggingRule.PatternFlags):
      raise TypeException('flags', value, QLoggingRule.PatternFlags)
    #  writes the data member PatternFlags QLoggingRule::flags
    self.uglySide.call('ritual_set_12QLoggingRule5flags', value.value)

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLoggingRule::enabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QLoggingRule::enabled
    self.uglySide.call('ritual_set_12QLoggingRule7enabled', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLoggingRule:
    """
    Gives a new QLoggingRule made by Qt's copy constructor: a C++
    QLoggingRule of its own, which Python owns, holding what this one holds.
    """
    return QLoggingRule(self)

  def __deepcopy__(self, memo: dict) -> QLoggingRule:
    """As '__copy__': C++ copies a QLoggingRule whole."""
    return QLoggingRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLoggingRule::QLoggingRule()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qloggingrule.html#QLoggingRule
    """
    #  QLoggingRule::QLoggingRule()
    self._noteCreation(QLoggingRule, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QLoggingRuleC1Ev',
    ))

  @overload(str, bool)
  def __init__(self, pattern: str, enabled: bool) -> None:
    """
    Notes what was given, for Qt's 'QLoggingRule::QLoggingRule(QStringView
    pattern, bool enabled)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qloggingrule.html#QLoggingRule

    Parameters
    ----------

    pattern : str
      Passed on as it is: a QString is made of it for the call.

    enabled : bool
      Passed on as it is.
    """
    #  QLoggingRule::QLoggingRule(QStringView pattern, bool enabled)
    self._noteCreation(QLoggingRule, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QLoggingRuleC1E11QStringViewb',
        pattern, enabled,
    ))

  @overload(THIS)
  def __init__(self, other: QLoggingRule) -> None:
    """
    Notes what was given, for Qt's 'QLoggingRule::QLoggingRule(const
    QLoggingRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qloggingrule.html#QLoggingRule

    Parameters
    ----------

    other : QLoggingRule
      Passed on as a value: Qt reads the C++ QLoggingRule, which stays
      Python's own.
    """
    #  QLoggingRule::QLoggingRule(const QLoggingRule &other)
    self._noteCreation(QLoggingRule, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QLoggingRuleC1ERKS_', self._valueOf(other),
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
  def parse(self, pattern: str) -> None:
    """
    Calls Qt's 'void QLoggingRule::parse(QStringView pattern)'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingrule.html#parse

    Parameters
    ----------

    pattern : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLoggingRule::parse(QStringView pattern)
    self.uglySide.call(
        'ritual_ZN12QLoggingRule5parseE11QStringView', pattern,
    )


#  Qt's 'QList<QLoggingRule>': the list of QLoggingRule, which
#  'QList[QLoggingRule]' gives. It is made here, so that there is one as soon
#  as there can be a QLoggingRule.
QList.createSpecialization(
    QLoggingRule, 'value',
    make='ritual_list_make_QLoggingRule',
    add='ritual_list_add_QLoggingRule',
    size='ritual_list_size_QLoggingRule',
    at='ritual_list_at_QLoggingRule',
    drop='ritual_list_drop_QLoggingRule',
)
