"""
QQmlJSResourceFileMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsresourcefilemapper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSResourceFileMapper to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QFile
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFile = WAIT['QFile']


class QQmlJSResourceFileMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSResourceFileMapper: a plain Python object
  standing in front of one C++ QQmlJSResourceFileMapper.

  C++ hands a QQmlJSResourceFileMapper around as a copy, so every C++
  QQmlJSResourceFileMapper behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSResourceFileMapper that has a ritual and that
  Python can call so far, 11 names in all: 'allQmlJSFilter',
  'localFileFilter', 'resourceFileFilter', 'resourceQmlDirectoryFilter',
  'isEmpty', 'isFile', 'filter', 'filePaths', 'resourcePaths', 'entry',
  'populateFromQrcFile'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlJSResourceFileMapper that Python
  can read are attributes, 1 in all: 'qrcPathToFileSystemPath'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSResourceFileMapper::~QQmlJSResourceFileMapper()': the
    destructor: Python removes its C++ QQmlJSResourceFileMapper by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSResourceFileMapper is created at the first use, not by
    'QQmlJSResourceFileMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSResourceFileMapper back gives a copy the ritual
    made for Python, in a new cute QQmlJSResourceFileMapper.
  """

  #  The enums Qt writes inside QQmlJSResourceFileMapper, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class FilterMode(CuteFlags):
    """
    The flags enum 'QQmlJSResourceFileMapper::FilterMode' of Qt, with the 4
    names Qt gives in it. Qt names the type of its combinations
    'QQmlJSResourceFileMapper::FilterFlags'.
    """

    File = 0x0
    Directory = 0x1
    Resource = 0x2
    Recurse = 0x4

  FilterFlags = FilterMode

  #  The classes Qt writes inside QQmlJSResourceFileMapper, each a class in
  #  here as in C++.

  class Entry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSResourceFileMapper::Entry: a plain Python
    object standing in front of one C++ QQmlJSResourceFileMapper::Entry.

    C++ hands a QQmlJSResourceFileMapper::Entry around as a copy, so every
    C++ QQmlJSResourceFileMapper::Entry behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQmlJSResourceFileMapper::Entry that has a ritual
    and that Python can call so far, 1 name in all: 'isValid'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSResourceFileMapper::Entry that Python can read are attributes, 2 in
    all: 'resourcePath', 'filePath'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSResourceFileMapper::Entry::~Entry()': the destructor:
      Python removes its C++ QQmlJSResourceFileMapper::Entry by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSResourceFileMapper::Entry is created at the first use,
      not by 'QQmlJSResourceFileMapper::Entry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSResourceFileMapper::Entry back gives a copy
      the ritual made for Python, in a new cute
      QQmlJSResourceFileMapper::Entry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSResourceFileMapper::Entry'

    #  Qt's '~QQmlJSResourceFileMapper::Entry()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSResourceFileMapper::Entry
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QQmlJSResourceFileMapper5EntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSResourceFileMapper::Entry, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    resourcePath = Field()
    filePath = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @resourcePath.GET
    def _getResourcePath(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSResourceFileMapper::Entry::resourcePath'.
      """
      #  reads the data member QString
      #      QQmlJSResourceFileMapper::Entry::resourcePath
      return self.uglySide.call(
          'ritual_get_24QQmlJSResourceFileMapper5Entry12resourcePath',
      )

    @filePath.GET
    def _getFilePath(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSResourceFileMapper::Entry::filePath'.
      """
      #  reads the data member QString
      #      QQmlJSResourceFileMapper::Entry::filePath
      return self.uglySide.call(
          'ritual_get_24QQmlJSResourceFileMapper5Entry8filePath',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QQmlJSResourceFileMapper::Entry::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsresourcefilemapper-entry.html#isValid
      """
      #  bool QQmlJSResourceFileMapper::Entry::isValid() const
      return self.uglySide.call(
          'ritual_ZNK24QQmlJSResourceFileMapper5Entry7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @resourcePath.SET
    def _setResourcePath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSResourceFileMapper::Entry::resourcePath'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('resourcePath', value, str)
      #  writes the data member QString
      #      QQmlJSResourceFileMapper::Entry::resourcePath
      self.uglySide.call(
          'ritual_set_24QQmlJSResourceFileMapper5Entry12resourcePath', value,
      )

    @filePath.SET
    def _setFilePath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSResourceFileMapper::Entry::filePath'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('filePath', value, str)
      #  writes the data member QString
      #      QQmlJSResourceFileMapper::Entry::filePath
      self.uglySide.call(
          'ritual_set_24QQmlJSResourceFileMapper5Entry8filePath', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Entry:
      """
      Gives a new QQmlJSResourceFileMapper::Entry made by Qt's copy
      constructor: a C++ QQmlJSResourceFileMapper::Entry of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSResourceFileMapper.Entry(self)

    def __deepcopy__(self, memo: dict) -> Entry:
      """As '__copy__': C++ copies a QQmlJSResourceFileMapper::Entry whole."""
      return QQmlJSResourceFileMapper.Entry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSResourceFileMapper::Entry::Entry()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsresourcefilemapper-entry.html#Entry
      """
      #  QQmlJSResourceFileMapper::Entry::Entry()
      self._noteCreation(
          QQmlJSResourceFileMapper.Entry, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN24QQmlJSResourceFileMapper5EntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSResourceFileMapper.Entry) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSResourceFileMapper::Entry::Entry(const
      QQmlJSResourceFileMapper::Entry &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsresourcefilemapper-entry.html#Entry

      Parameters
      ----------

      other : QQmlJSResourceFileMapper.Entry
        Passed on as a value: Qt reads the C++
        QQmlJSResourceFileMapper::Entry, which stays Python's own.
      """
      #  QQmlJSResourceFileMapper::Entry::Entry(const
      #      QQmlJSResourceFileMapper::Entry &other)
      self._noteCreation(
          QQmlJSResourceFileMapper.Entry, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN24QQmlJSResourceFileMapper5EntryC1ERKS0_',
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

  #  Qt's 'QList<QQmlJSResourceFileMapper::Entry>': the list of
  #  QQmlJSResourceFileMapper::Entry, which 'QList[Entry]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQmlJSResourceFileMapper::Entry.
  QList.createSpecialization(
      Entry, 'value',
      make='ritual_list_make_QQmlJSResourceFileMapper__Entry',
      add='ritual_list_add_QQmlJSResourceFileMapper__Entry',
      size='ritual_list_size_QQmlJSResourceFileMapper__Entry',
      at='ritual_list_at_QQmlJSResourceFileMapper__Entry',
      drop='ritual_list_drop_QQmlJSResourceFileMapper__Entry',
  )

  class Filter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSResourceFileMapper::Filter: a plain Python
    object standing in front of one C++ QQmlJSResourceFileMapper::Filter.

    C++ hands a QQmlJSResourceFileMapper::Filter around as a copy, so every
    C++ QQmlJSResourceFileMapper::Filter behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlJSResourceFileMapper::Filter yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSResourceFileMapper::Filter that Python can read are attributes, 2
    in all: 'path', 'suffixes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSResourceFileMapper::Filter::~Filter()': the destructor:
      Python removes its C++ QQmlJSResourceFileMapper::Filter by it, and has
      no other use for it.
    - Qt's 'reads the data member FilterFlags
      QQmlJSResourceFileMapper::Filter::flags': gives the enum
      'QQmlJSResourceFileMapper::FilterMode', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QQmlJSResourceFileMapper::Filter is created at the first use,
      not by 'QQmlJSResourceFileMapper::Filter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSResourceFileMapper::Filter back gives a copy
      the ritual made for Python, in a new cute
      QQmlJSResourceFileMapper::Filter.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSResourceFileMapper::Filter'

    #  Qt's '~QQmlJSResourceFileMapper::Filter()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSResourceFileMapper::Filter
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QQmlJSResourceFileMapper6FilterD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSResourceFileMapper::Filter, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    path = Field()
    suffixes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSResourceFileMapper::Filter::path'.
      """
      #  reads the data member QString QQmlJSResourceFileMapper::Filter::path
      return self.uglySide.call(
          'ritual_get_24QQmlJSResourceFileMapper6Filter4path',
      )

    @suffixes.GET
    def _getSuffixes(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QQmlJSResourceFileMapper::Filter::suffixes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSResourceFileMapper::Filter. It keeps this object alive while it
      is held.
      """
      #  reads the data member QStringList
      #      QQmlJSResourceFileMapper::Filter::suffixes
      address = self.uglySide.call(
          'ritual_get_24QQmlJSResourceFileMapper6Filter8suffixes',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSResourceFileMapper::Filter::path'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString
      #      QQmlJSResourceFileMapper::Filter::path
      self.uglySide.call(
          'ritual_set_24QQmlJSResourceFileMapper6Filter4path', value,
      )

    @suffixes.SET
    def _setSuffixes(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QQmlJSResourceFileMapper::Filter::suffixes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('suffixes', value, QStringList)
      #  writes the data member QStringList
      #      QQmlJSResourceFileMapper::Filter::suffixes
      self.uglySide.call(
          'ritual_set_24QQmlJSResourceFileMapper6Filter8suffixes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Filter:
      """
      Gives a new QQmlJSResourceFileMapper::Filter made by Qt's copy
      constructor: a C++ QQmlJSResourceFileMapper::Filter of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSResourceFileMapper.Filter(self)

    def __deepcopy__(self, memo: dict) -> Filter:
      """As '__copy__': C++ copies a QQmlJSResourceFileMapper::Filter whole."""
      return QQmlJSResourceFileMapper.Filter(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSResourceFileMapper::Filter::Filter()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsresourcefilemapper-filter.html#Filter
      """
      #  QQmlJSResourceFileMapper::Filter::Filter()
      self._noteCreation(
          QQmlJSResourceFileMapper.Filter, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN24QQmlJSResourceFileMapper6FilterC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSResourceFileMapper.Filter) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSResourceFileMapper::Filter::Filter(const
      QQmlJSResourceFileMapper::Filter &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsresourcefilemapper-filter.html#Filter

      Parameters
      ----------

      other : QQmlJSResourceFileMapper.Filter
        Passed on as a value: Qt reads the C++
        QQmlJSResourceFileMapper::Filter, which stays Python's own.
      """
      #  QQmlJSResourceFileMapper::Filter::Filter(const
      #      QQmlJSResourceFileMapper::Filter &other)
      self._noteCreation(
          QQmlJSResourceFileMapper.Filter, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN24QQmlJSResourceFileMapper6FilterC1ERKS0_',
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

  @staticmethod
  def allQmlJSFilter() -> Filter:
    """
    Calls Qt's 'Filter QQmlJSResourceFileMapper::allQmlJSFilter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#allQmlJSFilter

    Returns
    -------

    Filter
      A new cute QQmlJSResourceFileMapper::Filter around the copy Qt gave
      back. Python owns it.
    """
    #  Filter QQmlJSResourceFileMapper::allQmlJSFilter()
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN24QQmlJSResourceFileMapper14allQmlJSFilterEv',
    )
    return QQmlJSResourceFileMapper.Filter._cuteOwning(address)

  @staticmethod
  @overload(str)
  def localFileFilter(file: str) -> Filter:
    """
    Calls Qt's 'Filter QQmlJSResourceFileMapper::localFileFilter(const
    QString &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#localFileFilter

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Filter
      A new cute QQmlJSResourceFileMapper::Filter around the copy Qt gave
      back. Python owns it.
    """
    #  Filter QQmlJSResourceFileMapper::localFileFilter(const QString &file)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN24QQmlJSResourceFileMapper15localFileFilterERK7QString',
        file,
    )
    return QQmlJSResourceFileMapper.Filter._cuteOwning(address)

  @staticmethod
  @overload(str)
  def resourceFileFilter(file: str) -> Filter:
    """
    Calls Qt's 'Filter QQmlJSResourceFileMapper::resourceFileFilter(const
    QString &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#resourceFileFilter

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Filter
      A new cute QQmlJSResourceFileMapper::Filter around the copy Qt gave
      back. Python owns it.
    """
    #  Filter QQmlJSResourceFileMapper::resourceFileFilter(const QString
    #      &file)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN24QQmlJSResourceFileMapper18resourceFileFilterERK7QString',
        file,
    )
    return QQmlJSResourceFileMapper.Filter._cuteOwning(address)

  @staticmethod
  @overload(str)
  def resourceQmlDirectoryFilter(directory: str) -> Filter:
    """
    Calls Qt's 'Filter
    QQmlJSResourceFileMapper::resourceQmlDirectoryFilter(const QString
    &directory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html

    Parameters
    ----------

    directory : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Filter
      A new cute QQmlJSResourceFileMapper::Filter around the copy Qt gave
      back. Python owns it.
    """
    #  Filter QQmlJSResourceFileMapper::resourceQmlDirectoryFilter(const
    #      QString &directory)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN24QQmlJSResourceFileMapper26resourceQmlDirectoryFilterERK'
        '7QString',
        directory,
    )
    return QQmlJSResourceFileMapper.Filter._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSResourceFileMapper'

  #  Qt's '~QQmlJSResourceFileMapper()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJSResourceFileMapper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQmlJSResourceFileMapperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSResourceFileMapper, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  qrcPathToFileSystemPath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qrcPathToFileSystemPath.GET
  def _getQrcPathToFileSystemPath(self) -> QList[Entry]:
    """
    Reads Qt's data member 'QList<QQmlJSResourceFileMapper::Entry>
    QQmlJSResourceFileMapper::qrcPathToFileSystemPath' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJSResourceFileMapper. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Entry>
    #      QQmlJSResourceFileMapper::qrcPathToFileSystemPath
    address = self.uglySide.call(
        'ritual_get_24QQmlJSResourceFileMapper23qrcPathToFileSystemPath',
    )
    return QList[QQmlJSResourceFileMapper.Entry]._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSResourceFileMapper::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#isEmpty
    """
    #  bool QQmlJSResourceFileMapper::isEmpty() const
    return self.uglySide.call(
        'ritual_ZNK24QQmlJSResourceFileMapper7isEmptyEv',
    )

  @overload(str)
  def isFile(self, resourcePath: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSResourceFileMapper::isFile(QStringView
    resourcePath) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#isFile

    Parameters
    ----------

    resourcePath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSResourceFileMapper::isFile(QStringView resourcePath) const
    return self.uglySide.call(
        'ritual_ZNK24QQmlJSResourceFileMapper6isFileE11QStringView',
        resourcePath,
    )

  @overload(Filter)
  def filter(self, filter: Filter) -> QList[Entry]:
    """
    Calls Qt's 'QList<Entry> QQmlJSResourceFileMapper::filter(const Filter
    &filter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#filter

    Parameters
    ----------

    filter : Filter
      Passed on as a value: Qt reads the C++
      QQmlJSResourceFileMapper::Filter, which stays Python's own.

    Returns
    -------

    QList[Entry]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Entry> QQmlJSResourceFileMapper::filter(const Filter &filter)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QQmlJSResourceFileMapper6filterERKNS_6FilterE',
        self._valueOf(filter),
    )
    return QList[QQmlJSResourceFileMapper.Entry]._cuteOwning(address)

  @overload(Filter)
  def filePaths(self, filter: Filter) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSResourceFileMapper::filePaths(const Filter
    &filter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#filePaths

    Parameters
    ----------

    filter : Filter
      Passed on as a value: Qt reads the C++
      QQmlJSResourceFileMapper::Filter, which stays Python's own.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSResourceFileMapper::filePaths(const Filter &filter)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QQmlJSResourceFileMapper9filePathsERKNS_6FilterE',
        self._valueOf(filter),
    )
    return QStringList._cuteOwning(address)

  @overload(Filter)
  def resourcePaths(self, filter: Filter) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSResourceFileMapper::resourcePaths(const
    Filter &filter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#resourcePaths

    Parameters
    ----------

    filter : Filter
      Passed on as a value: Qt reads the C++
      QQmlJSResourceFileMapper::Filter, which stays Python's own.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSResourceFileMapper::resourcePaths(const Filter
    #      &filter) const
    address = self.uglySide.call(
        'ritual_ZNK24QQmlJSResourceFileMapper13resourcePathsERKNS_6FilterE',
        self._valueOf(filter),
    )
    return QStringList._cuteOwning(address)

  @overload(Filter)
  def entry(self, filter: Filter) -> Entry:
    """
    Calls Qt's 'Entry QQmlJSResourceFileMapper::entry(const Filter &filter)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#entry

    Parameters
    ----------

    filter : Filter
      Passed on as a value: Qt reads the C++
      QQmlJSResourceFileMapper::Filter, which stays Python's own.

    Returns
    -------

    Entry
      A new cute QQmlJSResourceFileMapper::Entry around the copy Qt gave
      back. Python owns it.
    """
    #  Entry QQmlJSResourceFileMapper::entry(const Filter &filter) const
    address = self.uglySide.call(
        'ritual_ZNK24QQmlJSResourceFileMapper5entryERKNS_6FilterE',
        self._valueOf(filter),
    )
    return QQmlJSResourceFileMapper.Entry._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qrcPathToFileSystemPath.SET
  def _setQrcPathToFileSystemPath(self, value: QList[Entry]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSResourceFileMapper::Entry>
    QQmlJSResourceFileMapper::qrcPathToFileSystemPath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSResourceFileMapper.Entry](value)
    if not isinstance(value, QList[QQmlJSResourceFileMapper.Entry]):
      raise TypeException(
          'qrcPathToFileSystemPath', value, QList[QQmlJSResourceFileMapper.Entry])
    #  writes the data member QList<Entry>
    #      QQmlJSResourceFileMapper::qrcPathToFileSystemPath
    self.uglySide.call(
        'ritual_set_24QQmlJSResourceFileMapper23qrcPathToFileSystemPath',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSResourceFileMapper:
    """
    Gives a new QQmlJSResourceFileMapper made by Qt's copy constructor: a C++
    QQmlJSResourceFileMapper of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlJSResourceFileMapper(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSResourceFileMapper:
    """As '__copy__': C++ copies a QQmlJSResourceFileMapper whole."""
    return QQmlJSResourceFileMapper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringList)
  def __init__(self, resourceFiles: QStringList) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSResourceFileMapper::QQmlJSResourceFileMapper(const QStringList
    &resourceFiles)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html

    Parameters
    ----------

    resourceFiles : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QQmlJSResourceFileMapper::QQmlJSResourceFileMapper(const QStringList
    #      &resourceFiles)
    self._noteCreation(QQmlJSResourceFileMapper, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN24QQmlJSResourceFileMapperC1ERK5QListI7QStringE',
        self._valueOf(resourceFiles),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSResourceFileMapper) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSResourceFileMapper::QQmlJSResourceFileMapper(const
    QQmlJSResourceFileMapper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html

    Parameters
    ----------

    other : QQmlJSResourceFileMapper
      Passed on as a value: Qt reads the C++ QQmlJSResourceFileMapper, which
      stays Python's own.
    """
    #  QQmlJSResourceFileMapper::QQmlJSResourceFileMapper(const
    #      QQmlJSResourceFileMapper &other)
    self._noteCreation(QQmlJSResourceFileMapper, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN24QQmlJSResourceFileMapperC1ERKS_',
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

  @overload(QFile)
  def populateFromQrcFile(self, file: QFile) -> None:
    """
    Calls Qt's 'void QQmlJSResourceFileMapper::populateFromQrcFile(QFile
    &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsresourcefilemapper.html#populateFromQrcFile

    Parameters
    ----------

    file : QFile
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlJSResourceFileMapper::populateFromQrcFile(QFile &file)
    self.uglySide.call(
        'ritual_ZN24QQmlJSResourceFileMapper19populateFromQrcFileER5QFile',
        self._addressOf(file),
    )
