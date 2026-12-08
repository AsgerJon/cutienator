"""
QQmlJS::FileSelectedType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJS::FileSelectedType to be private: it declares the class in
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


class FileSelectedType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::FileSelectedType: a plain Python object
  standing in front of one C++ QQmlJS::FileSelectedType.

  C++ hands a QQmlJS::FileSelectedType around as a copy, so every C++
  QQmlJS::FileSelectedType behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlJS::FileSelectedType yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::FileSelectedType that Python can read are attributes, 2 in all:
  'fileSelector', 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::FileSelectedType::~FileSelectedType()': the destructor:
    Python removes its C++ QQmlJS::FileSelectedType by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQmlJS::FileSelectedType is created at the first use, not by
    'QQmlJS::FileSelectedType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::FileSelectedType back gives a copy the ritual
    made for Python, in a new cute QQmlJS::FileSelectedType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::FileSelectedType'

  #  Qt's '~QQmlJS::FileSelectedType()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::FileSelectedType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS16FileSelectedTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::FileSelectedType, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileSelector = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileSelector.GET
  def _getFileSelector(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::FileSelectedType::fileSelector'.
    """
    #  reads the data member QString QQmlJS::FileSelectedType::fileSelector
    return self.uglySide.call(
        'ritual_get_6QQmlJS16FileSelectedType12fileSelector',
    )

  @type.GET
  def _getType(self) -> QQmlJS.ContextualType:
    """
    Reads Qt's data member 'QQmlJS::ContextualType
    QQmlJS::FileSelectedType::type' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::FileSelectedType. It keeps this object alive while it is held.
    """
    #  reads the data member ContextualType QQmlJS::FileSelectedType::type
    address = self.uglySide.call('ritual_get_6QQmlJS16FileSelectedType4type')
    return QQmlJS.ContextualType._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileSelector.SET
  def _setFileSelector(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::FileSelectedType::fileSelector'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileSelector', value, str)
    #  writes the data member QString QQmlJS::FileSelectedType::fileSelector
    self.uglySide.call(
        'ritual_set_6QQmlJS16FileSelectedType12fileSelector', value,
    )

  @type.SET
  def _setType(self, value: QQmlJS.ContextualType) -> None:
    """
    Writes Qt's data member 'QQmlJS::ContextualType
    QQmlJS::FileSelectedType::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.ContextualType):
      raise TypeException('type', value, QQmlJS.ContextualType)
    #  writes the data member ContextualType QQmlJS::FileSelectedType::type
    self.uglySide.call(
        'ritual_set_6QQmlJS16FileSelectedType4type', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FileSelectedType:
    """
    Gives a new QQmlJS::FileSelectedType made by Qt's copy constructor: a C++
    QQmlJS::FileSelectedType of its own, which Python owns, holding what this
    one holds.
    """
    return FileSelectedType(self)

  def __deepcopy__(self, memo: dict) -> FileSelectedType:
    """As '__copy__': C++ copies a QQmlJS::FileSelectedType whole."""
    return FileSelectedType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::FileSelectedType::FileSelectedType()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-fileselectedtype.html#FileSelectedType
    """
    #  QQmlJS::FileSelectedType::FileSelectedType()
    self._noteCreation(FileSelectedType, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS16FileSelectedTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FileSelectedType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::FileSelectedType::FileSelectedType(const
    QQmlJS::FileSelectedType &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-fileselectedtype.html#FileSelectedType

    Parameters
    ----------

    other : FileSelectedType
      Passed on as a value: Qt reads the C++ QQmlJS::FileSelectedType, which
      stays Python's own.
    """
    #  QQmlJS::FileSelectedType::FileSelectedType(const
    #      QQmlJS::FileSelectedType &other)
    self._noteCreation(FileSelectedType, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS16FileSelectedTypeC1ERKS0_',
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


#  Qt's 'QList<QQmlJS::FileSelectedType>': the list of
#  QQmlJS::FileSelectedType, which 'QList[FileSelectedType]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QQmlJS::FileSelectedType.
QList.createSpecialization(
    FileSelectedType, 'value',
    make='ritual_list_make_QQmlJS__FileSelectedType',
    add='ritual_list_add_QQmlJS__FileSelectedType',
    size='ritual_list_size_QQmlJS__FileSelectedType',
    at='ritual_list_at_QQmlJS__FileSelectedType',
    drop='ritual_list_drop_QQmlJS__FileSelectedType',
)
