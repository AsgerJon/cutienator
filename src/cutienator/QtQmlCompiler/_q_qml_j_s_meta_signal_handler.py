"""
QQmlJSMetaSignalHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSMetaSignalHandler to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QStringList


class QQmlJSMetaSignalHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSMetaSignalHandler: a plain Python object
  standing in front of one C++ QQmlJSMetaSignalHandler.

  C++ hands a QQmlJSMetaSignalHandler around as a copy, so every C++
  QQmlJSMetaSignalHandler behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlJSMetaSignalHandler yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJSMetaSignalHandler that Python can read are attributes, 2 in all:
  'signalParameters', 'isMultiline'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSMetaSignalHandler::~QQmlJSMetaSignalHandler()': the
    destructor: Python removes its C++ QQmlJSMetaSignalHandler by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSMetaSignalHandler is created at the first use, not by
    'QQmlJSMetaSignalHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSMetaSignalHandler back gives a copy the ritual
    made for Python, in a new cute QQmlJSMetaSignalHandler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSMetaSignalHandler'

  #  Qt's '~QQmlJSMetaSignalHandler()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJSMetaSignalHandler behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQmlJSMetaSignalHandlerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSMetaSignalHandler, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  signalParameters = Field()
  isMultiline = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @signalParameters.GET
  def _getSignalParameters(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQmlJSMetaSignalHandler::signalParameters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJSMetaSignalHandler. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QQmlJSMetaSignalHandler::signalParameters
    address = self.uglySide.call(
        'ritual_get_23QQmlJSMetaSignalHandler16signalParameters',
    )
    return QStringList._cuteInside(address, self)

  @isMultiline.GET
  def _getIsMultiline(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaSignalHandler::isMultiline'.
    """
    #  reads the data member bool QQmlJSMetaSignalHandler::isMultiline
    return self.uglySide.call(
        'ritual_get_23QQmlJSMetaSignalHandler11isMultiline',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @signalParameters.SET
  def _setSignalParameters(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlJSMetaSignalHandler::signalParameters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('signalParameters', value, QStringList)
    #  writes the data member QStringList
    #      QQmlJSMetaSignalHandler::signalParameters
    self.uglySide.call(
        'ritual_set_23QQmlJSMetaSignalHandler16signalParameters',
        self._valueOf(value),
    )

  @isMultiline.SET
  def _setIsMultiline(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaSignalHandler::isMultiline'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isMultiline', value, bool)
    #  writes the data member bool QQmlJSMetaSignalHandler::isMultiline
    self.uglySide.call(
        'ritual_set_23QQmlJSMetaSignalHandler11isMultiline', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSMetaSignalHandler:
    """
    Gives a new QQmlJSMetaSignalHandler made by Qt's copy constructor: a C++
    QQmlJSMetaSignalHandler of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlJSMetaSignalHandler(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSMetaSignalHandler:
    """As '__copy__': C++ copies a QQmlJSMetaSignalHandler whole."""
    return QQmlJSMetaSignalHandler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetasignalhandler.html
    """
    #  QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler()
    self._noteCreation(QQmlJSMetaSignalHandler, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN23QQmlJSMetaSignalHandlerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSMetaSignalHandler) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler(const
    QQmlJSMetaSignalHandler &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetasignalhandler.html

    Parameters
    ----------

    other : QQmlJSMetaSignalHandler
      Passed on as a value: Qt reads the C++ QQmlJSMetaSignalHandler, which
      stays Python's own.
    """
    #  QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler(const
    #      QQmlJSMetaSignalHandler &other)
    self._noteCreation(QQmlJSMetaSignalHandler, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN23QQmlJSMetaSignalHandlerC1ERKS_',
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


#  Qt's 'QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>', which
#  'QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from ..QtQml import QQmlJS
QHash.createSpecialization(
    QQmlJS.SourceLocation, QQmlJSMetaSignalHandler, 'value',
    keyCrossing='value',
    make='ritual_map_make_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    put='ritual_map_put_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    size='ritual_map_size_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    key='ritual_map_key_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    value='ritual_map_value_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    has='ritual_map_has_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    get='ritual_map_get_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
    drop='ritual_map_drop_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler',
)
