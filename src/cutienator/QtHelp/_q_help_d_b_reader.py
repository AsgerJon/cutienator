"""
QHelpDBReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/6.12.0/QtHelp/private/qhelpdbreader_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QHelpDBReader to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QMultiMap, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QVariant, QVersionNumber


class QHelpDBReader(QObject):
  """
  The cute side of Qt's QHelpDBReader: a plain Python object standing in
  front of one C++ QHelpDBReader.

  It is built on the cute 'QObject', as Qt's QHelpDBReader is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHelpDBReader that has a ritual and that Python can
  call so far, 14 names in all: 'metaObject', 'namespaceName',
  'virtualFolder', 'version', 'indexTable', 'filterAttributeSets',
  'filesData', 'fileData', 'customFilters', 'filterAttributes', 'metaData',
  'versionHeuristic', 'quote', 'qtVersionHeuristic'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QHelpDBReader that Python can read are attributes,
  5 in all: 'm_initDone', 'm_dbName', 'm_uniqueId', 'm_error', 'm_namespace';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHelpDBReader::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QHelpDBReader::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QHelpDBReader::~QHelpDBReader()': the destructor: Python never
    removes a C++ QHelpDBReader.

  What has no ritual
  ------------------

  7 of the 24 functions Qt declares: 5 leans on 'QHelpDBReader; 2 not a gap.

  What to expect
  --------------

  - The C++ QHelpDBReader is created at the first use, not by
    'QHelpDBReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHelpDBReader.
  - Qt tells when it has removed the C++ QHelpDBReader. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QHelpDBReader that has no cute function yet,
    '__init__', 'init', 'initDB', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QHelpDBReader, each a class in here as in
  #  C++.

  class ContentsItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHelpDBReader::ContentsItem: a plain Python object
    standing in front of one C++ QHelpDBReader::ContentsItem.

    C++ hands a QHelpDBReader::ContentsItem around as a copy, so every C++
    QHelpDBReader::ContentsItem behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QHelpDBReader::ContentsItem yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QHelpDBReader::ContentsItem that Python can read are attributes, 2 in
    all: 'data', 'filterAttributes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHelpDBReader::ContentsItem::~ContentsItem()': the destructor:
      Python removes its C++ QHelpDBReader::ContentsItem by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QHelpDBReader::ContentsItem is created at the first use, not by
      'QHelpDBReader::ContentsItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHelpDBReader::ContentsItem back gives a copy the
      ritual made for Python, in a new cute QHelpDBReader::ContentsItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHelpDBReader::ContentsItem'

    #  Qt's '~QHelpDBReader::ContentsItem()'. Naming it makes this a value
    #  class: Python owns every C++ QHelpDBReader::ContentsItem behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QHelpDBReader12ContentsItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHelpDBReader::ContentsItem, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    data = Field()
    filterAttributes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QHelpDBReader::ContentsItem::data'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QHelpDBReader::ContentsItem. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QHelpDBReader::ContentsItem::data
      address = self.uglySide.call(
          'ritual_get_13QHelpDBReader12ContentsItem4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @filterAttributes.GET
    def _getFilterAttributes(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QHelpDBReader::ContentsItem::filterAttributes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QHelpDBReader::ContentsItem. It keeps this object alive while it is
      held.
      """
      #  reads the data member QStringList
      #      QHelpDBReader::ContentsItem::filterAttributes
      address = self.uglySide.call(
          'ritual_get_13QHelpDBReader12ContentsItem16filterAttributes',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QHelpDBReader::ContentsItem::data'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray QHelpDBReader::ContentsItem::data
      self.uglySide.call(
          'ritual_set_13QHelpDBReader12ContentsItem4data',
          self._valueOf(value),
      )

    @filterAttributes.SET
    def _setFilterAttributes(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QHelpDBReader::ContentsItem::filterAttributes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('filterAttributes', value, QStringList)
      #  writes the data member QStringList
      #      QHelpDBReader::ContentsItem::filterAttributes
      self.uglySide.call(
          'ritual_set_13QHelpDBReader12ContentsItem16filterAttributes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ContentsItem:
      """
      Gives a new QHelpDBReader::ContentsItem made by Qt's copy constructor:
      a C++ QHelpDBReader::ContentsItem of its own, which Python owns,
      holding what this one holds.
      """
      return QHelpDBReader.ContentsItem(self)

    def __deepcopy__(self, memo: dict) -> ContentsItem:
      """As '__copy__': C++ copies a QHelpDBReader::ContentsItem whole."""
      return QHelpDBReader.ContentsItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHelpDBReader::ContentsItem::ContentsItem()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-contentsitem.html#ContentsItem
      """
      #  QHelpDBReader::ContentsItem::ContentsItem()
      self._noteCreation(
          QHelpDBReader.ContentsItem, lambda: Rituals.callFrom(
              'QtHelp', 'ritual_ZN13QHelpDBReader12ContentsItemC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QHelpDBReader.ContentsItem) -> None:
      """
      Notes what was given, for Qt's
      'QHelpDBReader::ContentsItem::ContentsItem(const
      QHelpDBReader::ContentsItem &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-contentsitem.html#ContentsItem

      Parameters
      ----------

      other : QHelpDBReader.ContentsItem
        Passed on as a value: Qt reads the C++ QHelpDBReader::ContentsItem,
        which stays Python's own.
      """
      #  QHelpDBReader::ContentsItem::ContentsItem(const
      #      QHelpDBReader::ContentsItem &other)
      self._noteCreation(
          QHelpDBReader.ContentsItem, lambda: Rituals.callFrom(
              'QtHelp', 'ritual_ZN13QHelpDBReader12ContentsItemC1ERKS0_',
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

  #  Qt's 'QList<QHelpDBReader::ContentsItem>': the list of
  #  QHelpDBReader::ContentsItem, which 'QList[ContentsItem]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QHelpDBReader::ContentsItem.
  QList.createSpecialization(
      ContentsItem, 'value',
      make='ritual_list_make_QHelpDBReader__ContentsItem',
      add='ritual_list_add_QHelpDBReader__ContentsItem',
      size='ritual_list_size_QHelpDBReader__ContentsItem',
      at='ritual_list_at_QHelpDBReader__ContentsItem',
      drop='ritual_list_drop_QHelpDBReader__ContentsItem',
  )

  class FileItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHelpDBReader::FileItem: a plain Python object
    standing in front of one C++ QHelpDBReader::FileItem.

    C++ hands a QHelpDBReader::FileItem around as a copy, so every C++
    QHelpDBReader::FileItem behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QHelpDBReader::FileItem yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QHelpDBReader::FileItem that Python can read are attributes, 3 in all:
    'name', 'title', 'filterAttributes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHelpDBReader::FileItem::~FileItem()': the destructor: Python
      removes its C++ QHelpDBReader::FileItem by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QHelpDBReader::FileItem is created at the first use, not by
      'QHelpDBReader::FileItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHelpDBReader::FileItem back gives a copy the
      ritual made for Python, in a new cute QHelpDBReader::FileItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHelpDBReader::FileItem'

    #  Qt's '~QHelpDBReader::FileItem()'. Naming it makes this a value class:
    #  Python owns every C++ QHelpDBReader::FileItem behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QHelpDBReader8FileItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHelpDBReader::FileItem, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    title = Field()
    filterAttributes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QHelpDBReader::FileItem::name'.
      """
      #  reads the data member QString QHelpDBReader::FileItem::name
      return self.uglySide.call('ritual_get_13QHelpDBReader8FileItem4name')

    @title.GET
    def _getTitle(self) -> str:
      """
      Reads Qt's data member 'QString QHelpDBReader::FileItem::title'.
      """
      #  reads the data member QString QHelpDBReader::FileItem::title
      return self.uglySide.call('ritual_get_13QHelpDBReader8FileItem5title')

    @filterAttributes.GET
    def _getFilterAttributes(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QHelpDBReader::FileItem::filterAttributes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QHelpDBReader::FileItem. It keeps this object alive while it is held.
      """
      #  reads the data member QStringList
      #      QHelpDBReader::FileItem::filterAttributes
      address = self.uglySide.call(
          'ritual_get_13QHelpDBReader8FileItem16filterAttributes',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHelpDBReader::FileItem::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QHelpDBReader::FileItem::name
      self.uglySide.call('ritual_set_13QHelpDBReader8FileItem4name', value)

    @title.SET
    def _setTitle(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHelpDBReader::FileItem::title'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('title', value, str)
      #  writes the data member QString QHelpDBReader::FileItem::title
      self.uglySide.call('ritual_set_13QHelpDBReader8FileItem5title', value)

    @filterAttributes.SET
    def _setFilterAttributes(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QHelpDBReader::FileItem::filterAttributes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('filterAttributes', value, QStringList)
      #  writes the data member QStringList
      #      QHelpDBReader::FileItem::filterAttributes
      self.uglySide.call(
          'ritual_set_13QHelpDBReader8FileItem16filterAttributes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FileItem:
      """
      Gives a new QHelpDBReader::FileItem made by Qt's copy constructor: a
      C++ QHelpDBReader::FileItem of its own, which Python owns, holding what
      this one holds.
      """
      return QHelpDBReader.FileItem(self)

    def __deepcopy__(self, memo: dict) -> FileItem:
      """As '__copy__': C++ copies a QHelpDBReader::FileItem whole."""
      return QHelpDBReader.FileItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QHelpDBReader::FileItem::FileItem()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-fileitem.html#FileItem
      """
      #  QHelpDBReader::FileItem::FileItem()
      self._noteCreation(QHelpDBReader.FileItem, lambda: Rituals.callFrom(
          'QtHelp', 'ritual_ZN13QHelpDBReader8FileItemC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QHelpDBReader.FileItem) -> None:
      """
      Notes what was given, for Qt's 'QHelpDBReader::FileItem::FileItem(const
      QHelpDBReader::FileItem &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-fileitem.html#FileItem

      Parameters
      ----------

      other : QHelpDBReader.FileItem
        Passed on as a value: Qt reads the C++ QHelpDBReader::FileItem, which
        stays Python's own.
      """
      #  QHelpDBReader::FileItem::FileItem(const QHelpDBReader::FileItem
      #      &other)
      self._noteCreation(QHelpDBReader.FileItem, lambda: Rituals.callFrom(
          'QtHelp', 'ritual_ZN13QHelpDBReader8FileItemC1ERKS0_',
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

  #  Qt's 'QList<QHelpDBReader::FileItem>': the list of
  #  QHelpDBReader::FileItem, which 'QList[FileItem]' gives. It is made here,
  #  so that there is one as soon as there can be a QHelpDBReader::FileItem.
  QList.createSpecialization(
      FileItem, 'value',
      make='ritual_list_make_QHelpDBReader__FileItem',
      add='ritual_list_add_QHelpDBReader__FileItem',
      size='ritual_list_size_QHelpDBReader__FileItem',
      at='ritual_list_at_QHelpDBReader__FileItem',
      drop='ritual_list_drop_QHelpDBReader__FileItem',
  )

  class IndexItem(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHelpDBReader::IndexItem: a plain Python object
    standing in front of one C++ QHelpDBReader::IndexItem.

    C++ hands a QHelpDBReader::IndexItem around as a copy, so every C++
    QHelpDBReader::IndexItem behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QHelpDBReader::IndexItem yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QHelpDBReader::IndexItem that Python can read are attributes, 5 in all:
    'name', 'identifier', 'fileId', 'anchor', 'filterAttributes'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHelpDBReader::IndexItem::~IndexItem()': the destructor: Python
      removes its C++ QHelpDBReader::IndexItem by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QHelpDBReader::IndexItem is created at the first use, not by
      'QHelpDBReader::IndexItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHelpDBReader::IndexItem back gives a copy the
      ritual made for Python, in a new cute QHelpDBReader::IndexItem.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHelpDBReader::IndexItem'

    #  Qt's '~QHelpDBReader::IndexItem()'. Naming it makes this a value
    #  class: Python owns every C++ QHelpDBReader::IndexItem behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QHelpDBReader9IndexItemD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHelpDBReader::IndexItem, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    identifier = Field()
    fileId = Field()
    anchor = Field()
    filterAttributes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QHelpDBReader::IndexItem::name'.
      """
      #  reads the data member QString QHelpDBReader::IndexItem::name
      return self.uglySide.call('ritual_get_13QHelpDBReader9IndexItem4name')

    @identifier.GET
    def _getIdentifier(self) -> str:
      """
      Reads Qt's data member 'QString QHelpDBReader::IndexItem::identifier'.
      """
      #  reads the data member QString QHelpDBReader::IndexItem::identifier
      return self.uglySide.call(
          'ritual_get_13QHelpDBReader9IndexItem10identifier',
      )

    @fileId.GET
    def _getFileId(self) -> int:
      """
      Reads Qt's data member 'int QHelpDBReader::IndexItem::fileId'.
      """
      #  reads the data member int QHelpDBReader::IndexItem::fileId
      return self.uglySide.call(
          'ritual_get_13QHelpDBReader9IndexItem6fileId',
      )

    @anchor.GET
    def _getAnchor(self) -> str:
      """
      Reads Qt's data member 'QString QHelpDBReader::IndexItem::anchor'.
      """
      #  reads the data member QString QHelpDBReader::IndexItem::anchor
      return self.uglySide.call(
          'ritual_get_13QHelpDBReader9IndexItem6anchor',
      )

    @filterAttributes.GET
    def _getFilterAttributes(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QHelpDBReader::IndexItem::filterAttributes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QHelpDBReader::IndexItem. It keeps this object alive while it is held.
      """
      #  reads the data member QStringList
      #      QHelpDBReader::IndexItem::filterAttributes
      address = self.uglySide.call(
          'ritual_get_13QHelpDBReader9IndexItem16filterAttributes',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHelpDBReader::IndexItem::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QHelpDBReader::IndexItem::name
      self.uglySide.call('ritual_set_13QHelpDBReader9IndexItem4name', value)

    @identifier.SET
    def _setIdentifier(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHelpDBReader::IndexItem::identifier'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('identifier', value, str)
      #  writes the data member QString QHelpDBReader::IndexItem::identifier
      self.uglySide.call(
          'ritual_set_13QHelpDBReader9IndexItem10identifier', value,
      )

    @fileId.SET
    def _setFileId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QHelpDBReader::IndexItem::fileId'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fileId', value, int)
      #  writes the data member int QHelpDBReader::IndexItem::fileId
      self.uglySide.call(
          'ritual_set_13QHelpDBReader9IndexItem6fileId', value,
      )

    @anchor.SET
    def _setAnchor(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHelpDBReader::IndexItem::anchor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('anchor', value, str)
      #  writes the data member QString QHelpDBReader::IndexItem::anchor
      self.uglySide.call(
          'ritual_set_13QHelpDBReader9IndexItem6anchor', value,
      )

    @filterAttributes.SET
    def _setFilterAttributes(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QHelpDBReader::IndexItem::filterAttributes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('filterAttributes', value, QStringList)
      #  writes the data member QStringList
      #      QHelpDBReader::IndexItem::filterAttributes
      self.uglySide.call(
          'ritual_set_13QHelpDBReader9IndexItem16filterAttributes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IndexItem:
      """
      Gives a new QHelpDBReader::IndexItem made by Qt's copy constructor: a
      C++ QHelpDBReader::IndexItem of its own, which Python owns, holding
      what this one holds.
      """
      return QHelpDBReader.IndexItem(self)

    def __deepcopy__(self, memo: dict) -> IndexItem:
      """As '__copy__': C++ copies a QHelpDBReader::IndexItem whole."""
      return QHelpDBReader.IndexItem(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QHelpDBReader::IndexItem::IndexItem()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-indexitem.html#IndexItem
      """
      #  QHelpDBReader::IndexItem::IndexItem()
      self._noteCreation(QHelpDBReader.IndexItem, lambda: Rituals.callFrom(
          'QtHelp', 'ritual_ZN13QHelpDBReader9IndexItemC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QHelpDBReader.IndexItem) -> None:
      """
      Notes what was given, for Qt's
      'QHelpDBReader::IndexItem::IndexItem(const QHelpDBReader::IndexItem
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-indexitem.html#IndexItem

      Parameters
      ----------

      other : QHelpDBReader.IndexItem
        Passed on as a value: Qt reads the C++ QHelpDBReader::IndexItem,
        which stays Python's own.
      """
      #  QHelpDBReader::IndexItem::IndexItem(const QHelpDBReader::IndexItem
      #      &other)
      self._noteCreation(QHelpDBReader.IndexItem, lambda: Rituals.callFrom(
          'QtHelp', 'ritual_ZN13QHelpDBReader9IndexItemC1ERKS0_',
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

  #  Qt's 'QList<QHelpDBReader::IndexItem>': the list of
  #  QHelpDBReader::IndexItem, which 'QList[IndexItem]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QHelpDBReader::IndexItem.
  QList.createSpecialization(
      IndexItem, 'value',
      make='ritual_list_make_QHelpDBReader__IndexItem',
      add='ritual_list_add_QHelpDBReader__IndexItem',
      size='ritual_list_size_QHelpDBReader__IndexItem',
      at='ritual_list_at_QHelpDBReader__IndexItem',
      drop='ritual_list_drop_QHelpDBReader__IndexItem',
  )

  class IndexTable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHelpDBReader::IndexTable: a plain Python object
    standing in front of one C++ QHelpDBReader::IndexTable.

    C++ hands a QHelpDBReader::IndexTable around as a copy, so every C++
    QHelpDBReader::IndexTable behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QHelpDBReader::IndexTable yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QHelpDBReader::IndexTable that Python can read are attributes, 1 in all:
    'usedFilterAttributes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHelpDBReader::IndexTable::~IndexTable()': the destructor: Python
      removes its C++ QHelpDBReader::IndexTable by it, and has no other use
      for it.
    - Qt's 'reads the data member QList<IndexItem>
      QHelpDBReader::IndexTable::indexItems': a list of
      'QHelpDBReader::IndexItem': names 'QHelpDBReader::IndexItem', which
      stands beside this class inside 'QHelpDBReader' and cannot be named
      from here.
    - Qt's 'reads the data member QList<FileItem>
      QHelpDBReader::IndexTable::fileItems': a list of
      'QHelpDBReader::FileItem': names 'QHelpDBReader::FileItem', which
      stands beside this class inside 'QHelpDBReader' and cannot be named
      from here.
    - Qt's 'reads the data member QList<ContentsItem>
      QHelpDBReader::IndexTable::contentsItems': a list of
      'QHelpDBReader::ContentsItem': names 'QHelpDBReader::ContentsItem',
      which stands beside this class inside 'QHelpDBReader' and cannot be
      named from here.

    What to expect
    --------------

    - The C++ QHelpDBReader::IndexTable is created at the first use, not by
      'QHelpDBReader::IndexTable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHelpDBReader::IndexTable back gives a copy the
      ritual made for Python, in a new cute QHelpDBReader::IndexTable.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHelpDBReader::IndexTable'

    #  Qt's '~QHelpDBReader::IndexTable()'. Naming it makes this a value
    #  class: Python owns every C++ QHelpDBReader::IndexTable behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QHelpDBReader10IndexTableD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHelpDBReader::IndexTable, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    usedFilterAttributes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @usedFilterAttributes.GET
    def _getUsedFilterAttributes(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QHelpDBReader::IndexTable::usedFilterAttributes' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QHelpDBReader::IndexTable. It keeps this object alive
      while it is held.
      """
      #  reads the data member QStringList
      #      QHelpDBReader::IndexTable::usedFilterAttributes
      address = self.uglySide.call(
          'ritual_get_13QHelpDBReader10IndexTable20usedFilterAttributes',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @usedFilterAttributes.SET
    def _setUsedFilterAttributes(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QHelpDBReader::IndexTable::usedFilterAttributes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('usedFilterAttributes', value, QStringList)
      #  writes the data member QStringList
      #      QHelpDBReader::IndexTable::usedFilterAttributes
      self.uglySide.call(
          'ritual_set_13QHelpDBReader10IndexTable20usedFilterAttributes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IndexTable:
      """
      Gives a new QHelpDBReader::IndexTable made by Qt's copy constructor: a
      C++ QHelpDBReader::IndexTable of its own, which Python owns, holding
      what this one holds.
      """
      return QHelpDBReader.IndexTable(self)

    def __deepcopy__(self, memo: dict) -> IndexTable:
      """As '__copy__': C++ copies a QHelpDBReader::IndexTable whole."""
      return QHelpDBReader.IndexTable(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHelpDBReader::IndexTable::IndexTable()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-indextable.html#IndexTable
      """
      #  QHelpDBReader::IndexTable::IndexTable()
      self._noteCreation(QHelpDBReader.IndexTable, lambda: Rituals.callFrom(
          'QtHelp', 'ritual_ZN13QHelpDBReader10IndexTableC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QHelpDBReader.IndexTable) -> None:
      """
      Notes what was given, for Qt's
      'QHelpDBReader::IndexTable::IndexTable(const QHelpDBReader::IndexTable
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhelpdbreader-indextable.html#IndexTable

      Parameters
      ----------

      other : QHelpDBReader.IndexTable
        Passed on as a value: Qt reads the C++ QHelpDBReader::IndexTable,
        which stays Python's own.
      """
      #  QHelpDBReader::IndexTable::IndexTable(const
      #      QHelpDBReader::IndexTable &other)
      self._noteCreation(QHelpDBReader.IndexTable, lambda: Rituals.callFrom(
          'QtHelp', 'ritual_ZN13QHelpDBReader10IndexTableC1ERKS0_',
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
  @overload(str)
  def versionHeuristic(namespaceName: str) -> QVersionNumber:
    """
    Calls Qt's 'QVersionNumber QHelpDBReader::versionHeuristic(const QString
    &namespaceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpdbreader.html#versionHeuristic

    Parameters
    ----------

    namespaceName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """
    #  QVersionNumber QHelpDBReader::versionHeuristic(const QString
    #      &namespaceName)
    address = Rituals.callFrom(
        'QtHelp', 'ritual_ZN13QHelpDBReader16versionHeuristicERK7QString',
        namespaceName,
    )
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHelpDBReader'

  #  A C++ QHelpDBReader Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHelpDBReader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHelpDBReader, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_initDone = Field()
  m_dbName = Field()
  m_uniqueId = Field()
  m_error = Field()
  m_namespace = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initDone.GET
  def _getM_initDone(self) -> bool:
    """
    Reads Qt's data member 'bool QHelpDBReader::m_initDone'.
    """
    #  reads the data member bool QHelpDBReader::m_initDone
    return self.uglySide.call('ritual_get_13QHelpDBReader10m_initDone')

  @m_dbName.GET
  def _getM_dbName(self) -> str:
    """
    Reads Qt's data member 'QString QHelpDBReader::m_dbName'.
    """
    #  reads the data member QString QHelpDBReader::m_dbName
    return self.uglySide.call('ritual_get_13QHelpDBReader8m_dbName')

  @m_uniqueId.GET
  def _getM_uniqueId(self) -> str:
    """
    Reads Qt's data member 'QString QHelpDBReader::m_uniqueId'.
    """
    #  reads the data member QString QHelpDBReader::m_uniqueId
    return self.uglySide.call('ritual_get_13QHelpDBReader10m_uniqueId')

  @m_error.GET
  def _getM_error(self) -> str:
    """
    Reads Qt's data member 'QString QHelpDBReader::m_error'.
    """
    #  reads the data member QString QHelpDBReader::m_error
    return self.uglySide.call('ritual_get_13QHelpDBReader7m_error')

  @m_namespace.GET
  def _getM_namespace(self) -> str:
    """
    Reads Qt's data member 'QString QHelpDBReader::m_namespace'.
    """
    #  reads the data member QString QHelpDBReader::m_namespace
    return self.uglySide.call('ritual_get_13QHelpDBReader11m_namespace')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QHelpDBReader::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHelpDBReader::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QHelpDBReader10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def namespaceName(self) -> str:
    """
    Calls Qt's 'QString QHelpDBReader::namespaceName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#namespaceName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpDBReader::namespaceName() const
    return self.uglySide.call('ritual_ZNK13QHelpDBReader13namespaceNameEv')

  def virtualFolder(self) -> str:
    """
    Calls Qt's 'QString QHelpDBReader::virtualFolder() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#virtualFolder

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpDBReader::virtualFolder() const
    return self.uglySide.call('ritual_ZNK13QHelpDBReader13virtualFolderEv')

  def version(self) -> str:
    """
    Calls Qt's 'QString QHelpDBReader::version() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#version

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpDBReader::version() const
    return self.uglySide.call('ritual_ZNK13QHelpDBReader7versionEv')

  def indexTable(self) -> IndexTable:
    """
    Calls Qt's 'IndexTable QHelpDBReader::indexTable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#indexTable

    Returns
    -------

    IndexTable
      A new cute QHelpDBReader::IndexTable around the copy Qt gave back.
      Python owns it.
    """
    #  IndexTable QHelpDBReader::indexTable() const
    address = self.uglySide.call('ritual_ZNK13QHelpDBReader10indexTableEv')
    return QHelpDBReader.IndexTable._cuteOwning(address)

  def filterAttributeSets(self) -> QList[QStringList]:
    """
    Calls Qt's 'QList<QStringList> QHelpDBReader::filterAttributeSets()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpdbreader.html#filterAttributeSets

    Returns
    -------

    QList[QStringList]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QStringList> QHelpDBReader::filterAttributeSets() const
    address = self.uglySide.call(
        'ritual_ZNK13QHelpDBReader19filterAttributeSetsEv',
    )
    return QList[QStringList]._cuteOwning(address)

  @overload(QStringList)
  @overload(QStringList, str)
  def filesData(
      self,
      filterAttributes: QStringList,
      extensionFilter: str = '',
  ) -> QMultiMap[str, QByteArray]:
    """
    Calls Qt's 'QMultiMap<QString, QByteArray> QHelpDBReader::filesData(const
    QStringList &filterAttributes, const QString &extensionFilter) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#filesData

    Parameters
    ----------

    filterAttributes : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    extensionFilter : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QMultiMap[str, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMultiMap<QString, QByteArray> QHelpDBReader::filesData(const
    #      QStringList &filterAttributes, const QString &extensionFilter)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13QHelpDBReader9filesDataERK5QListI7QStringERKS1_',
        self._valueOf(filterAttributes), extensionFilter,
    )
    from ..QtCore import QByteArray
    return QMultiMap[str, QByteArray]._cuteOwning(address)

  @overload(str, str)
  def fileData(self, virtualFolder: str, filePath: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QHelpDBReader::fileData(const QString
    &virtualFolder, const QString &filePath) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#fileData

    Parameters
    ----------

    virtualFolder : str
      Passed on as it is: a QString is made of it for the call.

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QHelpDBReader::fileData(const QString &virtualFolder, const
    #      QString &filePath) const
    address = self.uglySide.call(
        'ritual_ZNK13QHelpDBReader8fileDataERK7QStringS2_',
        virtualFolder, filePath,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def customFilters(self) -> QStringList:
    """
    Calls Qt's 'QStringList QHelpDBReader::customFilters() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#customFilters

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QHelpDBReader::customFilters() const
    address = self.uglySide.call(
        'ritual_ZNK13QHelpDBReader13customFiltersEv',
    )
    return QStringList._cuteOwning(address)

  @overload()
  @overload(str)
  def filterAttributes(self, filterName: str = '') -> QStringList:
    """
    Calls Qt's 'QStringList QHelpDBReader::filterAttributes(const QString
    &filterName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpdbreader.html#filterAttributes

    Parameters
    ----------

    filterName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QHelpDBReader::filterAttributes(const QString &filterName)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13QHelpDBReader16filterAttributesERK7QString', filterName,
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def metaData(self, name: str) -> QVariant:
    """
    Calls Qt's 'QVariant QHelpDBReader::metaData(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#metaData

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QHelpDBReader::metaData(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK13QHelpDBReader8metaDataERK7QString', name,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(str)
  def quote(self, string: str) -> str:
    """
    Calls Qt's 'QString QHelpDBReader::quote(const QString &string) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpdbreader.html#quote

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpDBReader::quote(const QString &string) const
    return self.uglySide.call(
        'ritual_ZNK13QHelpDBReader5quoteERK7QString', string,
    )

  def qtVersionHeuristic(self) -> str:
    """
    Calls Qt's 'QString QHelpDBReader::qtVersionHeuristic() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpdbreader.html#qtVersionHeuristic

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpDBReader::qtVersionHeuristic() const
    return self.uglySide.call(
        'ritual_ZNK13QHelpDBReader18qtVersionHeuristicEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initDone.SET
  def _setM_initDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHelpDBReader::m_initDone'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initDone', value, bool)
    #  writes the data member bool QHelpDBReader::m_initDone
    self.uglySide.call('ritual_set_13QHelpDBReader10m_initDone', value)

  @m_dbName.SET
  def _setM_dbName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHelpDBReader::m_dbName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_dbName', value, str)
    #  writes the data member QString QHelpDBReader::m_dbName
    self.uglySide.call('ritual_set_13QHelpDBReader8m_dbName', value)

  @m_uniqueId.SET
  def _setM_uniqueId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHelpDBReader::m_uniqueId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_uniqueId', value, str)
    #  writes the data member QString QHelpDBReader::m_uniqueId
    self.uglySide.call('ritual_set_13QHelpDBReader10m_uniqueId', value)

  @m_error.SET
  def _setM_error(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHelpDBReader::m_error'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_error', value, str)
    #  writes the data member QString QHelpDBReader::m_error
    self.uglySide.call('ritual_set_13QHelpDBReader7m_error', value)

  @m_namespace.SET
  def _setM_namespace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHelpDBReader::m_namespace'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_namespace', value, str)
    #  writes the data member QString QHelpDBReader::m_namespace
    self.uglySide.call('ritual_set_13QHelpDBReader11m_namespace', value)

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
    - Qt's 'QHelpDBReader::QHelpDBReader(const QString &dbName)': leans on
      'QHelpDBReader::qt_metacall(QMetaObject::Call, int, void**)', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    - Qt's 'QHelpDBReader::QHelpDBReader(const QString &dbName, const QString
      &uniqueId, QObject *parent)': leans on
      'QHelpDBReader::qt_metacall(QMetaObject::Call, int, void**)', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
    """
    raise NotImplementedError(
        "'QHelpDBReader.__init__' has no cute function yet. Qt's "
        "'QHelpDBReader::QHelpDBReader(const QString &dbName)': leans on "
        "'QHelpDBReader::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'QHelpDBReader::QHelpDBReader(const QString &dbName, const QString "
        "&uniqueId, QObject *parent)': leans on "
        "'QHelpDBReader::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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
  def init(*__, **_) -> Never:
    """
    Qt's 'bool QHelpDBReader::init()': leans on
    'QHelpDBReader::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHelpDBReader.init' has no cute function yet. Qt's 'bool "
        "QHelpDBReader::init()': leans on "
        "'QHelpDBReader::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def initDB(*__, **_) -> Never:
    """
    Qt's 'bool QHelpDBReader::initDB()': leans on
    'QHelpDBReader::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHelpDBReader.initDB' has no cute function yet. Qt's 'bool "
        "QHelpDBReader::initDB()': leans on "
        "'QHelpDBReader::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
