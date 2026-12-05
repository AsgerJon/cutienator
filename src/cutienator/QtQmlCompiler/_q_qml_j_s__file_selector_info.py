"""
QQmlJS::FileSelectorInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJS::FileSelectorInfo to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class FileSelectorInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::FileSelectorInfo: a plain Python object
  standing in front of one C++ QQmlJS::FileSelectorInfo.

  C++ hands a QQmlJS::FileSelectorInfo around as a copy, so every C++
  QQmlJS::FileSelectorInfo behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlJS::FileSelectorInfo yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::FileSelectorInfo that Python can read are attributes, 1 in all:
  'fileSelectedTypes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::FileSelectorInfo::~FileSelectorInfo()': the destructor:
    Python removes its C++ QQmlJS::FileSelectorInfo by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQmlJS::FileSelectorInfo is created at the first use, not by
    'QQmlJS::FileSelectorInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::FileSelectorInfo back gives a copy the ritual
    made for Python, in a new cute QQmlJS::FileSelectorInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::FileSelectorInfo'

  #  Qt's '~QQmlJS::FileSelectorInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::FileSelectorInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS16FileSelectorInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::FileSelectorInfo, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileSelectedTypes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileSelectedTypes.GET
  def _getFileSelectedTypes(self) -> QList[QQmlJS.FileSelectedType]:
    """
    Reads Qt's data member 'QList<QQmlJS::FileSelectedType>
    QQmlJS::FileSelectorInfo::fileSelectedTypes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::FileSelectorInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<FileSelectedType>
    #      QQmlJS::FileSelectorInfo::fileSelectedTypes
    address = self.uglySide.call(
        'ritual_get_6QQmlJS16FileSelectorInfo17fileSelectedTypes',
    )
    return QList[QQmlJS.FileSelectedType]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileSelectedTypes.SET
  def _setFileSelectedTypes(
      self,
      value: QList[QQmlJS.FileSelectedType],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlJS::FileSelectedType>
    QQmlJS::FileSelectorInfo::fileSelectedTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJS.FileSelectedType](value)
    if not isinstance(value, QList[QQmlJS.FileSelectedType]):
      raise TypeException(
          'fileSelectedTypes', value, QList[QQmlJS.FileSelectedType])
    #  writes the data member QList<FileSelectedType>
    #      QQmlJS::FileSelectorInfo::fileSelectedTypes
    self.uglySide.call(
        'ritual_set_6QQmlJS16FileSelectorInfo17fileSelectedTypes',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FileSelectorInfo:
    """
    Gives a new QQmlJS::FileSelectorInfo made by Qt's copy constructor: a C++
    QQmlJS::FileSelectorInfo of its own, which Python owns, holding what this
    one holds.
    """
    return FileSelectorInfo(self)

  def __deepcopy__(self, memo: dict) -> FileSelectorInfo:
    """As '__copy__': C++ copies a QQmlJS::FileSelectorInfo whole."""
    return FileSelectorInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::FileSelectorInfo::FileSelectorInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-fileselectorinfo.html#FileSelectorInfo
    """
    #  QQmlJS::FileSelectorInfo::FileSelectorInfo()
    self._noteCreation(FileSelectorInfo, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS16FileSelectorInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FileSelectorInfo) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::FileSelectorInfo::FileSelectorInfo(const
    QQmlJS::FileSelectorInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-fileselectorinfo.html#FileSelectorInfo

    Parameters
    ----------

    other : FileSelectorInfo
      Passed on as a value: Qt reads the C++ QQmlJS::FileSelectorInfo, which
      stays Python's own.
    """
    #  QQmlJS::FileSelectorInfo::FileSelectorInfo(const
    #      QQmlJS::FileSelectorInfo &other)
    self._noteCreation(FileSelectorInfo, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS16FileSelectorInfoC1ERKS0_',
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
