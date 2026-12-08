"""
QCoapOptionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapoption_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCoapOptionPrivate to be private: it declares the class in a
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
from . import QCoapOption

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QCoapOptionPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCoapOptionPrivate: a plain Python object standing in
  front of one C++ QCoapOptionPrivate.

  C++ hands a QCoapOptionPrivate around as a copy, so every C++
  QCoapOptionPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCoapOptionPrivate yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QCoapOptionPrivate that
  Python can read are attributes, 2 in all: 'name', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCoapOptionPrivate::~QCoapOptionPrivate()': the destructor: Python
    removes its C++ QCoapOptionPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 2 leans on 'QCoapOptionPrivate; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ QCoapOptionPrivate is created at the first use, not by
    'QCoapOptionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCoapOptionPrivate back gives a copy the ritual made
    for Python, in a new cute QCoapOptionPrivate.
  - Each name of Qt's QCoapOptionPrivate that has no cute function yet,
    'setValue', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapOptionPrivate'

  #  Qt's '~QCoapOptionPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QCoapOptionPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QCoapOptionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapOptionPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QCoapOption.OptionName:
    """
    Reads Qt's data member 'QCoapOption::OptionName
    QCoapOptionPrivate::name'.
    """
    #  reads the data member QCoapOption::OptionName QCoapOptionPrivate::name
    return QCoapOption.OptionName(self.uglySide.call(
        'ritual_get_18QCoapOptionPrivate4name',
    ))

  @value.GET
  def _getValue(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QCoapOptionPrivate::value' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCoapOptionPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QCoapOptionPrivate::value
    address = self.uglySide.call('ritual_get_18QCoapOptionPrivate5value')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QCoapOption.OptionName) -> None:
    """
    Writes Qt's data member 'QCoapOption::OptionName
    QCoapOptionPrivate::name'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCoapOption.OptionName):
      raise TypeException('name', value, QCoapOption.OptionName)
    #  writes the data member QCoapOption::OptionName
    #      QCoapOptionPrivate::name
    self.uglySide.call('ritual_set_18QCoapOptionPrivate4name', value.value)

  @value.SET
  def _setValue(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QCoapOptionPrivate::value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('value', value, QByteArray)
    #  writes the data member QByteArray QCoapOptionPrivate::value
    self.uglySide.call(
        'ritual_set_18QCoapOptionPrivate5value', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCoapOptionPrivate:
    """
    Gives a new QCoapOptionPrivate made by Qt's copy constructor: a C++
    QCoapOptionPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QCoapOptionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCoapOptionPrivate:
    """As '__copy__': C++ copies a QCoapOptionPrivate whole."""
    return QCoapOptionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCoapOptionPrivate::QCoapOptionPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapoptionprivate.html#QCoapOptionPrivate
    """
    #  QCoapOptionPrivate::QCoapOptionPrivate()
    self._noteCreation(QCoapOptionPrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN18QCoapOptionPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCoapOptionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCoapOptionPrivate::QCoapOptionPrivate(const QCoapOptionPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapoptionprivate.html#QCoapOptionPrivate

    Parameters
    ----------

    other : QCoapOptionPrivate
      Passed on as a value: Qt reads the C++ QCoapOptionPrivate, which stays
      Python's own.
    """
    #  QCoapOptionPrivate::QCoapOptionPrivate(const QCoapOptionPrivate
    #      &other)
    self._noteCreation(QCoapOptionPrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN18QCoapOptionPrivateC1ERKS_',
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

  @staticmethod
  def setValue(*__, **_) -> Never:
    """
    - Qt's 'void QCoapOptionPrivate::setValue(const QByteArray
      &opaqueValue)': Qt's library has no name for it, and its code in Qt's
      source does not compile apart from its file: unknown type name
      'lcCoapOption'; did you mean 'QCoapOption'?.
    - Qt's 'void QCoapOptionPrivate::setValue(const QString &value)': leans
      on 'QCoapOptionPrivate::setValue(QByteArray const&)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'void QCoapOptionPrivate::setValue(quint32 value)': leans on
      'QCoapOptionPrivate::setValue(QByteArray const&)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QCoapOptionPrivate.setValue' has no cute function yet. Qt's 'void "
        "QCoapOptionPrivate::setValue(const QByteArray &opaqueValue)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'lcCoapOption'; did "
        "you mean 'QCoapOption'?. Qt's 'void "
        "QCoapOptionPrivate::setValue(const QString &value)': leans on "
        "'QCoapOptionPrivate::setValue(QByteArray const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's 'void "
        "QCoapOptionPrivate::setValue(quint32 value)': leans on "
        "'QCoapOptionPrivate::setValue(QByteArray const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
