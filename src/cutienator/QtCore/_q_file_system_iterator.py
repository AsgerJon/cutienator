"""
QFileSystemIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfilesystemiterator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFileSystemIterator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QFileSystemIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFileSystemIterator: a plain Python object standing
  in front of one C++ QFileSystemIterator.

  What exists
  -----------

  No function of Qt's QFileSystemIterator yet. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QFileSystemIterator that Python can read are attributes, 2
  in all: 'dirPath', 'lastError'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'reads the data member struct dirent *
    QFileSystemIterator::dirEntry': gives 'struct dirent', which has no cute
    class yet.

  What has no ritual
  ------------------

  9 of the 9 functions Qt declares: 5 cannot be called and cannot be called
  through the meta-object and cannot be copied; 4 forbidden.

  What to expect
  --------------

  - The C++ QFileSystemIterator is created at the first use, not by
    'QFileSystemIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileSystemIterator.
  - Each name of Qt's QFileSystemIterator that has no cute function yet,
    '__init__', 'advance', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileSystemIterator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileSystemIterator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dirPath = Field()
  lastError = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dirPath.GET
  def _getDirPath(self) -> str:
    """
    Reads Qt's data member 'QString QFileSystemIterator::dirPath'.
    """
    #  reads the data member QString QFileSystemIterator::dirPath
    return self.uglySide.call('ritual_get_19QFileSystemIterator7dirPath')

  @lastError.GET
  def _getLastError(self) -> int:
    """
    Reads Qt's data member 'int QFileSystemIterator::lastError'.
    """
    #  reads the data member int QFileSystemIterator::lastError
    return self.uglySide.call('ritual_get_19QFileSystemIterator9lastError')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dirPath.SET
  def _setDirPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileSystemIterator::dirPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('dirPath', value, str)
    #  writes the data member QString QFileSystemIterator::dirPath
    self.uglySide.call('ritual_set_19QFileSystemIterator7dirPath', value)

  @lastError.SET
  def _setLastError(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFileSystemIterator::lastError'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastError', value, int)
    #  writes the data member int QFileSystemIterator::lastError
    self.uglySide.call('ritual_set_19QFileSystemIterator9lastError', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QFileSystemIterator::QFileSystemIterator(const QFileSystemEntry
      &entry, QDir::Filters filters)': cannot be called and cannot be called
      through the meta-object and cannot be copied: no header file has its
      code, Qt's source does not mark it or its class for use from outside Qt
      or writes it 'inline' or nowhere, and it is no signal, slot or
      invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    - Qt's 'QFileSystemIterator::QFileSystemIterator(const QFileSystemEntry
      &entry)': cannot be called and cannot be called through the meta-object
      and cannot be copied: no header file has its code, Qt's source does not
      mark it or its class for use from outside Qt or writes it 'inline' or
      nowhere, and it is no signal, slot or invokable function giving back
      nothing, of a class built on QObject, and Qt's source has no code for
      it that could be told from the rest.
    - Qt's 'QFileSystemIterator::QFileSystemIterator(const QFileSystemEntry
      &entry, QDirListing::IteratorFlags filters)': cannot be called and
      cannot be called through the meta-object and cannot be copied: no
      header file has its code, Qt's source does not mark it or its class for
      use from outside Qt or writes it 'inline' or nowhere, and it is no
      signal, slot or invokable function giving back nothing, of a class
      built on QObject, and Qt's source has no code for it that could be told
      from the rest.
    """
    raise NotImplementedError(
        "'QFileSystemIterator.__init__' has no cute function yet. Qt's "
        "'QFileSystemIterator::QFileSystemIterator(const QFileSystemEntry "
        "&entry, QDir::Filters filters)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest. Qt's "
        "'QFileSystemIterator::QFileSystemIterator(const QFileSystemEntry "
        "&entry)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's "
        "'QFileSystemIterator::QFileSystemIterator(const QFileSystemEntry "
        "&entry, QDirListing::IteratorFlags filters)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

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
  def advance(*__, **_) -> Never:
    """
    Qt's 'std::optional<QDirEntryInfo> QFileSystemIterator::advance()':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QFileSystemIterator.advance' has no cute function yet. Qt's "
        "'std::optional<QDirEntryInfo> QFileSystemIterator::advance()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
