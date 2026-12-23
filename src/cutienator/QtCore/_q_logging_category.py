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

  Nothing of Qt takes a QLoggingCategory over once a program made it, so the
  C++ QLoggingCategory behind a cute one a program made is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes, and its destructor runs then, as it does in C++ at the end of
  a block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QLoggingCategory that has a ritual and that Python
  can call so far, 11 names in all: 'isEnabled', 'setEnabled',
  'isDebugEnabled', 'isInfoEnabled', 'isWarningEnabled', 'isCriticalEnabled',
  'categoryName', '__call__', 'defaultCategory', 'installFilter',
  'setFilterRules'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLoggingCategory::~QLoggingCategory()': the destructor: Python
    removes its C++ QLoggingCategory by it, and has no other use for it.
  - Qt's 'const QLoggingCategory &QLoggingCategory::operator()() const':
    takes in Python what 'QLoggingCategory &QLoggingCategory::operator()()'
    takes.

  What has no ritual
  ------------------

  3 of the 17 functions Qt declares: 2 forbidden; 1 not a gap.

  What to expect
  --------------

  - The C++ QLoggingCategory is created at the first use, not by
    'QLoggingCategory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QLoggingCategory a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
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
        CuteMixin._anAddress(filter),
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

  #  Qt's '~QLoggingCategory()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QLoggingCategory behind a cute
  #  one a program made, and removes it by this ritual when the cute object
  #  goes.
  __delete_ritual__ = 'ritual_ZN16QLoggingCategoryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
