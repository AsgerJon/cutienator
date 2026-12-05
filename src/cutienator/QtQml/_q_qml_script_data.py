"""
QQmlScriptData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlscriptdata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlScriptData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QQmlScriptData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlScriptData: a plain Python object standing in
  front of one C++ QQmlScriptData.

  What exists
  -----------

  No function of Qt's QQmlScriptData yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQmlScriptData that Python
  can read are attributes, 2 in all: 'url', 'urlString'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ReturnedValue QQmlScriptData::scriptValueForContext(const
    QQmlRefPointer<QQmlContextData> &parentCtxt)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QQmlScriptData::compilationUnit() const': gives a type Python has no way
    to take yet.
  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlScriptData::qmlContextDataForContext(const
    QQmlRefPointer<QQmlContextData> &parentQmlContextData)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlScriptData is created at the first use, not by
    'QQmlScriptData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlScriptData.
  - Each name of Qt's QQmlScriptData that has no cute function yet,
    'compilationUnit', 'handleOwnScriptValueOrExecutableCU',
    'qmlContextDataForContext', 'scriptValueForContext', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlScriptData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlScriptData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  url = Field()
  urlString = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlScriptData::url' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlScriptData. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQmlScriptData::url
    address = self.uglySide.call('ritual_get_14QQmlScriptData3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @urlString.GET
  def _getUrlString(self) -> str:
    """
    Reads Qt's data member 'QString QQmlScriptData::urlString'.
    """
    #  reads the data member QString QQmlScriptData::urlString
    return self.uglySide.call('ritual_get_14QQmlScriptData9urlString')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlScriptData::url'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QQmlScriptData::url
    self.uglySide.call(
        'ritual_set_14QQmlScriptData3url', self._valueOf(value),
    )

  @urlString.SET
  def _setUrlString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlScriptData::urlString'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('urlString', value, str)
    #  writes the data member QString QQmlScriptData::urlString
    self.uglySide.call('ritual_set_14QQmlScriptData9urlString', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlScriptData::QQmlScriptData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptdata.html#QQmlScriptData
    """
    #  QQmlScriptData::QQmlScriptData()
    self._noteCreation(QQmlScriptData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlScriptDataC1Ev',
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

  @staticmethod
  def compilationUnit(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QQmlScriptData::compilationUnit() const': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QQmlScriptData.compilationUnit' has no cute function yet. Qt's "
        "'QQmlRefPointer<QV4::CompiledData::CompilationUnit> "
        "QQmlScriptData::compilationUnit() const': gives a type Python has "
        "no way to take yet.")

  @staticmethod
  def handleOwnScriptValueOrExecutableCU(*__, **_) -> Never:
    """
    Qt's 'QQmlScriptData::handleOwnScriptValueOrExecutableCU': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlScriptData.handleOwnScriptValueOrExecutableCU' has no cute "
        "function yet. Qt's "
        "'QQmlScriptData::handleOwnScriptValueOrExecutableCU': a template: "
        "a pattern and no single function.")

  @staticmethod
  def qmlContextDataForContext(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlScriptData::qmlContextDataForContext(const
    QQmlRefPointer<QQmlContextData> &parentQmlContextData)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlScriptData.qmlContextDataForContext' has no cute function "
        "yet. Qt's 'QQmlRefPointer<QQmlContextData> "
        "QQmlScriptData::qmlContextDataForContext(const "
        "QQmlRefPointer<QQmlContextData> &parentQmlContextData)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def scriptValueForContext(*__, **_) -> Never:
    """
    Qt's 'QV4::ReturnedValue QQmlScriptData::scriptValueForContext(const
    QQmlRefPointer<QQmlContextData> &parentCtxt)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlScriptData.scriptValueForContext' has no cute function yet. "
        "Qt's 'QV4::ReturnedValue "
        "QQmlScriptData::scriptValueForContext(const "
        "QQmlRefPointer<QQmlContextData> &parentCtxt)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")
