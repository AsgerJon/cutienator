"""
QQmlFunctionFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlFunctionFilterPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlFilterBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlFunctionFilter


class QQmlFunctionFilterPrivate(QQmlFilterBasePrivate):
  """
  The cute side of Qt's QQmlFunctionFilterPrivate: a plain Python object
  standing in front of one C++ QQmlFunctionFilterPrivate.

  It is built on the cute 'QQmlFilterBasePrivate', as Qt's
  QQmlFunctionFilterPrivate is built on Qt's QQmlFilterBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlFunctionFilterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlFunctionFilterPrivate that Python can read are attributes, 2 in all:
  'method', 'parameterCache'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlFunctionFilter *QQmlFunctionFilterPrivate::q_func()
    const': takes in Python what 'QQmlFunctionFilter
    *QQmlFunctionFilterPrivate::q_func()' takes.
  - Qt's 'writes the data member std::optional<ParameterCache>
    QQmlFunctionFilterPrivate::parameterCache': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlFunctionFilterPrivate is created at the first use, not by
    'QQmlFunctionFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlFunctionFilterPrivate.
  """

  #  The classes Qt writes inside QQmlFunctionFilterPrivate, each a class in
  #  here as in C++.

  class ParameterCache(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlFunctionFilterPrivate::ParameterCache: a plain
    Python object standing in front of one C++
    QQmlFunctionFilterPrivate::ParameterCache.

    C++ hands a QQmlFunctionFilterPrivate::ParameterCache around as a copy,
    so every C++ QQmlFunctionFilterPrivate::ParameterCache behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlFunctionFilterPrivate::ParameterCache yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlFunctionFilterPrivate::ParameterCache::~ParameterCache()':
      the destructor: Python removes its C++
      QQmlFunctionFilterPrivate::ParameterCache by it, and has no other use
      for it.
    - Qt's 'reads the data member QVector<ParameterInfo>
      QQmlFunctionFilterPrivate::ParameterCache::paramsInfo': a list of
      'QQmlFunctionFilterPrivate::ParameterInfo': names
      'QQmlFunctionFilterPrivate::ParameterInfo', which stands beside this
      class inside 'QQmlFunctionFilterPrivate' and cannot be named from here.

    What to expect
    --------------

    - The C++ QQmlFunctionFilterPrivate::ParameterCache is created at the
      first use, not by 'QQmlFunctionFilterPrivate::ParameterCache(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlFunctionFilterPrivate::ParameterCache back
      gives a copy the ritual made for Python, in a new cute
      QQmlFunctionFilterPrivate::ParameterCache.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlFunctionFilterPrivate::ParameterCache'

    #  Qt's '~QQmlFunctionFilterPrivate::ParameterCache()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlFunctionFilterPrivate::ParameterCache behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QQmlFunctionFilterPrivate14ParameterCacheD1Ev')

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

    def __copy__(self) -> ParameterCache:
      """
      Gives a new QQmlFunctionFilterPrivate::ParameterCache made by Qt's copy
      constructor: a C++ QQmlFunctionFilterPrivate::ParameterCache of its
      own, which Python owns, holding what this one holds.
      """
      return QQmlFunctionFilterPrivate.ParameterCache(self)

    def __deepcopy__(self, memo: dict) -> ParameterCache:
      """As '__copy__': C++ copies a QQmlFunctionFilterPrivate::ParameterCache whole."""
      return QQmlFunctionFilterPrivate.ParameterCache(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlFunctionFilterPrivate::ParameterCache::ParameterCache()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlfunctionfilterprivate-parametercache.html
      """
      #  QQmlFunctionFilterPrivate::ParameterCache::ParameterCache()
      self._noteCreation(
          QQmlFunctionFilterPrivate.ParameterCache, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlFunctionFilterPrivate14ParameterCacheC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlFunctionFilterPrivate.ParameterCache,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlFunctionFilterPrivate::ParameterCache::ParameterCache(const
      QQmlFunctionFilterPrivate::ParameterCache &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlfunctionfilterprivate-parametercache.html

      Parameters
      ----------

      other : QQmlFunctionFilterPrivate.ParameterCache
        Passed on as a value: Qt reads the C++
        QQmlFunctionFilterPrivate::ParameterCache, which stays Python's own.
      """
      #  QQmlFunctionFilterPrivate::ParameterCache::ParameterCache(const
      #      QQmlFunctionFilterPrivate::ParameterCache &other)
      self._noteCreation(
          QQmlFunctionFilterPrivate.ParameterCache, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlFunctionFilterPrivate14ParameterCacheC1ERKS0_',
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

  class ParameterInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlFunctionFilterPrivate::ParameterInfo: a plain
    Python object standing in front of one C++
    QQmlFunctionFilterPrivate::ParameterInfo.

    C++ hands a QQmlFunctionFilterPrivate::ParameterInfo around as a copy, so
    every C++ QQmlFunctionFilterPrivate::ParameterInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlFunctionFilterPrivate::ParameterInfo yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlFunctionFilterPrivate::ParameterInfo that Python can read are
    attributes, 3 in all: 'roleId', 'value', 'expectedType'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlFunctionFilterPrivate::ParameterInfo::~ParameterInfo()': the
      destructor: Python removes its C++
      QQmlFunctionFilterPrivate::ParameterInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlFunctionFilterPrivate::ParameterInfo is created at the
      first use, not by 'QQmlFunctionFilterPrivate::ParameterInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlFunctionFilterPrivate::ParameterInfo back gives
      a copy the ritual made for Python, in a new cute
      QQmlFunctionFilterPrivate::ParameterInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlFunctionFilterPrivate::ParameterInfo'

    #  Qt's '~QQmlFunctionFilterPrivate::ParameterInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlFunctionFilterPrivate::ParameterInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QQmlFunctionFilterPrivate13ParameterInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlFunctionFilterPrivate::ParameterInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    roleId = Field()
    value = Field()
    expectedType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @roleId.GET
    def _getRoleId(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlFunctionFilterPrivate::ParameterInfo::roleId'.
      """
      #  reads the data member int
      #      QQmlFunctionFilterPrivate::ParameterInfo::roleId
      return self.uglySide.call(
          'ritual_get_25QQmlFunctionFilterPrivate13ParameterInfo6roleId',
      )

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      QQmlFunctionFilterPrivate::ParameterInfo::value' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlFunctionFilterPrivate::ParameterInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVariant
      #      QQmlFunctionFilterPrivate::ParameterInfo::value
      address = self.uglySide.call(
          'ritual_get_25QQmlFunctionFilterPrivate13ParameterInfo5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @expectedType.GET
    def _getExpectedType(self) -> QMetaType:
      """
      Reads Qt's data member 'QMetaType
      QQmlFunctionFilterPrivate::ParameterInfo::expectedType' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQmlFunctionFilterPrivate::ParameterInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMetaType
      #      QQmlFunctionFilterPrivate::ParameterInfo::expectedType
      address = self.uglySide.call(
          'ritual_get_25QQmlFunctionFilterPrivate13ParameterInfo12expectedT'
          'ype',
      )
      from ..QtCore import QMetaType
      return QMetaType._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @roleId.SET
    def _setRoleId(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlFunctionFilterPrivate::ParameterInfo::roleId'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('roleId', value, int)
      #  writes the data member int
      #      QQmlFunctionFilterPrivate::ParameterInfo::roleId
      self.uglySide.call(
          'ritual_set_25QQmlFunctionFilterPrivate13ParameterInfo6roleId',
          value,
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      QQmlFunctionFilterPrivate::ParameterInfo::value'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      QQmlFunctionFilterPrivate::ParameterInfo::value
      self.uglySide.call(
          'ritual_set_25QQmlFunctionFilterPrivate13ParameterInfo5value',
          self._valueOf(value),
      )

    @expectedType.SET
    def _setExpectedType(self, value: QMetaType) -> None:
      """
      Writes Qt's data member 'QMetaType
      QQmlFunctionFilterPrivate::ParameterInfo::expectedType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaType
      if not isinstance(value, QMetaType):
        raise TypeException('expectedType', value, QMetaType)
      #  writes the data member QMetaType
      #      QQmlFunctionFilterPrivate::ParameterInfo::expectedType
      self.uglySide.call(
          'ritual_set_25QQmlFunctionFilterPrivate13ParameterInfo12expectedT'
          'ype',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParameterInfo:
      """
      Gives a new QQmlFunctionFilterPrivate::ParameterInfo made by Qt's copy
      constructor: a C++ QQmlFunctionFilterPrivate::ParameterInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlFunctionFilterPrivate.ParameterInfo(self)

    def __deepcopy__(self, memo: dict) -> ParameterInfo:
      """As '__copy__': C++ copies a QQmlFunctionFilterPrivate::ParameterInfo whole."""
      return QQmlFunctionFilterPrivate.ParameterInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlFunctionFilterPrivate::ParameterInfo::ParameterInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlfunctionfilterprivate-parameterinfo.html
      """
      #  QQmlFunctionFilterPrivate::ParameterInfo::ParameterInfo()
      self._noteCreation(
          QQmlFunctionFilterPrivate.ParameterInfo, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlFunctionFilterPrivate13ParameterInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlFunctionFilterPrivate.ParameterInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlFunctionFilterPrivate::ParameterInfo::ParameterInfo(const
      QQmlFunctionFilterPrivate::ParameterInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlfunctionfilterprivate-parameterinfo.html

      Parameters
      ----------

      other : QQmlFunctionFilterPrivate.ParameterInfo
        Passed on as a value: Qt reads the C++
        QQmlFunctionFilterPrivate::ParameterInfo, which stays Python's own.
      """
      #  QQmlFunctionFilterPrivate::ParameterInfo::ParameterInfo(const
      #      QQmlFunctionFilterPrivate::ParameterInfo &other)
      self._noteCreation(
          QQmlFunctionFilterPrivate.ParameterInfo, lambda: Rituals.callFrom(
              'QtQmlModels',
              'ritual_ZN25QQmlFunctionFilterPrivate13ParameterInfoC1ERKS0_',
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

  #  Qt's 'QList<QQmlFunctionFilterPrivate::ParameterInfo>': the list of
  #  QQmlFunctionFilterPrivate::ParameterInfo, which 'QList[ParameterInfo]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQmlFunctionFilterPrivate::ParameterInfo.
  QList.createSpecialization(
      ParameterInfo, 'value',
      make='ritual_list_make_QQmlFunctionFilterPrivate__ParameterInfo',
      add='ritual_list_add_QQmlFunctionFilterPrivate__ParameterInfo',
      size='ritual_list_size_QQmlFunctionFilterPrivate__ParameterInfo',
      at='ritual_list_at_QQmlFunctionFilterPrivate__ParameterInfo',
      drop='ritual_list_drop_QQmlFunctionFilterPrivate__ParameterInfo',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlFunctionFilterPrivate'

  #  A C++ QQmlFunctionFilterPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlFunctionFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlFunctionFilterPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  method = Field()
  parameterCache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.GET
  def _getMethod(self) -> QMetaMethod:
    """
    Reads Qt's data member 'QMetaMethod QQmlFunctionFilterPrivate::method' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlFunctionFilterPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaMethod QQmlFunctionFilterPrivate::method
    address = self.uglySide.call(
        'ritual_get_25QQmlFunctionFilterPrivate6method',
    )
    from ..QtCore import QMetaMethod
    return QMetaMethod._cuteInside(address, self)

  @parameterCache.GET
  def _getParameterCache(self) -> Optional[ParameterCache]:
    """
    Reads Qt's data member
    'std::optional<QQmlFunctionFilterPrivate::ParameterCache>
    QQmlFunctionFilterPrivate::parameterCache'.
    """
    #  reads the data member std::optional<ParameterCache>
    #      QQmlFunctionFilterPrivate::parameterCache
    address = self.uglySide.call(
        'ritual_get_25QQmlFunctionFilterPrivate14parameterCache',
    )
    if address is None:
      return None
    return QQmlFunctionFilterPrivate.ParameterCache._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.SET
  def _setMethod(self, value: QMetaMethod) -> None:
    """
    Writes Qt's data member 'QMetaMethod QQmlFunctionFilterPrivate::method'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaMethod
    if not isinstance(value, QMetaMethod):
      raise TypeException('method', value, QMetaMethod)
    #  writes the data member QMetaMethod QQmlFunctionFilterPrivate::method
    self.uglySide.call(
        'ritual_set_25QQmlFunctionFilterPrivate6method',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlFunctionFilterPrivate::QQmlFunctionFilterPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfunctionfilterprivate.html
    """
    #  QQmlFunctionFilterPrivate::QQmlFunctionFilterPrivate()
    self._noteCreation(QQmlFunctionFilterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN25QQmlFunctionFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlFunctionFilter]:
    """
    Calls Qt's 'QQmlFunctionFilter *QQmlFunctionFilterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfunctionfilterprivate.html#q_func

    Returns
    -------

    Optional[QQmlFunctionFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlFunctionFilter *QQmlFunctionFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQmlFunctionFilterPrivate6q_funcEv',
    )
    from . import QQmlFunctionFilter
    return QQmlFunctionFilter._cuteAt(address)
