"""
QQmlJSDocumentEdit binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSDocumentEdit to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class QQmlJSDocumentEdit(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSDocumentEdit: a plain Python object standing in
  front of one C++ QQmlJSDocumentEdit.

  C++ hands a QQmlJSDocumentEdit around as a copy, so every C++
  QQmlJSDocumentEdit behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSDocumentEdit that has a ritual and that Python
  can call so far, 2 names in all: '__eq__', '__ne__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJSDocumentEdit that Python can read are attributes, 3 in all:
  'm_filename', 'm_location', 'm_replacement'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSDocumentEdit::~QQmlJSDocumentEdit()': the destructor: Python
    removes its C++ QQmlJSDocumentEdit by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSDocumentEdit is created at the first use, not by
    'QQmlJSDocumentEdit(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSDocumentEdit back gives a copy the ritual made
    for Python, in a new cute QQmlJSDocumentEdit.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSDocumentEdit'

  #  Qt's '~QQmlJSDocumentEdit()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJSDocumentEdit behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlJSDocumentEditD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSDocumentEdit, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_filename = Field()
  m_location = Field()
  m_replacement = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filename.GET
  def _getM_filename(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSDocumentEdit::m_filename'.
    """
    #  reads the data member QString QQmlJSDocumentEdit::m_filename
    return self.uglySide.call('ritual_get_18QQmlJSDocumentEdit10m_filename')

  @m_location.GET
  def _getM_location(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSDocumentEdit::m_location' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSDocumentEdit. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSDocumentEdit::m_location
    address = self.uglySide.call(
        'ritual_get_18QQmlJSDocumentEdit10m_location',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_replacement.GET
  def _getM_replacement(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSDocumentEdit::m_replacement'.
    """
    #  reads the data member QString QQmlJSDocumentEdit::m_replacement
    return self.uglySide.call(
        'ritual_get_18QQmlJSDocumentEdit13m_replacement',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filename.SET
  def _setM_filename(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSDocumentEdit::m_filename'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filename', value, str)
    #  writes the data member QString QQmlJSDocumentEdit::m_filename
    self.uglySide.call('ritual_set_18QQmlJSDocumentEdit10m_filename', value)

  @m_location.SET
  def _setM_location(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSDocumentEdit::m_location'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_location', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSDocumentEdit::m_location
    self.uglySide.call(
        'ritual_set_18QQmlJSDocumentEdit10m_location', self._valueOf(value),
    )

  @m_replacement.SET
  def _setM_replacement(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSDocumentEdit::m_replacement'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_replacement', value, str)
    #  writes the data member QString QQmlJSDocumentEdit::m_replacement
    self.uglySide.call(
        'ritual_set_18QQmlJSDocumentEdit13m_replacement', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSDocumentEdit:
    """
    Gives a new QQmlJSDocumentEdit made by Qt's copy constructor: a C++
    QQmlJSDocumentEdit of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSDocumentEdit(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSDocumentEdit:
    """As '__copy__': C++ copies a QQmlJSDocumentEdit whole."""
    return QQmlJSDocumentEdit(self)

  @overload(THIS)
  def __eq__(self, rhs: QQmlJSDocumentEdit) -> bool:
    """
    Calls Qt's 'bool operator==(const QQmlJSDocumentEdit &lhs, const
    QQmlJSDocumentEdit &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsdocumentedit.html#operator==

    Parameters
    ----------

    rhs : QQmlJSDocumentEdit
      Passed on as a value: Qt reads the C++ QQmlJSDocumentEdit, which stays
      Python's own.
    """
    #  bool operator==(const QQmlJSDocumentEdit &lhs, const
    #      QQmlJSDocumentEdit &rhs)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZeqRK18QQmlJSDocumentEditS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QQmlJSDocumentEdit) -> bool:
    """
    Calls Qt's 'bool operator!=(const QQmlJSDocumentEdit &lhs, const
    QQmlJSDocumentEdit &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsdocumentedit.html#operator!=

    Parameters
    ----------

    rhs : QQmlJSDocumentEdit
      Passed on as a value: Qt reads the C++ QQmlJSDocumentEdit, which stays
      Python's own.
    """
    #  bool operator!=(const QQmlJSDocumentEdit &lhs, const
    #      QQmlJSDocumentEdit &rhs)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZneRK18QQmlJSDocumentEditS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSDocumentEdit::QQmlJSDocumentEdit()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsdocumentedit.html#QQmlJSDocumentEdit
    """
    #  QQmlJSDocumentEdit::QQmlJSDocumentEdit()
    self._noteCreation(QQmlJSDocumentEdit, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN18QQmlJSDocumentEditC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSDocumentEdit) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSDocumentEdit::QQmlJSDocumentEdit(const QQmlJSDocumentEdit
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsdocumentedit.html#QQmlJSDocumentEdit

    Parameters
    ----------

    other : QQmlJSDocumentEdit
      Passed on as a value: Qt reads the C++ QQmlJSDocumentEdit, which stays
      Python's own.
    """
    #  QQmlJSDocumentEdit::QQmlJSDocumentEdit(const QQmlJSDocumentEdit
    #      &other)
    self._noteCreation(QQmlJSDocumentEdit, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN18QQmlJSDocumentEditC1ERKS_',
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


#  Qt's 'QList<QQmlJSDocumentEdit>': the list of QQmlJSDocumentEdit, which
#  'QList[QQmlJSDocumentEdit]' gives. It is made here, so that there is one
#  as soon as there can be a QQmlJSDocumentEdit.
QList.createSpecialization(
    QQmlJSDocumentEdit, 'value',
    make='ritual_list_make_QQmlJSDocumentEdit',
    add='ritual_list_add_QQmlJSDocumentEdit',
    size='ritual_list_size_QQmlJSDocumentEdit',
    at='ritual_list_at_QQmlJSDocumentEdit',
    drop='ritual_list_drop_QQmlJSDocumentEdit',
)
