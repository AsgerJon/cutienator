"""
QStackTextEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QStackTextEngine to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QTextEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QFont
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']


class QStackTextEngine(QTextEngine):
  """
  The cute side of Qt's QStackTextEngine: a plain Python object standing in
  front of one C++ QStackTextEngine.

  It is built on the cute 'QTextEngine', as Qt's QStackTextEngine is built on
  Qt's QTextEngine, and has everything that class has.

  C++ hands a QStackTextEngine around as a copy, so every C++
  QStackTextEngine behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStackTextEngine yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QStackTextEngine that Python
  can read are attributes, 1 in all: '_layoutData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStackTextEngine::~QStackTextEngine()': the destructor: Python
    removes its C++ QStackTextEngine by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStackTextEngine is created at the first use, not by
    'QStackTextEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStackTextEngine back gives a copy the ritual made
    for Python, in a new cute QStackTextEngine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStackTextEngine'

  #  Qt's '~QStackTextEngine()'. Naming it makes this a value class: Python
  #  owns every C++ QStackTextEngine behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QStackTextEngineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStackTextEngine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _layoutData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_layoutData.GET
  def _getLayoutData(self) -> QTextEngine.LayoutData:
    """
    Reads Qt's data member 'QTextEngine::LayoutData
    QStackTextEngine::_layoutData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QStackTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member LayoutData QStackTextEngine::_layoutData
    address = self.uglySide.call(
        'ritual_get_16QStackTextEngine11_layoutData',
    )
    return QTextEngine.LayoutData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_layoutData.SET
  def _setLayoutData(self, value: QTextEngine.LayoutData) -> None:
    """
    Writes Qt's data member 'QTextEngine::LayoutData
    QStackTextEngine::_layoutData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextEngine.LayoutData):
      raise TypeException('_layoutData', value, QTextEngine.LayoutData)
    #  writes the data member LayoutData QStackTextEngine::_layoutData
    self.uglySide.call(
        'ritual_set_16QStackTextEngine11_layoutData', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStackTextEngine:
    """
    Gives a new QStackTextEngine made by Qt's copy constructor: a C++
    QStackTextEngine of its own, which Python owns, holding what this one
    holds.
    """
    return QStackTextEngine(self)

  def __deepcopy__(self, memo: dict) -> QStackTextEngine:
    """As '__copy__': C++ copies a QStackTextEngine whole."""
    return QStackTextEngine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QFont)
  def __init__(self, string: str, f: QFont) -> None:
    """
    Notes what was given, for Qt's 'QStackTextEngine::QStackTextEngine(const
    QString &string, const QFont &f)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstacktextengine.html#QStackTextEngine

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  QStackTextEngine::QStackTextEngine(const QString &string, const QFont
    #      &f)
    self._noteCreation(QStackTextEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QStackTextEngineC1ERK7QStringRK5QFont',
        string, self._valueOf(f),
    ))

  @overload(THIS)
  def __init__(self, other: QStackTextEngine) -> None:
    """
    Notes what was given, for Qt's 'QStackTextEngine::QStackTextEngine(const
    QStackTextEngine &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstacktextengine.html#QStackTextEngine

    Parameters
    ----------

    other : QStackTextEngine
      Passed on as a value: Qt reads the C++ QStackTextEngine, which stays
      Python's own.
    """
    #  QStackTextEngine::QStackTextEngine(const QStackTextEngine &other)
    self._noteCreation(QStackTextEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QStackTextEngineC1ERKS_', self._valueOf(other),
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
