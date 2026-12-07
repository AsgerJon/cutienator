"""
QAbstractFileEngineIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractFileEngineIterator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QDir, QDirListing, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QFileInfo


class QAbstractFileEngineIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractFileEngineIterator: a plain Python object
  standing in front of one C++ QAbstractFileEngineIterator.

  What exists
  -----------

  Every function of Qt's QAbstractFileEngineIterator that has a ritual and
  that Python can call so far, 7 names in all: 'advance', 'path',
  'nameFilters', 'filters', 'currentFileName', 'currentFileInfo',
  'currentFilePath'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QAbstractFileEngineIterator that Python can read
  are attributes, 5 in all: 'm_fileInfo', 'm_filters', 'm_listingFilters',
  'm_nameFilters', 'm_path'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractFileEngineIterator::~QAbstractFileEngineIterator()': the
    destructor: Python never removes a C++ QAbstractFileEngineIterator.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAbstractFileEngineIterator is created at the first use, not by
    'QAbstractFileEngineIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractFileEngineIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractFileEngineIterator'

  #  A C++ QAbstractFileEngineIterator Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractFileEngineIterator'

  #  The functions Qt calls itself that QAbstractFileEngineIterator is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'advance': (
          ('_ZN27QAbstractFileEngineIterator7advanceEv',
           ('bool', 'number', ''),
           ()),
      ),
      'currentFileName': (
          ('_ZNK27QAbstractFileEngineIterator15currentFileNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'currentFileInfo': (
          ('_ZNK27QAbstractFileEngineIterator15currentFileInfoEv',
           ('address', 'value', 'QtCore:QFileInfo'),
           ()),
      ),
      'currentFilePath': (
          ('_ZNK27QAbstractFileEngineIterator15currentFilePathEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractFileEngineIterator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_fileInfo = Field()
  m_filters = Field()
  m_listingFilters = Field()
  m_nameFilters = Field()
  m_path = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileInfo.GET
  def _getM_fileInfo(self) -> QFileInfo:
    """
    Reads Qt's data member 'QFileInfo
    QAbstractFileEngineIterator::m_fileInfo' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractFileEngineIterator. It keeps this object alive while it is held.
    """
    #  reads the data member QFileInfo
    #      QAbstractFileEngineIterator::m_fileInfo
    address = self.uglySide.call(
        'ritual_get_27QAbstractFileEngineIterator10m_fileInfo',
    )
    from . import QFileInfo
    return QFileInfo._cuteInside(address, self)

  @m_filters.GET
  def _getM_filters(self) -> QDir.Filters:
    """
    Reads Qt's data member 'QDir::Filters
    QAbstractFileEngineIterator::m_filters'.
    """
    #  reads the data member QDir::Filters
    #      QAbstractFileEngineIterator::m_filters
    return QDir.Filters(self.uglySide.call(
        'ritual_get_27QAbstractFileEngineIterator9m_filters',
    ))

  @m_listingFilters.GET
  def _getM_listingFilters(self) -> QDirListing.IteratorFlags:
    """
    Reads Qt's data member 'QDirListing::IteratorFlags
    QAbstractFileEngineIterator::m_listingFilters'.
    """
    #  reads the data member QDirListing::IteratorFlags
    #      QAbstractFileEngineIterator::m_listingFilters
    return QDirListing.IteratorFlags(self.uglySide.call(
        'ritual_get_27QAbstractFileEngineIterator16m_listingFilters',
    ))

  @m_nameFilters.GET
  def _getM_nameFilters(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QAbstractFileEngineIterator::m_nameFilters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractFileEngineIterator. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QAbstractFileEngineIterator::m_nameFilters
    address = self.uglySide.call(
        'ritual_get_27QAbstractFileEngineIterator13m_nameFilters',
    )
    return QStringList._cuteInside(address, self)

  @m_path.GET
  def _getM_path(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractFileEngineIterator::m_path'.
    """
    #  reads the data member QString QAbstractFileEngineIterator::m_path
    return self.uglySide.call(
        'ritual_get_27QAbstractFileEngineIterator6m_path',
    )

  def path(self) -> str:
    """
    Calls Qt's 'QString QAbstractFileEngineIterator::path() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#path

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractFileEngineIterator::path() const
    return self.uglySide.call(
        'ritual_ZNK27QAbstractFileEngineIterator4pathEv',
    )

  def nameFilters(self) -> QStringList:
    """
    Calls Qt's 'QStringList QAbstractFileEngineIterator::nameFilters()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#nameFilters

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QAbstractFileEngineIterator::nameFilters() const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractFileEngineIterator11nameFiltersEv',
    )
    return QStringList._cuteOwning(address)

  def filters(self) -> QDir.Filters:
    """
    Calls Qt's 'QDir::Filters QAbstractFileEngineIterator::filters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#filters

    Returns
    -------

    QDir.Filters
      The value standing for the combination Qt gave back.
    """
    #  QDir::Filters QAbstractFileEngineIterator::filters() const
    return QDir.Filters(self.uglySide.call(
        'ritual_ZNK27QAbstractFileEngineIterator7filtersEv',
    ))

  @abstract
  def currentFileName(self) -> str:
    """
    Qt's 'QString QAbstractFileEngineIterator::currentFileName() const', an
    abstract method: a class built on QAbstractFileEngineIterator writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#currentFileName

    Returns
    -------

    str
      The text Qt gave back.
    """

  def currentFileInfo(self) -> QFileInfo:
    """
    Calls Qt's 'QFileInfo QAbstractFileEngineIterator::currentFileInfo()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#currentFileInfo

    Returns
    -------

    QFileInfo
      A new cute QFileInfo around the copy Qt gave back. Python owns it.
    """
    #  QFileInfo QAbstractFileEngineIterator::currentFileInfo() const
    ritual = 'ritual_ZNK27QAbstractFileEngineIterator15currentFileInfoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QAbstractFileEngineIterator15currentFileInfoEv')
    address = self.uglySide.call(ritual)
    from . import QFileInfo
    return QFileInfo._cuteOwning(address)

  def currentFilePath(self) -> str:
    """
    Calls Qt's 'QString QAbstractFileEngineIterator::currentFilePath()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#currentFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractFileEngineIterator::currentFilePath() const
    ritual = 'ritual_ZNK27QAbstractFileEngineIterator15currentFilePathEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QAbstractFileEngineIterator15currentFilePathEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileInfo.SET
  def _setM_fileInfo(self, value: QFileInfo) -> None:
    """
    Writes Qt's data member 'QFileInfo
    QAbstractFileEngineIterator::m_fileInfo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QFileInfo
    if not isinstance(value, QFileInfo):
      raise TypeException('m_fileInfo', value, QFileInfo)
    #  writes the data member QFileInfo
    #      QAbstractFileEngineIterator::m_fileInfo
    self.uglySide.call(
        'ritual_set_27QAbstractFileEngineIterator10m_fileInfo',
        self._valueOf(value),
    )

  @m_filters.SET
  def _setM_filters(self, value: QDir.Filters) -> None:
    """
    Writes Qt's data member 'QDir::Filters
    QAbstractFileEngineIterator::m_filters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDir.Filters):
      raise TypeException('m_filters', value, QDir.Filters)
    #  writes the data member QDir::Filters
    #      QAbstractFileEngineIterator::m_filters
    self.uglySide.call(
        'ritual_set_27QAbstractFileEngineIterator9m_filters', value.value,
    )

  @m_listingFilters.SET
  def _setM_listingFilters(self, value: QDirListing.IteratorFlags) -> None:
    """
    Writes Qt's data member 'QDirListing::IteratorFlags
    QAbstractFileEngineIterator::m_listingFilters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDirListing.IteratorFlags):
      raise TypeException(
          'm_listingFilters', value, QDirListing.IteratorFlags)
    #  writes the data member QDirListing::IteratorFlags
    #      QAbstractFileEngineIterator::m_listingFilters
    self.uglySide.call(
        'ritual_set_27QAbstractFileEngineIterator16m_listingFilters',
        value.value,
    )

  @m_nameFilters.SET
  def _setM_nameFilters(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QAbstractFileEngineIterator::m_nameFilters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_nameFilters', value, QStringList)
    #  writes the data member QStringList
    #      QAbstractFileEngineIterator::m_nameFilters
    self.uglySide.call(
        'ritual_set_27QAbstractFileEngineIterator13m_nameFilters',
        self._valueOf(value),
    )

  @m_path.SET
  def _setM_path(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractFileEngineIterator::m_path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_path', value, str)
    #  writes the data member QString QAbstractFileEngineIterator::m_path
    self.uglySide.call(
        'ritual_set_27QAbstractFileEngineIterator6m_path', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QDir.Filters, QStringList)
  def __init__(
      self,
      path: str,
      filters: QDir.Filters,
      nameFilters: QStringList,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractFileEngineIterator::QAbstractFileEngineIterator(const QString
    &path, QDir::Filters filters, const QStringList &nameFilters)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    filters : QDir.Filters
      Passed on as its number.

    nameFilters : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QAbstractFileEngineIterator::QAbstractFileEngineIterator(const QString
    #      &path, QDir::Filters filters, const QStringList &nameFilters)
    self._noteCreation(QAbstractFileEngineIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN27QAbstractFileEngineIteratorC1ERK7QString6QFlagsIN4QDir6'
        'FilterEERK5QListIS0_E',
        path, filters.value, self._valueOf(nameFilters),
    ))

  @overload(str, QDirListing.IteratorFlags, QStringList)
  def __init__(
      self,
      path: str,
      filters: QDirListing.IteratorFlags,
      nameFilters: QStringList,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractFileEngineIterator::QAbstractFileEngineIterator(const QString
    &path, QDirListing::IteratorFlags filters, const QStringList
    &nameFilters)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    filters : QDirListing.IteratorFlags
      Passed on as its number.

    nameFilters : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QAbstractFileEngineIterator::QAbstractFileEngineIterator(const QString
    #      &path, QDirListing::IteratorFlags filters, const QStringList
    #      &nameFilters)
    self._noteCreation(QAbstractFileEngineIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN27QAbstractFileEngineIteratorC1ERK7QString6QFlagsIN11QDir'
        'Listing12IteratorFlagEERK5QListIS0_E',
        path, filters.value, self._valueOf(nameFilters),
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

  @abstract
  def advance(self) -> bool:
    """
    Qt's 'bool QAbstractFileEngineIterator::advance()', an abstract method: a
    class built on QAbstractFileEngineIterator writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileengineiterator.html#advance
    """
