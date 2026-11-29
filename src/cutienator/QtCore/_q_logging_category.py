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

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QLoggingCategory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLoggingCategory: a plain Python object standing in
  front of one C++ QLoggingCategory.

  What exists
  -----------

  Every function of Qt's QLoggingCategory that has a ritual and that Python
  can call so far, 8 names in all: 'isDebugEnabled', 'isInfoEnabled',
  'isWarningEnabled', 'isCriticalEnabled', 'categoryName', '__call__',
  'defaultCategory', 'setFilterRules'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QLoggingCategory that Python can read are attributes, 1 in
  all: 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLoggingCategory::QLoggingCategory(const char *category, QtMsgType
    severityLevel)': names the enum 'QtMsgType', whose class cannot be named
    here.
  - Qt's 'QLoggingCategory::~QLoggingCategory()': the destructor: Python
    never removes a C++ QLoggingCategory.
  - Qt's 'bool QLoggingCategory::isEnabled(QtMsgType type) const': names the
    enum 'QtMsgType', whose class cannot be named here.
  - Qt's 'void QLoggingCategory::setEnabled(QtMsgType type, bool enable)':
    names the enum 'QtMsgType', whose class cannot be named here.
  - Qt's 'const QLoggingCategory &QLoggingCategory::operator()() const':
    takes in Python what 'QLoggingCategory &QLoggingCategory::operator()()'
    takes.
  - Qt's 'CategoryFilter QLoggingCategory::installFilter(CategoryFilter a0)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QLoggingCategory::QLoggingCategory(UnregisteredInitialization a0,
    const char *category)': takes a type Python has no way to hand over yet.
  - Qt's 'reads the data member void * QLoggingCategory::d': gives 'void',
    which has no cute class yet.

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
  - Each name of Qt's QLoggingCategory that has no cute function yet,
    '__init__', 'installFilter', 'isEnabled', 'setEnabled', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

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
    address = Rituals.call('ritual_ZN16QLoggingCategory15defaultCategoryEv')
    return QLoggingCategory._cuteAt(address)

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
    Rituals.call(
        'ritual_ZN16QLoggingCategory14setFilterRulesERK7QString', rules,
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
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QLoggingCategory::name'.
    """
    #  reads the data member const char * QLoggingCategory::name
    chars = self.uglySide.call('ritual_get_16QLoggingCategory4name')
    return None if not chars else ctypes.string_at(chars).decode()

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QLoggingCategory::QLoggingCategory(const char *category,
      QtMsgType severityLevel)': names the enum 'QtMsgType', whose class
      cannot be named here.
    - Qt's 'QLoggingCategory::QLoggingCategory(UnregisteredInitialization a0,
      const char *category)': takes a type Python has no way to hand over
      yet.
    """
    raise NotImplementedError(
        "'QLoggingCategory.__init__' has no cute function yet. Qt's "
        "'QLoggingCategory::QLoggingCategory(const char *category, "
        "QtMsgType severityLevel)': names the enum 'QtMsgType', whose class "
        "cannot be named here. Qt's "
        "'QLoggingCategory::QLoggingCategory(UnregisteredInitialization a0, "
        "const char *category)': takes a type Python has no way to hand "
        "over yet.")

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

  @staticmethod
  def installFilter(*__, **_) -> Never:
    """
    Qt's 'CategoryFilter QLoggingCategory::installFilter(CategoryFilter a0)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QLoggingCategory.installFilter' has no cute function yet. Qt's "
        "'CategoryFilter QLoggingCategory::installFilter(CategoryFilter "
        "a0)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def isEnabled(*__, **_) -> Never:
    """
    Qt's 'bool QLoggingCategory::isEnabled(QtMsgType type) const': names the
    enum 'QtMsgType', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QLoggingCategory.isEnabled' has no cute function yet. Qt's 'bool "
        "QLoggingCategory::isEnabled(QtMsgType type) const': names the enum "
        "'QtMsgType', whose class cannot be named here.")

  @staticmethod
  def setEnabled(*__, **_) -> Never:
    """
    Qt's 'void QLoggingCategory::setEnabled(QtMsgType type, bool enable)':
    names the enum 'QtMsgType', whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QLoggingCategory.setEnabled' has no cute function yet. Qt's 'void "
        "QLoggingCategory::setEnabled(QtMsgType type, bool enable)': names "
        "the enum 'QtMsgType', whose class cannot be named here.")
