"""
QDirIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qdiriterator.h, Qt 6.12.0. Changes made here are lost, save
#  '__iter__', '__next__', written by hand on 2026-12-23, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals
from . import QDir, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QFileInfo


class QDirIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDirIterator: a plain Python object standing in front
  of one C++ QDirIterator.

  Nothing of Qt takes a QDirIterator over once a program made it, so the C++
  QDirIterator behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QDirIterator that has a ritual and that Python can
  call so far, 7 names in all: 'next', 'nextFileInfo', 'hasNext', 'fileName',
  'filePath', 'fileInfo', 'path'. It can be made from Python, in 4 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDirIterator::~QDirIterator()': the destructor: Python removes its
    C++ QDirIterator by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QDirIterator is created by 'QDirIterator(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QDirIterator a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  """

  #  The enums Qt writes inside QDirIterator, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class IteratorFlag(CuteFlags):
    """
    The flags enum 'QDirIterator::IteratorFlag' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QDirIterator::IteratorFlags'.
    """

    NoIteratorFlags = 0x0
    FollowSymlinks = 0x1
    Subdirectories = 0x2

  IteratorFlags = IteratorFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDirIterator'

  #  What C++ makes a QDirIterator of, unasked, where a QDirIterator is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QDirIterator is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDir', 'str',)

  #  Qt's '~QDirIterator()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QDirIterator behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN12QDirIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QDirIterator::hasNext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#hasNext
    """
    #  bool QDirIterator::hasNext() const
    return self.uglySide.call('ritual_ZNK12QDirIterator7hasNextEv')

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QDirIterator::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirIterator::fileName() const
    return self.uglySide.call('ritual_ZNK12QDirIterator8fileNameEv')

  def filePath(self) -> str:
    """
    Calls Qt's 'QString QDirIterator::filePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#filePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirIterator::filePath() const
    return self.uglySide.call('ritual_ZNK12QDirIterator8filePathEv')

  def fileInfo(self) -> QFileInfo:
    """
    Calls Qt's 'QFileInfo QDirIterator::fileInfo() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#fileInfo

    Returns
    -------

    QFileInfo
      A new cute QFileInfo around the copy Qt gave back. Python owns it.
    """
    #  QFileInfo QDirIterator::fileInfo() const
    address = self.uglySide.call('ritual_ZNK12QDirIterator8fileInfoEv')
    from . import QFileInfo
    return QFileInfo._cuteOwning(address)

  def path(self) -> str:
    """
    Calls Qt's 'QString QDirIterator::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#path

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirIterator::path() const
    return self.uglySide.call('ritual_ZNK12QDirIterator4pathEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __iter__(self) -> QDirIterator:
    """
    Lets a loop go over what is left: 'for path in QDirIterator(folder)'. It
    is this object itself, and is at its end after. Written by hand on
    2026-12-23 (the ledger's P221).
    """
    return self

  def __next__(self) -> str:
    """Gives the next one, as 'next' does, for a loop; see '__iter__'."""
    if not QDirIterator.hasNext(self):
      raise StopIteration
    return QDirIterator.next(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDir)
  @overload(QDir, IteratorFlags)
  def __init__(
      self,
      dir: QDir,
      flags: IteratorFlags = IteratorFlags.NoIteratorFlags,
  ) -> None:
    """
    Calls Qt's 'QDirIterator::QDirIterator(const QDir &dir, IteratorFlags
    flags)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#QDirIterator

    Parameters
    ----------

    dir : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.NoIteratorFlags.
    """
    #  QDirIterator::QDirIterator(const QDir &dir, IteratorFlags flags)
    self._noteCreation(QDirIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDirIteratorC1ERK4QDir6QFlagsINS_12IteratorFlagEE',
        self._valueOf(dir), flags.value,
    ))
    self._getUglySide()

  @overload(str)
  @overload(str, IteratorFlags)
  def __init__(
      self,
      path: str,
      flags: IteratorFlags = IteratorFlags.NoIteratorFlags,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDirIterator::QDirIterator(const QString
    &path, IteratorFlags flags)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#QDirIterator

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.NoIteratorFlags.
    """
    #  QDirIterator::QDirIterator(const QString &path, IteratorFlags flags)
    self._noteCreation(QDirIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDirIteratorC1ERK7QString6QFlagsINS_12IteratorFlagEE',
        path, flags.value,
    ))

  @overload(str, QDir.Filters)
  @overload(str, QDir.Filters, IteratorFlags)
  def __init__(
      self,
      path: str,
      filter: QDir.Filters,
      flags: IteratorFlags = IteratorFlags.NoIteratorFlags,
  ) -> None:
    """
    Notes what was given, for Qt's 'QDirIterator::QDirIterator(const QString
    &path, QDir::Filters filter, IteratorFlags flags)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#QDirIterator

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    filter : QDir.Filters
      Passed on as its number.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.NoIteratorFlags.
    """
    #  QDirIterator::QDirIterator(const QString &path, QDir::Filters filter,
    #      IteratorFlags flags)
    self._noteCreation(QDirIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDirIteratorC1ERK7QString6QFlagsIN4QDir6FilterEES3_INS_'
        '12IteratorFlagEE',
        path, filter.value, flags.value,
    ))

  @overload(str, QStringList)
  @overload(str, QStringList, QDir.Filters)
  @overload(str, QStringList, QDir.Filters, IteratorFlags)
  def __init__(
      self,
      path: str,
      nameFilters: QStringList,
      filters: QDir.Filters = QDir.Filters.NoFilter,
      flags: IteratorFlags = IteratorFlags.NoIteratorFlags,
  ) -> None:
    """
    Calls Qt's 'QDirIterator::QDirIterator(const QString &path, const
    QStringList &nameFilters, QDir::Filters filters, IteratorFlags flags)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#QDirIterator

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    nameFilters : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    filters : QDir.Filters
      Passed on as its number. May be left out, as in Qt: it is then
      QDir.Filters.NoFilter.

    flags : IteratorFlags
      Passed on as its number. May be left out, as in Qt: it is then
      IteratorFlags.NoIteratorFlags.
    """
    #  QDirIterator::QDirIterator(const QString &path, const QStringList
    #      &nameFilters, QDir::Filters filters, IteratorFlags flags)
    self._noteCreation(QDirIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN12QDirIteratorC1ERK7QStringRK5QListIS0_E6QFlagsIN4QDir6Fi'
        'lterEES7_INS_12IteratorFlagEE',
        path, self._valueOf(nameFilters), filters.value, flags.value,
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

  def next(self) -> str:
    """
    Calls Qt's 'QString QDirIterator::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#next

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDirIterator::next()
    return self.uglySide.call('ritual_ZN12QDirIterator4nextEv')

  def nextFileInfo(self) -> QFileInfo:
    """
    Calls Qt's 'QFileInfo QDirIterator::nextFileInfo()'.

    Qt's own words: https://doc.qt.io/qt-6/qdiriterator.html#nextFileInfo

    Returns
    -------

    QFileInfo
      A new cute QFileInfo around the copy Qt gave back. Python owns it.
    """
    #  QFileInfo QDirIterator::nextFileInfo()
    address = self.uglySide.call('ritual_ZN12QDirIterator12nextFileInfoEv')
    from . import QFileInfo
    return QFileInfo._cuteOwning(address)
