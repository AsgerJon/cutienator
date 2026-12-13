"""
QHelpGlobal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/qhelp_global.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QHelpGlobal(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHelpGlobal: a plain Python object standing in front
  of one C++ QHelpGlobal.

  C++ hands a QHelpGlobal around as a copy, so every C++ QHelpGlobal behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHelpGlobal that has a ritual and that Python can
  call so far, 2 names in all: 'uniquifyConnectionName', 'documentTitle'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHelpGlobal::~QHelpGlobal()': the destructor: Python removes its
    C++ QHelpGlobal by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QHelpGlobal is created by 'QHelpGlobal(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHelpGlobal back gives a copy the ritual made for
    Python, in a new cute QHelpGlobal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, object)
  def uniquifyConnectionName(name: str, pointer: object) -> str:
    """
    Calls Qt's 'QString QHelpGlobal::uniquifyConnectionName(const QString
    &name, void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpglobal.html#uniquifyConnectionName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    pointer : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpGlobal::uniquifyConnectionName(const QString &name, void
    #      *pointer)
    pointer = CuteMixin._memoryOf(pointer, None, True)
    return Rituals.callFrom(
        'QtHelp',
        'ritual_ZN11QHelpGlobal22uniquifyConnectionNameERK7QStringPv',
        name, pointer[0],
    )

  @staticmethod
  @overload(str)
  def documentTitle(content: str) -> str:
    """
    Calls Qt's 'QString QHelpGlobal::documentTitle(const QString &content)'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpglobal.html#documentTitle

    Parameters
    ----------

    content : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpGlobal::documentTitle(const QString &content)
    return Rituals.callFrom(
        'QtHelp', 'ritual_ZN11QHelpGlobal13documentTitleERK7QString',
        content,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHelpGlobal'

  #  Qt's '~QHelpGlobal()'. Naming it makes this a value class: Python owns
  #  every C++ QHelpGlobal behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QHelpGlobalD1Ev'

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

  def __copy__(self) -> QHelpGlobal:
    """
    Gives a new QHelpGlobal made by Qt's copy constructor: a C++ QHelpGlobal
    of its own, which Python owns, holding what this one holds.
    """
    return QHelpGlobal(self)

  def __deepcopy__(self, memo: dict) -> QHelpGlobal:
    """As '__copy__': C++ copies a QHelpGlobal whole."""
    return QHelpGlobal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHelpGlobal::QHelpGlobal()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhelpglobal.html#QHelpGlobal
    """
    #  QHelpGlobal::QHelpGlobal()
    self._noteCreation(QHelpGlobal, lambda: Rituals.callFrom(
        'QtHelp', 'ritual_ZN11QHelpGlobalC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHelpGlobal) -> None:
    """
    Calls Qt's 'QHelpGlobal::QHelpGlobal(const QHelpGlobal &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qhelpglobal.html#QHelpGlobal

    Parameters
    ----------

    other : QHelpGlobal
      Passed on as a value: Qt reads the C++ QHelpGlobal, which stays
      Python's own.
    """
    #  QHelpGlobal::QHelpGlobal(const QHelpGlobal &other)
    self._noteCreation(QHelpGlobal, lambda: Rituals.callFrom(
        'QtHelp', 'ritual_ZN11QHelpGlobalC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
