"""
QQmlTypePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlTypePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QQmlPropertyCache, QQmlProxyMetaObject, QQmlType, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QUrl
  from . import QQmlTypeLoader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']
  QQmlTypeLoader = WAIT['QQmlTypeLoader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTypePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypePrivate: a plain Python object standing in
  front of one C++ QQmlTypePrivate.

  What exists
  -----------

  Every function of Qt's QQmlTypePrivate that has a ritual and that Python
  can call so far, 15 names in all: 'init', 'sourceUrl',
  'attachedPropertiesBase', 'isComposite', 'isValueType',
  'resolveCompositeBaseType', 'compositePropertyCache', 'setName',
  'metaObject', 'metaObjectForValueType', 'visibleQmlTypeByName',
  'initEnums', 'insertEnums', 'insertEnumsFromPropertyCache',
  'createEnumConflictReport'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlTypePrivate that Python can read
  are attributes, 10 in all: 'index', 'module', 'name', 'elementName',
  'typeId', 'listId', 'regType', 'version', 'revision', 'baseMetaObject'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlType QQmlTypePrivate::visibleQmlTypeByName(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit, const QString
    &elementName, QQmlTypeLoader *typeLoader)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'QQmlTypePrivate::~QQmlTypePrivate()': the destructor: Python never
    removes a C++ QQmlTypePrivate.
  - Qt's 'void QQmlTypePrivate::createListOfPossibleConflictingItems(const
    QMetaObject *metaObject, QList<EnumInfo> &enumInfoList, QStringList path)
    const': names a list of 'QQmlTypePrivate::EnumInfo', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.

  What has no ritual
  ------------------

  11 of the 30 functions Qt declares: 7 a template; 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlTypePrivate is created at the first use, not by
    'QQmlTypePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTypePrivate.
  - Each name of Qt's QQmlTypePrivate that has no cute function yet,
    'createListOfPossibleConflictingItems', 'doGetEnumOp', 'enumIndex',
    'enumKey', 'enumKeys', 'enumValue', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlTypePrivate, each a class in here as in
  #  C++.

  class EnumInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypePrivate::EnumInfo: a plain Python object
    standing in front of one C++ QQmlTypePrivate::EnumInfo.

    C++ hands a QQmlTypePrivate::EnumInfo around as a copy, so every C++
    QQmlTypePrivate::EnumInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlTypePrivate::EnumInfo yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypePrivate::EnumInfo that Python can read are attributes, 6 in all:
    'path', 'metaObjectName', 'enumName', 'enumKey', 'metaEnumScope',
    'scoped'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypePrivate::EnumInfo::~EnumInfo()': the destructor: Python
      removes its C++ QQmlTypePrivate::EnumInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlTypePrivate::EnumInfo is created at the first use, not by
      'QQmlTypePrivate::EnumInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypePrivate::EnumInfo back gives a copy the
      ritual made for Python, in a new cute QQmlTypePrivate::EnumInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypePrivate::EnumInfo'

    #  Qt's '~QQmlTypePrivate::EnumInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlTypePrivate::EnumInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QQmlTypePrivate8EnumInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypePrivate::EnumInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    path = Field()
    metaObjectName = Field()
    enumName = Field()
    enumKey = Field()
    metaEnumScope = Field()
    scoped = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.GET
    def _getPath(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList QQmlTypePrivate::EnumInfo::path' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQmlTypePrivate::EnumInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QStringList QQmlTypePrivate::EnumInfo::path
      address = self.uglySide.call(
          'ritual_get_15QQmlTypePrivate8EnumInfo4path',
      )
      return QStringList._cuteInside(address, self)

    @metaObjectName.GET
    def _getMetaObjectName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlTypePrivate::EnumInfo::metaObjectName'.
      """
      #  reads the data member QString
      #      QQmlTypePrivate::EnumInfo::metaObjectName
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate8EnumInfo14metaObjectName',
      )

    @enumName.GET
    def _getEnumName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlTypePrivate::EnumInfo::enumName'.
      """
      #  reads the data member QString QQmlTypePrivate::EnumInfo::enumName
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate8EnumInfo8enumName',
      )

    @enumKey.GET
    def _getEnumKey(self) -> str:
      """
      Reads Qt's data member 'QString QQmlTypePrivate::EnumInfo::enumKey'.
      """
      #  reads the data member QString QQmlTypePrivate::EnumInfo::enumKey
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate8EnumInfo7enumKey',
      )

    @metaEnumScope.GET
    def _getMetaEnumScope(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlTypePrivate::EnumInfo::metaEnumScope'.
      """
      #  reads the data member QString
      #      QQmlTypePrivate::EnumInfo::metaEnumScope
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate8EnumInfo13metaEnumScope',
      )

    @scoped.GET
    def _getScoped(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlTypePrivate::EnumInfo::scoped'.
      """
      #  reads the data member bool QQmlTypePrivate::EnumInfo::scoped
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate8EnumInfo6scoped',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @path.SET
    def _setPath(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList QQmlTypePrivate::EnumInfo::path'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('path', value, QStringList)
      #  writes the data member QStringList QQmlTypePrivate::EnumInfo::path
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate8EnumInfo4path', self._valueOf(value),
      )

    @metaObjectName.SET
    def _setMetaObjectName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlTypePrivate::EnumInfo::metaObjectName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('metaObjectName', value, str)
      #  writes the data member QString
      #      QQmlTypePrivate::EnumInfo::metaObjectName
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate8EnumInfo14metaObjectName', value,
      )

    @enumName.SET
    def _setEnumName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlTypePrivate::EnumInfo::enumName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('enumName', value, str)
      #  writes the data member QString QQmlTypePrivate::EnumInfo::enumName
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate8EnumInfo8enumName', value,
      )

    @enumKey.SET
    def _setEnumKey(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlTypePrivate::EnumInfo::enumKey'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('enumKey', value, str)
      #  writes the data member QString QQmlTypePrivate::EnumInfo::enumKey
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate8EnumInfo7enumKey', value,
      )

    @metaEnumScope.SET
    def _setMetaEnumScope(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlTypePrivate::EnumInfo::metaEnumScope'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('metaEnumScope', value, str)
      #  writes the data member QString
      #      QQmlTypePrivate::EnumInfo::metaEnumScope
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate8EnumInfo13metaEnumScope', value,
      )

    @scoped.SET
    def _setScoped(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlTypePrivate::EnumInfo::scoped'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('scoped', value, bool)
      #  writes the data member bool QQmlTypePrivate::EnumInfo::scoped
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate8EnumInfo6scoped', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> EnumInfo:
      """
      Gives a new QQmlTypePrivate::EnumInfo made by Qt's copy constructor: a
      C++ QQmlTypePrivate::EnumInfo of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlTypePrivate.EnumInfo(self)

    def __deepcopy__(self, memo: dict) -> EnumInfo:
      """As '__copy__': C++ copies a QQmlTypePrivate::EnumInfo whole."""
      return QQmlTypePrivate.EnumInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlTypePrivate::EnumInfo::EnumInfo()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-enuminfo.html#EnumInfo
      """
      #  QQmlTypePrivate::EnumInfo::EnumInfo()
      self._noteCreation(QQmlTypePrivate.EnumInfo, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN15QQmlTypePrivate8EnumInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlTypePrivate.EnumInfo) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::EnumInfo::EnumInfo(const QQmlTypePrivate::EnumInfo
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-enuminfo.html#EnumInfo

      Parameters
      ----------

      other : QQmlTypePrivate.EnumInfo
        Passed on as a value: Qt reads the C++ QQmlTypePrivate::EnumInfo,
        which stays Python's own.
      """
      #  QQmlTypePrivate::EnumInfo::EnumInfo(const QQmlTypePrivate::EnumInfo
      #      &other)
      self._noteCreation(QQmlTypePrivate.EnumInfo, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN15QQmlTypePrivate8EnumInfoC1ERKS0_',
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

  class Enums(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypePrivate::Enums: a plain Python object
    standing in front of one C++ QQmlTypePrivate::Enums.

    C++ hands a QQmlTypePrivate::Enums around as a copy, so every C++
    QQmlTypePrivate::Enums behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlTypePrivate::Enums yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypePrivate::Enums::~Enums()': the destructor: Python removes
      its C++ QQmlTypePrivate::Enums by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlTypePrivate::Enums is created at the first use, not by
      'QQmlTypePrivate::Enums(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypePrivate::Enums back gives a copy the ritual
      made for Python, in a new cute QQmlTypePrivate::Enums.
    """

    #  The enums Qt writes inside QQmlTypePrivate::Enums, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Scoping(CuteNum):
      """
      The enum 'QQmlTypePrivate::Enums::Scoping' of Qt, with the 2 names Qt
      gives in it.
      """

      Scoped = Kee[int](0)
      Unscoped = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypePrivate::Enums'

    #  Qt's '~QQmlTypePrivate::Enums()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlTypePrivate::Enums behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QQmlTypePrivate5EnumsD1Ev'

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

    def __copy__(self) -> Enums:
      """
      Gives a new QQmlTypePrivate::Enums made by Qt's copy constructor: a C++
      QQmlTypePrivate::Enums of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlTypePrivate.Enums(self)

    def __deepcopy__(self, memo: dict) -> Enums:
      """As '__copy__': C++ copies a QQmlTypePrivate::Enums whole."""
      return QQmlTypePrivate.Enums(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlTypePrivate::Enums::Enums()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate-enums.html#Enums
      """
      #  QQmlTypePrivate::Enums::Enums()
      self._noteCreation(QQmlTypePrivate.Enums, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN15QQmlTypePrivate5EnumsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlTypePrivate.Enums) -> None:
      """
      Notes what was given, for Qt's 'QQmlTypePrivate::Enums::Enums(const
      QQmlTypePrivate::Enums &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate-enums.html#Enums

      Parameters
      ----------

      other : QQmlTypePrivate.Enums
        Passed on as a value: Qt reads the C++ QQmlTypePrivate::Enums, which
        stays Python's own.
      """
      #  QQmlTypePrivate::Enums::Enums(const QQmlTypePrivate::Enums &other)
      self._noteCreation(QQmlTypePrivate.Enums, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN15QQmlTypePrivate5EnumsC1ERKS0_',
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

  class ProxyMetaObjects(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypePrivate::ProxyMetaObjects: a plain Python
    object standing in front of one C++ QQmlTypePrivate::ProxyMetaObjects.

    C++ hands a QQmlTypePrivate::ProxyMetaObjects around as a copy, so every
    C++ QQmlTypePrivate::ProxyMetaObjects behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlTypePrivate::ProxyMetaObjects yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypePrivate::ProxyMetaObjects that Python can read are attributes, 2
    in all: 'data', 'containsRevisionedAttributes'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypePrivate::ProxyMetaObjects::~ProxyMetaObjects()': the
      destructor: Python removes its C++ QQmlTypePrivate::ProxyMetaObjects by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlTypePrivate::ProxyMetaObjects is created at the first use,
      not by 'QQmlTypePrivate::ProxyMetaObjects(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypePrivate::ProxyMetaObjects back gives a copy
      the ritual made for Python, in a new cute
      QQmlTypePrivate::ProxyMetaObjects.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypePrivate::ProxyMetaObjects'

    #  Qt's '~QQmlTypePrivate::ProxyMetaObjects()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlTypePrivate::ProxyMetaObjects
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QQmlTypePrivate16ProxyMetaObjectsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypePrivate::ProxyMetaObjects, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    data = Field()
    containsRevisionedAttributes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.GET
    def _getData(self) -> QList[QQmlProxyMetaObject.ProxyData]:
      """
      Reads Qt's data member 'QList<QQmlProxyMetaObject::ProxyData>
      QQmlTypePrivate::ProxyMetaObjects::data' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlTypePrivate::ProxyMetaObjects. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QQmlProxyMetaObject::ProxyData>
      #      QQmlTypePrivate::ProxyMetaObjects::data
      address = self.uglySide.call(
          'ritual_get_15QQmlTypePrivate16ProxyMetaObjects4data',
      )
      return QList[QQmlProxyMetaObject.ProxyData]._cuteInside(address, self)

    @containsRevisionedAttributes.GET
    def _getContainsRevisionedAttributes(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypePrivate::ProxyMetaObjects::containsRevisionedAttributes'.
      """
      #  reads the data member bool
      #      QQmlTypePrivate::ProxyMetaObjects::containsRevisionedAttributes
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate16ProxyMetaObjects28containsRevision'
          'edAttributes',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @data.SET
    def _setData(self, value: QList[QQmlProxyMetaObject.ProxyData]) -> None:
      """
      Writes Qt's data member 'QList<QQmlProxyMetaObject::ProxyData>
      QQmlTypePrivate::ProxyMetaObjects::data'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QQmlProxyMetaObject.ProxyData](value)
      if not isinstance(value, QList[QQmlProxyMetaObject.ProxyData]):
        raise TypeException(
            'data', value, QList[QQmlProxyMetaObject.ProxyData])
      #  writes the data member QList<QQmlProxyMetaObject::ProxyData>
      #      QQmlTypePrivate::ProxyMetaObjects::data
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate16ProxyMetaObjects4data',
          self._valueOf(value),
      )

    @containsRevisionedAttributes.SET
    def _setContainsRevisionedAttributes(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypePrivate::ProxyMetaObjects::containsRevisionedAttributes'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('containsRevisionedAttributes', value, bool)
      #  writes the data member bool
      #      QQmlTypePrivate::ProxyMetaObjects::containsRevisionedAttributes
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate16ProxyMetaObjects28containsRevision'
          'edAttributes',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ProxyMetaObjects:
      """
      Gives a new QQmlTypePrivate::ProxyMetaObjects made by Qt's copy
      constructor: a C++ QQmlTypePrivate::ProxyMetaObjects of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlTypePrivate.ProxyMetaObjects(self)

    def __deepcopy__(self, memo: dict) -> ProxyMetaObjects:
      """As '__copy__': C++ copies a QQmlTypePrivate::ProxyMetaObjects whole."""
      return QQmlTypePrivate.ProxyMetaObjects(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::ProxyMetaObjects::ProxyMetaObjects()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-proxymetaobjects.html
      """
      #  QQmlTypePrivate::ProxyMetaObjects::ProxyMetaObjects()
      self._noteCreation(
          QQmlTypePrivate.ProxyMetaObjects, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN15QQmlTypePrivate16ProxyMetaObjectsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTypePrivate.ProxyMetaObjects) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::ProxyMetaObjects::ProxyMetaObjects(const
      QQmlTypePrivate::ProxyMetaObjects &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-proxymetaobjects.html

      Parameters
      ----------

      other : QQmlTypePrivate.ProxyMetaObjects
        Passed on as a value: Qt reads the C++
        QQmlTypePrivate::ProxyMetaObjects, which stays Python's own.
      """
      #  QQmlTypePrivate::ProxyMetaObjects::ProxyMetaObjects(const
      #      QQmlTypePrivate::ProxyMetaObjects &other)
      self._noteCreation(
          QQmlTypePrivate.ProxyMetaObjects, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN15QQmlTypePrivate16ProxyMetaObjectsC1ERKS0_',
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

  class QQmlCppTypeData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypePrivate::QQmlCppTypeData: a plain Python
    object standing in front of one C++ QQmlTypePrivate::QQmlCppTypeData.

    C++ hands a QQmlTypePrivate::QQmlCppTypeData around as a copy, so every
    C++ QQmlTypePrivate::QQmlCppTypeData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlTypePrivate::QQmlCppTypeData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypePrivate::QQmlCppTypeData that Python can read are attributes, 18
    in all: 'allocationSize', 'newFunc', 'userdata', 'noCreationReason',
    'createValueTypeFunc', 'parserStatusCast', 'extFunc', 'extMetaObject',
    'customParser', 'attachedPropertiesFunc', 'attachedPropertiesType',
    'propertyValueSourceCast', 'propertyValueInterceptorCast',
    'finalizerCast', 'registerEnumClassesUnscoped',
    'registerEnumsFromRelatedTypes', 'constructValueType',
    'populateValueType'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypePrivate::QQmlCppTypeData::~QQmlCppTypeData()': the
      destructor: Python removes its C++ QQmlTypePrivate::QQmlCppTypeData by
      it, and has no other use for it.
    - Qt's 'writes the data member void (*)(void *, void *)
      QQmlTypePrivate::QQmlCppTypeData::newFunc': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member void *
      QQmlTypePrivate::QQmlCppTypeData::userdata': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member QVariant (*)(const QJSValue &)
      QQmlTypePrivate::QQmlCppTypeData::createValueTypeFunc': a data member
      of a type Python has no way to hand over yet.
    - Qt's 'writes the data member QObject *(*)(QObject *)
      QQmlTypePrivate::QQmlCppTypeData::extFunc': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member QQmlAttachedPropertiesFunc
      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesFunc': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQmlTypePrivate::QQmlCppTypeData is created at the first use,
      not by 'QQmlTypePrivate::QQmlCppTypeData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypePrivate::QQmlCppTypeData back gives a copy
      the ritual made for Python, in a new cute
      QQmlTypePrivate::QQmlCppTypeData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypePrivate::QQmlCppTypeData'

    #  Qt's '~QQmlTypePrivate::QQmlCppTypeData()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlTypePrivate::QQmlCppTypeData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QQmlTypePrivate15QQmlCppTypeDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypePrivate::QQmlCppTypeData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    allocationSize = Field()
    newFunc = Field()
    userdata = Field()
    noCreationReason = Field()
    createValueTypeFunc = Field()
    parserStatusCast = Field()
    extFunc = Field()
    extMetaObject = Field()
    customParser = Field()
    attachedPropertiesFunc = Field()
    attachedPropertiesType = Field()
    propertyValueSourceCast = Field()
    propertyValueInterceptorCast = Field()
    finalizerCast = Field()
    registerEnumClassesUnscoped = Field()
    registerEnumsFromRelatedTypes = Field()
    constructValueType = Field()
    populateValueType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @allocationSize.GET
    def _getAllocationSize(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::allocationSize'.
      """
      #  reads the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::allocationSize
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData14allocationSize',
      )

    @newFunc.GET
    def _getNewFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'void (*)(void *, void *)
      QQmlTypePrivate::QQmlCppTypeData::newFunc'.
      """
      #  reads the data member void (*)(void *, void *)
      #      QQmlTypePrivate::QQmlCppTypeData::newFunc
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData7newFunc',
      )

    @userdata.GET
    def _getUserdata(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQmlTypePrivate::QQmlCppTypeData::userdata'.
      """
      #  reads the data member void *
      #      QQmlTypePrivate::QQmlCppTypeData::userdata
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData8userdata',
      )

    @noCreationReason.GET
    def _getNoCreationReason(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlTypePrivate::QQmlCppTypeData::noCreationReason'.
      """
      #  reads the data member QString
      #      QQmlTypePrivate::QQmlCppTypeData::noCreationReason
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData16noCreationReason',
      )

    @createValueTypeFunc.GET
    def _getCreateValueTypeFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QVariant (*)(const QJSValue &)
      QQmlTypePrivate::QQmlCppTypeData::createValueTypeFunc'.
      """
      #  reads the data member QVariant (*)(const QJSValue &)
      #      QQmlTypePrivate::QQmlCppTypeData::createValueTypeFunc
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData19createValueTypeFu'
          'nc',
      )

    @parserStatusCast.GET
    def _getParserStatusCast(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::parserStatusCast'.
      """
      #  reads the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::parserStatusCast
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData16parserStatusCast',
      )

    @extFunc.GET
    def _getExtFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QObject *(*)(QObject *)
      QQmlTypePrivate::QQmlCppTypeData::extFunc'.
      """
      #  reads the data member QObject *(*)(QObject *)
      #      QQmlTypePrivate::QQmlCppTypeData::extFunc
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData7extFunc',
      )

    @extMetaObject.GET
    def _getExtMetaObject(self) -> Optional[QMetaObject]:
      """
      Reads Qt's data member 'const QMetaObject *
      QQmlTypePrivate::QQmlCppTypeData::extMetaObject'.
      """
      #  reads the data member const QMetaObject *
      #      QQmlTypePrivate::QQmlCppTypeData::extMetaObject
      address = self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData13extMetaObject',
      )
      from ..QtCore import QMetaObject
      return QMetaObject._cuteAt(address)

    @customParser.GET
    def _getCustomParser(self) -> Optional[QQmlCustomParser]:
      """
      Reads Qt's data member 'QQmlCustomParser *
      QQmlTypePrivate::QQmlCppTypeData::customParser'.
      """
      #  reads the data member QQmlCustomParser *
      #      QQmlTypePrivate::QQmlCppTypeData::customParser
      address = self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData12customParser',
      )
      from . import QQmlCustomParser
      return QQmlCustomParser._cuteAt(address)

    @attachedPropertiesFunc.GET
    def _getAttachedPropertiesFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QQmlAttachedPropertiesFunc
      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesFunc'.
      """
      #  reads the data member QQmlAttachedPropertiesFunc
      #      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesFunc
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertie'
          'sFunc',
      )

    @attachedPropertiesType.GET
    def _getAttachedPropertiesType(self) -> Optional[QMetaObject]:
      """
      Reads Qt's data member 'const QMetaObject *
      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesType'.
      """
      #  reads the data member const QMetaObject *
      #      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesType
      address = self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertie'
          'sType',
      )
      from ..QtCore import QMetaObject
      return QMetaObject._cuteAt(address)

    @propertyValueSourceCast.GET
    def _getPropertyValueSourceCast(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::propertyValueSourceCast'.
      """
      #  reads the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::propertyValueSourceCast
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData23propertyValueSour'
          'ceCast',
      )

    @propertyValueInterceptorCast.GET
    def _getPropertyValueInterceptorCast(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::propertyValueInterceptorCast'.
      """
      #  reads the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::propertyValueInterceptorCast
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData28propertyValueInte'
          'rceptorCast',
      )

    @finalizerCast.GET
    def _getFinalizerCast(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::finalizerCast'.
      """
      #  reads the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::finalizerCast
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData13finalizerCast',
      )

    @registerEnumClassesUnscoped.GET
    def _getRegisterEnumClassesUnscoped(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::registerEnumClassesUnscoped'.
      """
      #  reads the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::registerEnumClassesUnscoped
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData27registerEnumClass'
          'esUnscoped',
      )

    @registerEnumsFromRelatedTypes.GET
    def _getRegisterEnumsFromRelatedTypes(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::registerEnumsFromRelatedTypes'.
      """
      #  reads the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::registerEnumsFromRelatedTypes
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData29registerEnumsFrom'
          'RelatedTypes',
      )

    @constructValueType.GET
    def _getConstructValueType(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::constructValueType'.
      """
      #  reads the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::constructValueType
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData18constructValueTyp'
          'e',
      )

    @populateValueType.GET
    def _getPopulateValueType(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::populateValueType'.
      """
      #  reads the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::populateValueType
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate15QQmlCppTypeData17populateValueType',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @allocationSize.SET
    def _setAllocationSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::allocationSize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('allocationSize', value, int)
      #  writes the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::allocationSize
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData14allocationSize',
          value,
      )

    @noCreationReason.SET
    def _setNoCreationReason(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlTypePrivate::QQmlCppTypeData::noCreationReason'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('noCreationReason', value, str)
      #  writes the data member QString
      #      QQmlTypePrivate::QQmlCppTypeData::noCreationReason
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData16noCreationReason',
          value,
      )

    @parserStatusCast.SET
    def _setParserStatusCast(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::parserStatusCast'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('parserStatusCast', value, int)
      #  writes the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::parserStatusCast
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData16parserStatusCast',
          value,
      )

    @extMetaObject.SET
    def _setExtMetaObject(self, value: QMetaObject) -> None:
      """
      Writes Qt's data member 'const QMetaObject *
      QQmlTypePrivate::QQmlCppTypeData::extMetaObject'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaObject
      if not isinstance(value, (QMetaObject, NoneType)):
        raise TypeException('extMetaObject', value, QMetaObject, NoneType)
      #  writes the data member const QMetaObject *
      #      QQmlTypePrivate::QQmlCppTypeData::extMetaObject
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData13extMetaObject',
          self._addressOf(value, 'QMetaObject'),
      )

    @customParser.SET
    def _setCustomParser(self, value: QQmlCustomParser) -> None:
      """
      Writes Qt's data member 'QQmlCustomParser *
      QQmlTypePrivate::QQmlCppTypeData::customParser'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlCustomParser
      if not isinstance(value, (QQmlCustomParser, NoneType)):
        raise TypeException(
            'customParser', value, QQmlCustomParser, NoneType)
      #  writes the data member QQmlCustomParser *
      #      QQmlTypePrivate::QQmlCppTypeData::customParser
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData12customParser',
          self._addressOf(value),
      )

    @attachedPropertiesType.SET
    def _setAttachedPropertiesType(self, value: QMetaObject) -> None:
      """
      Writes Qt's data member 'const QMetaObject *
      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaObject
      if not isinstance(value, (QMetaObject, NoneType)):
        raise TypeException(
            'attachedPropertiesType', value, QMetaObject, NoneType)
      #  writes the data member const QMetaObject *
      #      QQmlTypePrivate::QQmlCppTypeData::attachedPropertiesType
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData22attachedPropertie'
          'sType',
          self._addressOf(value, 'QMetaObject'),
      )

    @propertyValueSourceCast.SET
    def _setPropertyValueSourceCast(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::propertyValueSourceCast'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('propertyValueSourceCast', value, int)
      #  writes the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::propertyValueSourceCast
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData23propertyValueSour'
          'ceCast',
          value,
      )

    @propertyValueInterceptorCast.SET
    def _setPropertyValueInterceptorCast(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::propertyValueInterceptorCast'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('propertyValueInterceptorCast', value, int)
      #  writes the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::propertyValueInterceptorCast
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData28propertyValueInte'
          'rceptorCast',
          value,
      )

    @finalizerCast.SET
    def _setFinalizerCast(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlTypePrivate::QQmlCppTypeData::finalizerCast'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('finalizerCast', value, int)
      #  writes the data member int
      #      QQmlTypePrivate::QQmlCppTypeData::finalizerCast
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData13finalizerCast',
          value,
      )

    @registerEnumClassesUnscoped.SET
    def _setRegisterEnumClassesUnscoped(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::registerEnumClassesUnscoped'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('registerEnumClassesUnscoped', value, bool)
      #  writes the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::registerEnumClassesUnscoped
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData27registerEnumClass'
          'esUnscoped',
          value,
      )

    @registerEnumsFromRelatedTypes.SET
    def _setRegisterEnumsFromRelatedTypes(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::registerEnumsFromRelatedTypes'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('registerEnumsFromRelatedTypes', value, bool)
      #  writes the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::registerEnumsFromRelatedTypes
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData29registerEnumsFrom'
          'RelatedTypes',
          value,
      )

    @constructValueType.SET
    def _setConstructValueType(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::constructValueType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('constructValueType', value, bool)
      #  writes the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::constructValueType
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData18constructValueTyp'
          'e',
          value,
      )

    @populateValueType.SET
    def _setPopulateValueType(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypePrivate::QQmlCppTypeData::populateValueType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('populateValueType', value, bool)
      #  writes the data member bool
      #      QQmlTypePrivate::QQmlCppTypeData::populateValueType
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate15QQmlCppTypeData17populateValueType',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QQmlCppTypeData:
      """
      Gives a new QQmlTypePrivate::QQmlCppTypeData made by Qt's copy
      constructor: a C++ QQmlTypePrivate::QQmlCppTypeData of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlTypePrivate.QQmlCppTypeData(self)

    def __deepcopy__(self, memo: dict) -> QQmlCppTypeData:
      """As '__copy__': C++ copies a QQmlTypePrivate::QQmlCppTypeData whole."""
      return QQmlTypePrivate.QQmlCppTypeData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::QQmlCppTypeData::QQmlCppTypeData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-qqmlcpptypedata.html
      """
      #  QQmlTypePrivate::QQmlCppTypeData::QQmlCppTypeData()
      self._noteCreation(
          QQmlTypePrivate.QQmlCppTypeData, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN15QQmlTypePrivate15QQmlCppTypeDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTypePrivate.QQmlCppTypeData) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::QQmlCppTypeData::QQmlCppTypeData(const
      QQmlTypePrivate::QQmlCppTypeData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-qqmlcpptypedata.html

      Parameters
      ----------

      other : QQmlTypePrivate.QQmlCppTypeData
        Passed on as a value: Qt reads the C++
        QQmlTypePrivate::QQmlCppTypeData, which stays Python's own.
      """
      #  QQmlTypePrivate::QQmlCppTypeData::QQmlCppTypeData(const
      #      QQmlTypePrivate::QQmlCppTypeData &other)
      self._noteCreation(
          QQmlTypePrivate.QQmlCppTypeData, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN15QQmlTypePrivate15QQmlCppTypeDataC1ERKS0_',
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

  class QQmlSingletonTypeData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypePrivate::QQmlSingletonTypeData: a plain
    Python object standing in front of one C++
    QQmlTypePrivate::QQmlSingletonTypeData.

    C++ hands a QQmlTypePrivate::QQmlSingletonTypeData around as a copy, so
    every C++ QQmlTypePrivate::QQmlSingletonTypeData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlTypePrivate::QQmlSingletonTypeData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypePrivate::QQmlSingletonTypeData that Python can read are
    attributes, 2 in all: 'extFunc', 'extMetaObject'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlTypePrivate::QQmlSingletonTypeData::~QQmlSingletonTypeData()': the
      destructor: Python removes its C++
      QQmlTypePrivate::QQmlSingletonTypeData by it, and has no other use for
      it.
    - Qt's 'writes the data member QObject *(*)(QObject *)
      QQmlTypePrivate::QQmlSingletonTypeData::extFunc': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQmlTypePrivate::QQmlSingletonTypeData is created at the first
      use, not by 'QQmlTypePrivate::QQmlSingletonTypeData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypePrivate::QQmlSingletonTypeData back gives a
      copy the ritual made for Python, in a new cute
      QQmlTypePrivate::QQmlSingletonTypeData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypePrivate::QQmlSingletonTypeData'

    #  Qt's '~QQmlTypePrivate::QQmlSingletonTypeData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQmlTypePrivate::QQmlSingletonTypeData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN15QQmlTypePrivate21QQmlSingletonTypeDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypePrivate::QQmlSingletonTypeData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    extFunc = Field()
    extMetaObject = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @extFunc.GET
    def _getExtFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QObject *(*)(QObject *)
      QQmlTypePrivate::QQmlSingletonTypeData::extFunc'.
      """
      #  reads the data member QObject *(*)(QObject *)
      #      QQmlTypePrivate::QQmlSingletonTypeData::extFunc
      return self.uglySide.call(
          'ritual_get_15QQmlTypePrivate21QQmlSingletonTypeData7extFunc',
      )

    @extMetaObject.GET
    def _getExtMetaObject(self) -> Optional[QMetaObject]:
      """
      Reads Qt's data member 'const QMetaObject *
      QQmlTypePrivate::QQmlSingletonTypeData::extMetaObject'.
      """
      #  reads the data member const QMetaObject *
      #      QQmlTypePrivate::QQmlSingletonTypeData::extMetaObject
      address = self.uglySide.call(
          'ritual_get_15QQmlTypePrivate21QQmlSingletonTypeData13extMetaObje'
          'ct',
      )
      from ..QtCore import QMetaObject
      return QMetaObject._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @extMetaObject.SET
    def _setExtMetaObject(self, value: QMetaObject) -> None:
      """
      Writes Qt's data member 'const QMetaObject *
      QQmlTypePrivate::QQmlSingletonTypeData::extMetaObject'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaObject
      if not isinstance(value, (QMetaObject, NoneType)):
        raise TypeException('extMetaObject', value, QMetaObject, NoneType)
      #  writes the data member const QMetaObject *
      #      QQmlTypePrivate::QQmlSingletonTypeData::extMetaObject
      self.uglySide.call(
          'ritual_set_15QQmlTypePrivate21QQmlSingletonTypeData13extMetaObje'
          'ct',
          self._addressOf(value, 'QMetaObject'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QQmlSingletonTypeData:
      """
      Gives a new QQmlTypePrivate::QQmlSingletonTypeData made by Qt's copy
      constructor: a C++ QQmlTypePrivate::QQmlSingletonTypeData of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlTypePrivate.QQmlSingletonTypeData(self)

    def __deepcopy__(self, memo: dict) -> QQmlSingletonTypeData:
      """As '__copy__': C++ copies a QQmlTypePrivate::QQmlSingletonTypeData whole."""
      return QQmlTypePrivate.QQmlSingletonTypeData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::QQmlSingletonTypeData::QQmlSingletonTypeData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-qqmlsingletontypedata.html
      """
      #  QQmlTypePrivate::QQmlSingletonTypeData::QQmlSingletonTypeData()
      self._noteCreation(
          QQmlTypePrivate.QQmlSingletonTypeData, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN15QQmlTypePrivate21QQmlSingletonTypeDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTypePrivate.QQmlSingletonTypeData) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypePrivate::QQmlSingletonTypeData::QQmlSingletonTypeData(const
      QQmlTypePrivate::QQmlSingletonTypeData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeprivate-qqmlsingletontypedata.html

      Parameters
      ----------

      other : QQmlTypePrivate.QQmlSingletonTypeData
        Passed on as a value: Qt reads the C++
        QQmlTypePrivate::QQmlSingletonTypeData, which stays Python's own.
      """
      #  QQmlTypePrivate::QQmlSingletonTypeData::QQmlSingletonTypeData(const
      #      QQmlTypePrivate::QQmlSingletonTypeData &other)
      self._noteCreation(
          QQmlTypePrivate.QQmlSingletonTypeData, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN15QQmlTypePrivate21QQmlSingletonTypeDataC1ERKS0_',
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

  class extraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypePrivate::extraData: a plain Python object
    standing in front of one C++ QQmlTypePrivate::extraData.

    What exists
    -----------

    No function of Qt's QQmlTypePrivate::extraData yet. None can be made from
    Python: one comes out of a function of another class that gives one back.

    What has no ritual
    ------------------

    2 of the 2 functions Qt declares: 2 the compiler refuses its ritual as it
    would be written here.

    What to expect
    --------------

    - The C++ QQmlTypePrivate::extraData is created at the first use, not by
      'QQmlTypePrivate::extraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlTypePrivate::extraData.
    - Each name of Qt's QQmlTypePrivate::extraData that has no cute function
      yet, '__init__', holds a function that raises 'NotImplementedError',
      and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypePrivate::extraData'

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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      Qt's 'QQmlTypePrivate::extraData::extraData()': the compiler refuses
      its ritual as it would be written here: no type named 'extraData' in
      'QQmlTypePrivate'; did you mean 'QV4::GCStateMachine::ExtraData'?.
      """
      raise NotImplementedError(
          "'QQmlTypePrivate.extraData.__init__' has no cute function yet. "
          "Qt's 'QQmlTypePrivate::extraData::extraData()': the compiler "
          "refuses its ritual as it would be written here: no type named "
          "'extraData' in 'QQmlTypePrivate'; did you mean "
          "'QV4::GCStateMachine::ExtraData'?.")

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
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int)
  @overload(NoneType, int)
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, QQmlTypeLoader)
  @overload(WAIT['QV4.ExecutableCompilationUnit'], int, NoneType)
  @overload(NoneType, int, QQmlTypeLoader)
  @overload(NoneType, int, NoneType)
  def visibleQmlTypeByName(
      unit: Optional[QV4.ExecutableCompilationUnit],
      elementNameId: int,
      typeLoader: Optional[QQmlTypeLoader] = None,
  ) -> QQmlType:
    """
    Calls Qt's 'QQmlType QQmlTypePrivate::visibleQmlTypeByName(const
    QV4::ExecutableCompilationUnit *unit, int elementNameId, QQmlTypeLoader
    *typeLoader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#visibleQmlTypeByName

    Parameters
    ----------

    unit : Optional[QV4.ExecutableCompilationUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elementNameId : int
      Passed on as it is.

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QQmlType
      A new cute QQmlType around the copy Qt gave back. Python owns it.
    """
    #  QQmlType QQmlTypePrivate::visibleQmlTypeByName(const
    #      QV4::ExecutableCompilationUnit *unit, int elementNameId,
    #      QQmlTypeLoader *typeLoader)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN15QQmlTypePrivate20visibleQmlTypeByNameEPKN3QV425Executab'
        'leCompilationUnitEiP14QQmlTypeLoader',
        CuteMixin._addressOf(unit), elementNameId,
        CuteMixin._addressOf(typeLoader),
    )
    return QQmlType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypePrivate'

  #  What C++ makes a QQmlTypePrivate of, unasked, where a QQmlTypePrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlTypePrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlType.RegistrationType',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  module = Field()
  name = Field()
  elementName = Field()
  typeId = Field()
  listId = Field()
  regType = Field()
  version = Field()
  revision = Field()
  baseMetaObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlTypePrivate::index'.
    """
    #  reads the data member int QQmlTypePrivate::index
    return self.uglySide.call('ritual_get_15QQmlTypePrivate5index')

  @module.GET
  def _getModule(self) -> QHashedString:
    """
    Reads Qt's data member 'QHashedString QQmlTypePrivate::module' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlTypePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHashedString QQmlTypePrivate::module
    address = self.uglySide.call('ritual_get_15QQmlTypePrivate6module')
    from . import QHashedString
    return QHashedString._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlTypePrivate::name'.
    """
    #  reads the data member QString QQmlTypePrivate::name
    return self.uglySide.call('ritual_get_15QQmlTypePrivate4name')

  @elementName.GET
  def _getElementName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlTypePrivate::elementName'.
    """
    #  reads the data member QString QQmlTypePrivate::elementName
    return self.uglySide.call('ritual_get_15QQmlTypePrivate11elementName')

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlTypePrivate::typeId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlTypePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaType QQmlTypePrivate::typeId
    address = self.uglySide.call('ritual_get_15QQmlTypePrivate6typeId')
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @listId.GET
  def _getListId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlTypePrivate::listId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlTypePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaType QQmlTypePrivate::listId
    address = self.uglySide.call('ritual_get_15QQmlTypePrivate6listId')
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @regType.GET
  def _getRegType(self) -> QQmlType.RegistrationType:
    """
    Reads Qt's data member 'QQmlType::RegistrationType
    QQmlTypePrivate::regType'.
    """
    #  reads the data member QQmlType::RegistrationType
    #      QQmlTypePrivate::regType
    return QQmlType.RegistrationType(self.uglySide.call(
        'ritual_get_15QQmlTypePrivate7regType',
    ))

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlTypePrivate::version' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlTypePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTypeRevision QQmlTypePrivate::version
    address = self.uglySide.call('ritual_get_15QQmlTypePrivate7version')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @revision.GET
  def _getRevision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlTypePrivate::revision' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlTypePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTypeRevision QQmlTypePrivate::revision
    address = self.uglySide.call('ritual_get_15QQmlTypePrivate8revision')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @baseMetaObject.GET
  def _getBaseMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlTypePrivate::baseMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlTypePrivate::baseMetaObject
    address = self.uglySide.call(
        'ritual_get_15QQmlTypePrivate14baseMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def init(self) -> Optional[ProxyMetaObjects]:
    """
    Calls Qt's 'const ProxyMetaObjects *QQmlTypePrivate::init() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#init

    Returns
    -------

    Optional[ProxyMetaObjects]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const ProxyMetaObjects *QQmlTypePrivate::init() const
    address = self.uglySide.call('ritual_ZNK15QQmlTypePrivate4initEv')
    return QQmlTypePrivate.ProxyMetaObjects._cuteAt(address)

  def sourceUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlTypePrivate::sourceUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#sourceUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlTypePrivate::sourceUrl() const
    address = self.uglySide.call('ritual_ZNK15QQmlTypePrivate9sourceUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(QQmlTypeLoader)
  @overload(NoneType)
  def attachedPropertiesBase(
      self,
      typeLoader: Optional[QQmlTypeLoader],
  ) -> Optional[QQmlTypePrivate]:
    """
    Calls Qt's 'const QQmlTypePrivate
    *QQmlTypePrivate::attachedPropertiesBase(QQmlTypeLoader *typeLoader)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#attachedPropertiesBase

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlTypePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlTypePrivate
    #      *QQmlTypePrivate::attachedPropertiesBase(QQmlTypeLoader
    #      *typeLoader) const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate22attachedPropertiesBaseEP14QQmlTypeLoa'
        'der',
        self._addressOf(typeLoader),
    )
    return QQmlTypePrivate._cuteAt(address)

  def isComposite(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypePrivate::isComposite() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#isComposite
    """
    #  bool QQmlTypePrivate::isComposite() const
    return self.uglySide.call('ritual_ZNK15QQmlTypePrivate11isCompositeEv')

  def isValueType(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypePrivate::isValueType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#isValueType
    """
    #  bool QQmlTypePrivate::isValueType() const
    return self.uglySide.call('ritual_ZNK15QQmlTypePrivate11isValueTypeEv')

  @overload(QQmlTypeLoader)
  @overload(NoneType)
  def resolveCompositeBaseType(
      self,
      typeLoader: Optional[QQmlTypeLoader],
  ) -> QQmlType:
    """
    Calls Qt's 'QQmlType
    QQmlTypePrivate::resolveCompositeBaseType(QQmlTypeLoader *typeLoader)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#resolveCompositeBaseType

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlType
      A new cute QQmlType around the copy Qt gave back. Python owns it.
    """
    #  QQmlType QQmlTypePrivate::resolveCompositeBaseType(QQmlTypeLoader
    #      *typeLoader) const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate24resolveCompositeBaseTypeEP14QQmlTypeL'
        'oader',
        self._addressOf(typeLoader),
    )
    return QQmlType._cuteOwning(address)

  @overload(QQmlTypeLoader)
  @overload(NoneType)
  def compositePropertyCache(
      self,
      typeLoader: Optional[QQmlTypeLoader],
  ) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QQmlTypePrivate::compositePropertyCache(QQmlTypeLoader *typeLoader)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#compositePropertyCache

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr
    #      QQmlTypePrivate::compositePropertyCache(QQmlTypeLoader
    #      *typeLoader) const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate22compositePropertyCacheEP14QQmlTypeLoa'
        'der',
        self._addressOf(typeLoader),
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlTypePrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlTypePrivate::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQmlTypePrivate10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def metaObjectForValueType(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlTypePrivate::metaObjectForValueType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#metaObjectForValueType

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlTypePrivate::metaObjectForValueType() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate22metaObjectForValueTypeEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QQmlTypeLoader)
  @overload(NoneType)
  def initEnums(
      self,
      typeLoader: Optional[QQmlTypeLoader],
  ) -> Optional[Enums]:
    """
    Calls Qt's 'const Enums *QQmlTypePrivate::initEnums(QQmlTypeLoader
    *typeLoader) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#initEnums

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[Enums]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Enums *QQmlTypePrivate::initEnums(QQmlTypeLoader *typeLoader)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate9initEnumsEP14QQmlTypeLoader',
        self._addressOf(typeLoader),
    )
    return QQmlTypePrivate.Enums._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlTypePrivate::index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QQmlTypePrivate::index
    self.uglySide.call('ritual_set_15QQmlTypePrivate5index', value)

  @module.SET
  def _setModule(self, value: QHashedString) -> None:
    """
    Writes Qt's data member 'QHashedString QQmlTypePrivate::module'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QHashedString
    if not isinstance(value, QHashedString):
      raise TypeException('module', value, QHashedString)
    #  writes the data member QHashedString QQmlTypePrivate::module
    self.uglySide.call(
        'ritual_set_15QQmlTypePrivate6module', self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlTypePrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQmlTypePrivate::name
    self.uglySide.call('ritual_set_15QQmlTypePrivate4name', value)

  @elementName.SET
  def _setElementName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlTypePrivate::elementName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('elementName', value, str)
    #  writes the data member QString QQmlTypePrivate::elementName
    self.uglySide.call('ritual_set_15QQmlTypePrivate11elementName', value)

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QQmlTypePrivate::typeId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType QQmlTypePrivate::typeId
    self.uglySide.call(
        'ritual_set_15QQmlTypePrivate6typeId', self._valueOf(value),
    )

  @listId.SET
  def _setListId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QQmlTypePrivate::listId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('listId', value, QMetaType)
    #  writes the data member QMetaType QQmlTypePrivate::listId
    self.uglySide.call(
        'ritual_set_15QQmlTypePrivate6listId', self._valueOf(value),
    )

  @regType.SET
  def _setRegType(self, value: QQmlType.RegistrationType) -> None:
    """
    Writes Qt's data member 'QQmlType::RegistrationType
    QQmlTypePrivate::regType'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlType.RegistrationType):
      raise TypeException('regType', value, QQmlType.RegistrationType)
    #  writes the data member QQmlType::RegistrationType
    #      QQmlTypePrivate::regType
    self.uglySide.call('ritual_set_15QQmlTypePrivate7regType', value.value)

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlTypePrivate::version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlTypePrivate::version
    self.uglySide.call(
        'ritual_set_15QQmlTypePrivate7version', self._valueOf(value),
    )

  @revision.SET
  def _setRevision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlTypePrivate::revision'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('revision', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlTypePrivate::revision
    self.uglySide.call(
        'ritual_set_15QQmlTypePrivate8revision', self._valueOf(value),
    )

  @baseMetaObject.SET
  def _setBaseMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlTypePrivate::baseMetaObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('baseMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlTypePrivate::baseMetaObject
    self.uglySide.call(
        'ritual_set_15QQmlTypePrivate14baseMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @overload(str, str)
  def setName(self, uri: str, element: str) -> None:
    """
    Calls Qt's 'void QQmlTypePrivate::setName(const QString &uri, const
    QString &element)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#setName

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    element : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypePrivate::setName(const QString &uri, const QString
    #      &element)
    self.uglySide.call(
        'ritual_ZN15QQmlTypePrivate7setNameERK7QStringS2_', uri, element,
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

  @overload(QQmlType.RegistrationType)
  def __init__(self, type: QQmlType.RegistrationType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypePrivate::QQmlTypePrivate(QQmlType::RegistrationType type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#QQmlTypePrivate

    Parameters
    ----------

    type : QQmlType.RegistrationType
      Passed on as its number.
    """
    #  QQmlTypePrivate::QQmlTypePrivate(QQmlType::RegistrationType type)
    self._noteCreation(QQmlTypePrivate, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN15QQmlTypePrivateC1EN8QQmlType16RegistrationTypeE',
        type.value,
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

  @overload(Enums, QMetaObject)
  @overload(Enums, NoneType)
  @overload(NoneType, QMetaObject)
  @overload(NoneType, NoneType)
  def insertEnums(
      self,
      enums: Optional[Enums],
      metaObject: Optional[QMetaObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlTypePrivate::insertEnums(Enums *enums, const
    QMetaObject *metaObject) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeprivate.html#insertEnums

    Parameters
    ----------

    enums : Optional[Enums]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypePrivate::insertEnums(Enums *enums, const QMetaObject
    #      *metaObject) const
    self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate11insertEnumsEPNS_5EnumsEPK11QMetaObjec'
        't',
        self._addressOf(enums), self._addressOf(metaObject, 'QMetaObject'),
    )

  @overload(Enums, QQmlPropertyCache.ConstPtr)
  @overload(NoneType, QQmlPropertyCache.ConstPtr)
  def insertEnumsFromPropertyCache(
      self,
      enums: Optional[Enums],
      cache: QQmlPropertyCache.ConstPtr,
  ) -> None:
    """
    Calls Qt's 'void QQmlTypePrivate::insertEnumsFromPropertyCache(Enums
    *enums, const QQmlPropertyCache::ConstPtr &cache) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#insertEnumsFromPropertyCache

    Parameters
    ----------

    enums : Optional[Enums]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.
    """
    #  void QQmlTypePrivate::insertEnumsFromPropertyCache(Enums *enums, const
    #      QQmlPropertyCache::ConstPtr &cache) const
    self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate28insertEnumsFromPropertyCacheEPNS_5Enu'
        'msERKN17QQmlPropertyCache8ConstPtrE',
        self._addressOf(enums), self._valueOf(cache),
    )

  @overload(QMetaObject, str)
  @overload(NoneType, str)
  def createEnumConflictReport(
      self,
      metaObject: Optional[QMetaObject],
      conflictingKey: str,
  ) -> None:
    """
    Calls Qt's 'void QQmlTypePrivate::createEnumConflictReport(const
    QMetaObject *metaObject, const QString &conflictingKey) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeprivate.html#createEnumConflictReport

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    conflictingKey : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypePrivate::createEnumConflictReport(const QMetaObject
    #      *metaObject, const QString &conflictingKey) const
    self.uglySide.call(
        'ritual_ZNK15QQmlTypePrivate24createEnumConflictReportEPK11QMetaObj'
        'ectRK7QString',
        self._addressOf(metaObject, 'QMetaObject'), conflictingKey,
    )

  @staticmethod
  def createListOfPossibleConflictingItems(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypePrivate::createListOfPossibleConflictingItems(const
    QMetaObject *metaObject, QList<EnumInfo> &enumInfoList, QStringList path)
    const': names a list of 'QQmlTypePrivate::EnumInfo', whose class has no
    rituals of that list, so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QQmlTypePrivate.createListOfPossibleConflictingItems' has no cute "
        "function yet. Qt's 'void "
        "QQmlTypePrivate::createListOfPossibleConflictingItems(const "
        "QMetaObject *metaObject, QList<EnumInfo> &enumInfoList, "
        "QStringList path) const': names a list of "
        "'QQmlTypePrivate::EnumInfo', whose class has no rituals of that "
        "list, so its cute class makes no kind of list of it.")

  @staticmethod
  def doGetEnumOp(*__, **_) -> Never:
    """
    Qt's 'QQmlTypePrivate::doGetEnumOp': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypePrivate.doGetEnumOp' has no cute function yet. Qt's "
        "'QQmlTypePrivate::doGetEnumOp': a template: a pattern and no "
        "single function.")

  @staticmethod
  def enumIndex(*__, **_) -> Never:
    """
    Qt's 'QQmlTypePrivate::enumIndex': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypePrivate.enumIndex' has no cute function yet. Qt's "
        "'QQmlTypePrivate::enumIndex': a template: a pattern and no single "
        "function.")

  @staticmethod
  def enumKey(*__, **_) -> Never:
    """
    Qt's 'QQmlTypePrivate::enumKey': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypePrivate.enumKey' has no cute function yet. Qt's "
        "'QQmlTypePrivate::enumKey': a template: a pattern and no single "
        "function.")

  @staticmethod
  def enumKeys(*__, **_) -> Never:
    """
    Qt's 'QQmlTypePrivate::enumKeys': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypePrivate.enumKeys' has no cute function yet. Qt's "
        "'QQmlTypePrivate::enumKeys': a template: a pattern and no single "
        "function.")

  @staticmethod
  def enumValue(*__, **_) -> Never:
    """
    Qt's 'QQmlTypePrivate::enumValue': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypePrivate.enumValue' has no cute function yet. Qt's "
        "'QQmlTypePrivate::enumValue': a template: a pattern and no single "
        "function.")
