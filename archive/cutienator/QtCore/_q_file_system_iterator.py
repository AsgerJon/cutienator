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

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileSystemIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFileSystemIterator: a plain Python object standing
  in front of one C++ QFileSystemIterator.

  What exists
  -----------

  No function of Qt's QFileSystemIterator yet. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QFileSystemIterator that Python can read are attributes, 3
  in all: 'dirPath', 'dirEntry', 'lastError'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member struct dirent *
    QFileSystemIterator::dirEntry': a data member of a type Python has no way
    to hand over yet.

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

  #  The classes Qt writes inside QFileSystemIterator, each a class in here
  #  as in C++.

  class DirStreamCloser(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFileSystemIterator::DirStreamCloser: a plain
    Python object standing in front of one C++
    QFileSystemIterator::DirStreamCloser.

    C++ hands a QFileSystemIterator::DirStreamCloser around as a copy, so
    every C++ QFileSystemIterator::DirStreamCloser behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QFileSystemIterator::DirStreamCloser that has a
    ritual and that Python can call so far, 1 name in all: '__call__'. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFileSystemIterator::DirStreamCloser::~DirStreamCloser()': the
      destructor: Python removes its C++ QFileSystemIterator::DirStreamCloser
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QFileSystemIterator::DirStreamCloser is created at the first
      use, not by 'QFileSystemIterator::DirStreamCloser(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFileSystemIterator::DirStreamCloser back gives a
      copy the ritual made for Python, in a new cute
      QFileSystemIterator::DirStreamCloser.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFileSystemIterator::DirStreamCloser'

    #  Qt's '~QFileSystemIterator::DirStreamCloser()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QFileSystemIterator::DirStreamCloser behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN19QFileSystemIterator15DirStreamCloserD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DirStreamCloser:
      """
      Gives a new QFileSystemIterator::DirStreamCloser made by Qt's copy
      constructor: a C++ QFileSystemIterator::DirStreamCloser of its own,
      which Python owns, holding what this one holds.
      """
      return QFileSystemIterator.DirStreamCloser(self)

    def __deepcopy__(self, memo: dict) -> DirStreamCloser:
      """As '__copy__': C++ copies a QFileSystemIterator::DirStreamCloser whole."""
      return QFileSystemIterator.DirStreamCloser(self)

    @overload(int)
    @overload(NoneType)
    def __call__(self, dir: Optional[int]) -> None:
      """
      Calls Qt's 'void QFileSystemIterator::DirStreamCloser::operator()(DIR
      *dir)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystemiterator-dirstreamcloser.html

      Parameters
      ----------

      dir : Optional[int]
        The address of a 'DIR', which no cute class stands for, as a number:
        an int, passed on as it is. None is passed on as no address.
      """
      #  void QFileSystemIterator::DirStreamCloser::operator()(DIR *dir)
      self.uglySide.call(
          'ritual_ZN19QFileSystemIterator15DirStreamCloserclEP11__dirstream',
          dir,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFileSystemIterator::DirStreamCloser::DirStreamCloser()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystemiterator-dirstreamcloser.html
      """
      #  QFileSystemIterator::DirStreamCloser::DirStreamCloser()
      self._noteCreation(
          QFileSystemIterator.DirStreamCloser, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN19QFileSystemIterator15DirStreamCloserC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QFileSystemIterator.DirStreamCloser) -> None:
      """
      Notes what was given, for Qt's
      'QFileSystemIterator::DirStreamCloser::DirStreamCloser(const
      QFileSystemIterator::DirStreamCloser &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfilesystemiterator-dirstreamcloser.html

      Parameters
      ----------

      other : QFileSystemIterator.DirStreamCloser
        Passed on as a value: Qt reads the C++
        QFileSystemIterator::DirStreamCloser, which stays Python's own.
      """
      #  QFileSystemIterator::DirStreamCloser::DirStreamCloser(const
      #      QFileSystemIterator::DirStreamCloser &other)
      self._noteCreation(
          QFileSystemIterator.DirStreamCloser, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN19QFileSystemIterator15DirStreamCloserC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  dirEntry = Field()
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

  @dirEntry.GET
  def _getDirEntry(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct dirent * QFileSystemIterator::dirEntry'.
    """
    #  reads the data member struct dirent * QFileSystemIterator::dirEntry
    return self.uglySide.call('ritual_get_19QFileSystemIterator8dirEntry')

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
