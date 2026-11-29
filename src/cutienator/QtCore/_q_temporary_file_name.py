"""
QTemporaryFileName binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtemporaryfile_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTemporaryFileName to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QTemporaryFileName(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTemporaryFileName: a plain Python object standing in
  front of one C++ QTemporaryFileName.

  C++ hands a QTemporaryFileName around as a copy, so every C++
  QTemporaryFileName behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTemporaryFileName yet. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QTemporaryFileName that
  Python can read are attributes, 3 in all: 'path', 'pos', 'length'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTemporaryFileName::~QTemporaryFileName()': the destructor: Python
    removes its C++ QTemporaryFileName by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QTemporaryFileName is created at the first use, not by
    'QTemporaryFileName(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTemporaryFileName back gives a copy the ritual made
    for Python, in a new cute QTemporaryFileName.
  - Each name of Qt's QTemporaryFileName that has no cute function yet,
    'generateNext', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTemporaryFileName'

  #  Qt's '~QTemporaryFileName()'. Naming it makes this a value class: Python
  #  owns every C++ QTemporaryFileName behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QTemporaryFileNameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTemporaryFileName, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  path = Field()
  pos = Field()
  length = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> QByteArray:
    """
    Reads Qt's data member 'QFileSystemEntry::NativePath
    QTemporaryFileName::path' in place: what it gives stands for the member
    itself, and a change made through it changes this QTemporaryFileName. It
    keeps this object alive while it is held.
    """
    #  reads the data member QFileSystemEntry::NativePath
    #      QTemporaryFileName::path
    address = self.uglySide.call('ritual_get_18QTemporaryFileName4path')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTemporaryFileName::pos'.
    """
    #  reads the data member qsizetype QTemporaryFileName::pos
    return self.uglySide.call('ritual_get_18QTemporaryFileName3pos')

  @length.GET
  def _getLength(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTemporaryFileName::length'.
    """
    #  reads the data member qsizetype QTemporaryFileName::length
    return self.uglySide.call('ritual_get_18QTemporaryFileName6length')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.SET
  def _setPath(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QFileSystemEntry::NativePath
    QTemporaryFileName::path'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('path', value, QByteArray)
    #  writes the data member QFileSystemEntry::NativePath
    #      QTemporaryFileName::path
    self.uglySide.call(
        'ritual_set_18QTemporaryFileName4path', self._valueOf(value),
    )

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTemporaryFileName::pos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member qsizetype QTemporaryFileName::pos
    self.uglySide.call('ritual_set_18QTemporaryFileName3pos', value)

  @length.SET
  def _setLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTemporaryFileName::length'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('length', value, int)
    #  writes the data member qsizetype QTemporaryFileName::length
    self.uglySide.call('ritual_set_18QTemporaryFileName6length', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTemporaryFileName:
    """
    Gives a new QTemporaryFileName made by Qt's copy constructor: a C++
    QTemporaryFileName of its own, which Python owns, holding what this one
    holds.
    """
    return QTemporaryFileName(self)

  def __deepcopy__(self, memo: dict) -> QTemporaryFileName:
    """As '__copy__': C++ copies a QTemporaryFileName whole."""
    return QTemporaryFileName(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QTemporaryFileName) -> None:
    """
    Notes what was given, for Qt's
    'QTemporaryFileName::QTemporaryFileName(const QTemporaryFileName
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtemporaryfilename.html#QTemporaryFileName

    Parameters
    ----------

    other : QTemporaryFileName
      Passed on as a value: Qt reads the C++ QTemporaryFileName, which stays
      Python's own.
    """
    #  QTemporaryFileName::QTemporaryFileName(const QTemporaryFileName
    #      &other)
    self._noteCreation(QTemporaryFileName, lambda: Rituals.call(
        'ritual_ZN18QTemporaryFileNameC1ERKS_', self._valueOf(other),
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
  def generateNext(*__, **_) -> Never:
    """
    Qt's 'QFileSystemEntry::NativePath QTemporaryFileName::generateNext()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier 'Char'; did you
    mean 'char'?.
    """
    raise NotImplementedError(
        "'QTemporaryFileName.generateNext' has no cute function yet. Qt's "
        "'QFileSystemEntry::NativePath QTemporaryFileName::generateNext()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'Char'; did you mean 'char'?.")
