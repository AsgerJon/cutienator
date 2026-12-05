"""
QLoggingCategory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qloggingcategory.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtMsgType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLoggingCategory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLoggingCategory: a plain Python object standing in
  front of one C++ QLoggingCategory.

  What exists
  -----------

  Every function of Qt's QLoggingCategory that has a ritual and that Python
  can call so far, 11 names in all: 'isEnabled', 'setEnabled',
  'isDebugEnabled', 'isInfoEnabled', 'isWarningEnabled', 'isCriticalEnabled',
  'categoryName', '__call__', 'defaultCategory', 'installFilter',
  'setFilterRules'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QLoggingCategory that Python can read are
  attributes, 2 in all: 'd', 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLoggingCategory::~QLoggingCategory()': the destructor: Python
    never removes a C++ QLoggingCategory.
  - Qt's 'const QLoggingCategory &QLoggingCategory::operator()() const':
    takes in Python what 'QLoggingCategory &QLoggingCategory::operator()()'
    takes.
  - Qt's 'writes the data member void * QLoggingCategory::d': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QLoggingCategory is created at the first use, not by
    'QLoggingCategory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLoggingCategory.
  """

  #  The classes Qt writes inside QLoggingCategory, each a class in here as
  #  in C++.

  class AtomicBools(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLoggingCategory::AtomicBools: a plain Python
    object standing in front of one C++ QLoggingCategory::AtomicBools.

    What exists
    -----------

    No function of Qt's QLoggingCategory::AtomicBools yet. It can be made
    from Python, in 1 way; see '__init__'.

    What to expect
    --------------

    - The C++ QLoggingCategory::AtomicBools is created at the first use, not
      by 'QLoggingCategory::AtomicBools(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QLoggingCategory::AtomicBools.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLoggingCategory::AtomicBools'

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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLoggingCategory::AtomicBools::AtomicBools()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qloggingcategory-atomicbools.html#AtomicBools
      """
      #  QLoggingCategory::AtomicBools::AtomicBools()
      self._noteCreation(
          QLoggingCategory.AtomicBools, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QLoggingCategory11AtomicBoolsC1Ev',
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

  class UnregisteredInitialization(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLoggingCategory::UnregisteredInitialization: a
    plain Python object standing in front of one C++
    QLoggingCategory::UnregisteredInitialization.

    C++ hands a QLoggingCategory::UnregisteredInitialization around as a
    copy, so every C++ QLoggingCategory::UnregisteredInitialization behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QLoggingCategory::UnregisteredInitialization yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLoggingCategory::UnregisteredInitialization::
      ~UnregisteredInitialization()': the destructor: Python removes its C++
      QLoggingCategory::UnregisteredInitialization by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QLoggingCategory::UnregisteredInitialization is created at the
      first use, not by 'QLoggingCategory::UnregisteredInitialization(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLoggingCategory::UnregisteredInitialization back
      gives a copy the ritual made for Python, in a new cute
      QLoggingCategory::UnregisteredInitialization.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLoggingCategory::UnregisteredInitialization'

    #  Qt's '~QLoggingCategory::UnregisteredInitialization()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QLoggingCategory::UnregisteredInitialization behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QLoggingCategory26UnregisteredInitializationD1Ev')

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

    def __copy__(self) -> UnregisteredInitialization:
      """
      Gives a new QLoggingCategory::UnregisteredInitialization made by Qt's
      copy constructor: a C++ QLoggingCategory::UnregisteredInitialization of
      its own, which Python owns, holding what this one holds.
      """
      return QLoggingCategory.UnregisteredInitialization(self)

    def __deepcopy__(self, memo: dict) -> UnregisteredInitialization:
      """As '__copy__': C++ copies a QLoggingCategory::UnregisteredInitialization whole."""
      return QLoggingCategory.UnregisteredInitialization(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLoggingCategory::UnregisteredInitialization::
      UnregisteredInitialization()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qloggingcategory-unregisteredinitialization.html
      """
      #  QLoggingCategory::UnregisteredInitialization::
      #      UnregisteredInitialization()
      self._noteCreation(
          QLoggingCategory.UnregisteredInitialization,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QLoggingCategory26UnregisteredInitializationC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QLoggingCategory.UnregisteredInitialization,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QLoggingCategory::UnregisteredInitialization::
      UnregisteredInitialization(const
      QLoggingCategory::UnregisteredInitialization &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qloggingcategory-unregisteredinitialization.html

      Parameters
      ----------

      other : QLoggingCategory.UnregisteredInitialization
        Passed on as a value: Qt reads the C++
        QLoggingCategory::UnregisteredInitialization, which stays Python's
        own.
      """
      #  QLoggingCategory::UnregisteredInitialization::
      #      UnregisteredInitialization(const
      #      QLoggingCategory::UnregisteredInitialization &other)
      self._noteCreation(
          QLoggingCategory.UnregisteredInitialization,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QLoggingCategory26UnregisteredInitializationC1ERK'
              'S0_',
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
  def defaultCategory() -> Optional[QLoggingCategory]:
    """
    Calls Qt's 'QLoggingCategory *QLoggingCategory::defaultCategory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#defaultCategory

    Returns
    -------

    Optional[QLoggingCategory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLoggingCategory *QLoggingCategory::defaultCategory()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLoggingCategory15defaultCategoryEv',
    )
    return QLoggingCategory._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def installFilter(filter: Optional[int]) -> Optional[int]:
    """
    Calls Qt's 'CategoryFilter QLoggingCategory::installFilter(CategoryFilter
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#installFilter

    Parameters
    ----------

    filter : Optional[int]
      The address of a 'void (*)(QLoggingCategory *)', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(QLoggingCategory *)', as a
      number; None when Qt gave back no address.
    """
    #  CategoryFilter QLoggingCategory::installFilter(CategoryFilter a0)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLoggingCategory13installFilterEPFvPS_E',
        filter,
    )

  @staticmethod
  @overload(str)
  def setFilterRules(rules: str) -> None:
    """
    Calls Qt's 'void QLoggingCategory::setFilterRules(const QString &rules)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#setFilterRules

    Parameters
    ----------

    rules : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLoggingCategory::setFilterRules(const QString &rules)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLoggingCategory14setFilterRulesERK7QString',
        rules,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLoggingCategory'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLoggingCategory, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QLoggingCategory::d'.
    """
    #  reads the data member void * QLoggingCategory::d
    return self.uglySide.call('ritual_get_16QLoggingCategory1d')

  @name.GET
  def _getName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QLoggingCategory::name'.
    """
    #  reads the data member const char * QLoggingCategory::name
    chars = self.uglySide.call('ritual_get_16QLoggingCategory4name')
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(QtMsgType)
  def isEnabled(self, type: QtMsgType) -> bool:
    """
    Calls Qt's 'bool QLoggingCategory::isEnabled(QtMsgType type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingcategory.html#isEnabled

    Parameters
    ----------

    type : QtMsgType
      Passed on as its number.
    """
    #  bool QLoggingCategory::isEnabled(QtMsgType type) const
    return self.uglySide.call(
        'ritual_ZNK16QLoggingCategory9isEnabledE9QtMsgType', type.value,
    )

  def isDebugEnabled(self) -> bool:
    """
    Calls Qt's 'bool QLoggingCategory::isDebugEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#isDebugEnabled
    """
    #  bool QLoggingCategory::isDebugEnabled() const
    return self.uglySide.call(
        'ritual_ZNK16QLoggingCategory14isDebugEnabledEv',
    )

  def isInfoEnabled(self) -> bool:
    """
    Calls Qt's 'bool QLoggingCategory::isInfoEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#isInfoEnabled
    """
    #  bool QLoggingCategory::isInfoEnabled() const
    return self.uglySide.call(
        'ritual_ZNK16QLoggingCategory13isInfoEnabledEv',
    )

  def isWarningEnabled(self) -> bool:
    """
    Calls Qt's 'bool QLoggingCategory::isWarningEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#isWarningEnabled
    """
    #  bool QLoggingCategory::isWarningEnabled() const
    return self.uglySide.call(
        'ritual_ZNK16QLoggingCategory16isWarningEnabledEv',
    )

  def isCriticalEnabled(self) -> bool:
    """
    Calls Qt's 'bool QLoggingCategory::isCriticalEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#isCriticalEnabled
    """
    #  bool QLoggingCategory::isCriticalEnabled() const
    return self.uglySide.call(
        'ritual_ZNK16QLoggingCategory17isCriticalEnabledEv',
    )

  def categoryName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QLoggingCategory::categoryName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingcategory.html#categoryName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QLoggingCategory::categoryName() const
    chars = self.uglySide.call(
        'ritual_ZNK16QLoggingCategory12categoryNameEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QLoggingCategory::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member const char * QLoggingCategory::name
    self.uglySide.call(
        'ritual_set_16QLoggingCategory4name', self._bytesOf(value),
    )

  @overload(QtMsgType, bool)
  def setEnabled(self, type: QtMsgType, enable: bool) -> None:
    """
    Calls Qt's 'void QLoggingCategory::setEnabled(QtMsgType type, bool
    enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingcategory.html#setEnabled

    Parameters
    ----------

    type : QtMsgType
      Passed on as its number.

    enable : bool
      Passed on as it is.
    """
    #  void QLoggingCategory::setEnabled(QtMsgType type, bool enable)
    self.uglySide.call(
        'ritual_ZN16QLoggingCategory10setEnabledE9QtMsgTypeb',
        type.value, enable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self) -> Optional[QLoggingCategory]:
    """
    Calls Qt's 'QLoggingCategory &QLoggingCategory::operator()()'.

    Qt's own words: https://doc.qt.io/qt-6/qloggingcategory.html#operator()

    Returns
    -------

    Optional[QLoggingCategory]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QLoggingCategory &QLoggingCategory::operator()()
    address = self.uglySide.call('ritual_ZN16QLoggingCategoryclEv')
    return QLoggingCategory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(NoneType)
  @overload(str, QtMsgType)
  @overload(NoneType, QtMsgType)
  def __init__(
      self,
      category: Optional[str],
      severityLevel: QtMsgType = QtMsgType.QtDebugMsg,
  ) -> None:
    """
    Notes what was given, for Qt's 'QLoggingCategory::QLoggingCategory(const
    char *category, QtMsgType severityLevel)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#QLoggingCategory

    Parameters
    ----------

    category : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    severityLevel : QtMsgType
      Passed on as its number. May be left out, as in Qt: it is then
      QtMsgType.QtDebugMsg.
    """
    #  QLoggingCategory::QLoggingCategory(const char *category, QtMsgType
    #      severityLevel)
    self._noteCreation(QLoggingCategory, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QLoggingCategoryC1EPKc9QtMsgType',
        self._bytesOf(category), severityLevel.value,
    ))

  @overload(UnregisteredInitialization, str)
  @overload(UnregisteredInitialization, NoneType)
  def __init__(
      self,
      a0: UnregisteredInitialization,
      category: Optional[str],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QLoggingCategory::QLoggingCategory(UnregisteredInitialization a0, const
    char *category)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qloggingcategory.html#QLoggingCategory

    Parameters
    ----------

    a0 : UnregisteredInitialization
      Passed on as a value: Qt reads the C++
      QLoggingCategory::UnregisteredInitialization, which stays Python's own.

    category : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QLoggingCategory::QLoggingCategory(UnregisteredInitialization a0,
    #      const char *category)
    self._noteCreation(QLoggingCategory, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QLoggingCategoryC1ENS_26UnregisteredInitializationEPKc',
        self._valueOf(a0), self._bytesOf(category),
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
