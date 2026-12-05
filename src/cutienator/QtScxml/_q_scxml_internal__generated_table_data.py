"""
QScxmlInternal::GeneratedTableData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmltabledata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QScxmlInternal::GeneratedTableData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QStringList
from . import QScxmlExecutableContent, QScxmlTableData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QScxmlInvokableServiceFactory


class GeneratedTableData(QScxmlTableData):
  """
  The cute side of Qt's QScxmlInternal::GeneratedTableData: a plain Python
  object standing in front of one C++ QScxmlInternal::GeneratedTableData.

  It is built on the cute 'QScxmlTableData', as Qt's
  QScxmlInternal::GeneratedTableData is built on Qt's QScxmlTableData, and
  has everything that class has.

  C++ hands a QScxmlInternal::GeneratedTableData around as a copy, so every
  C++ QScxmlInternal::GeneratedTableData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QScxmlInternal::GeneratedTableData that has a ritual
  and that Python can call so far, 9 names in all: 'toString', 'string',
  'evaluatorInfo', 'assignmentInfo', 'foreachInfo', 'initialSetup', 'name',
  'stateMachineTable', 'serviceFactory'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  QScxmlInternal::GeneratedTableData that Python can read are attributes, 9
  in all: 'theStateMachineTable', 'theStrings', 'theInstructions',
  'theEvaluators', 'theAssignments', 'theForeaches', 'theDataNameIds',
  'theInitialSetup', 'theName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QScxmlInternal::GeneratedTableData::build(DocumentModel::ScxmlDocument
    *doc, GeneratedTableData *table, MetaDataInfo *metaDataInfo,
    DataModelInfo *dataModelInfo, CreateFactoryId func)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QScxmlInternal::GeneratedTableData::~GeneratedTableData()': the
    destructor: Python removes its C++ QScxmlInternal::GeneratedTableData by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QScxmlInternal::GeneratedTableData is created at the first use,
    not by 'QScxmlInternal::GeneratedTableData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlInternal::GeneratedTableData back gives a copy
    the ritual made for Python, in a new cute
    QScxmlInternal::GeneratedTableData.
  - Each name of Qt's QScxmlInternal::GeneratedTableData that has no cute
    function yet, 'build', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QScxmlInternal::GeneratedTableData, each a
  #  class in here as in C++.

  class DataModelInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlInternal::GeneratedTableData::DataModelInfo:
    a plain Python object standing in front of one C++
    QScxmlInternal::GeneratedTableData::DataModelInfo.

    C++ hands a QScxmlInternal::GeneratedTableData::DataModelInfo around as a
    copy, so every C++ QScxmlInternal::GeneratedTableData::DataModelInfo
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QScxmlInternal::GeneratedTableData::DataModelInfo
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QScxmlInternal::GeneratedTableData::DataModelInfo that
    Python can read are attributes, 4 in all: 'stringEvaluators',
    'boolEvaluators', 'variantEvaluators', 'voidEvaluators'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QScxmlInternal::GeneratedTableData::DataModelInfo::~DataModelInfo()':
      the destructor: Python removes its C++
      QScxmlInternal::GeneratedTableData::DataModelInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QScxmlInternal::GeneratedTableData::DataModelInfo is created at
      the first use, not by
      'QScxmlInternal::GeneratedTableData::DataModelInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlInternal::GeneratedTableData::DataModelInfo
      back gives a copy the ritual made for Python, in a new cute
      QScxmlInternal::GeneratedTableData::DataModelInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlInternal::GeneratedTableData::DataModelInfo'

    #  Qt's '~QScxmlInternal::GeneratedTableData::DataModelInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QScxmlInternal::GeneratedTableData::DataModelInfo behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN14QScxmlInternal18GeneratedTableData13DataModelInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QScxmlInternal::GeneratedTableData::DataModelInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    stringEvaluators = Field()
    boolEvaluators = Field()
    variantEvaluators = Field()
    voidEvaluators = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stringEvaluators.GET
    def _getStringEvaluators(self) -> QHash[int, str]:
      """
      Reads Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::stringEvaluators' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QScxmlInternal::GeneratedTableData::DataModelInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      stringEvaluators
      address = self.uglySide.call(
          'ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo16'
          'stringEvaluators',
      )
      return QHash[int, str]._cuteInside(address, self)

    @boolEvaluators.GET
    def _getBoolEvaluators(self) -> QHash[int, str]:
      """
      Reads Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::boolEvaluators' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QScxmlInternal::GeneratedTableData::DataModelInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      boolEvaluators
      address = self.uglySide.call(
          'ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo14'
          'boolEvaluators',
      )
      return QHash[int, str]._cuteInside(address, self)

    @variantEvaluators.GET
    def _getVariantEvaluators(self) -> QHash[int, str]:
      """
      Reads Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::variantEvaluators'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QScxmlInternal::GeneratedTableData::DataModelInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      variantEvaluators
      address = self.uglySide.call(
          'ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo17'
          'variantEvaluators',
      )
      return QHash[int, str]._cuteInside(address, self)

    @voidEvaluators.GET
    def _getVoidEvaluators(self) -> QHash[int, str]:
      """
      Reads Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::voidEvaluators' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QScxmlInternal::GeneratedTableData::DataModelInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      voidEvaluators
      address = self.uglySide.call(
          'ritual_get_14QScxmlInternal18GeneratedTableData13DataModelInfo14'
          'voidEvaluators',
      )
      return QHash[int, str]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stringEvaluators.SET
    def _setStringEvaluators(self, value: QHash[int, str]) -> None:
      """
      Writes Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::stringEvaluators'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QHash[int, str](value)
      if not isinstance(value, QHash[int, str]):
        raise TypeException('stringEvaluators', value, QHash[int, str])
      #  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      stringEvaluators
      self.uglySide.call(
          'ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo16'
          'stringEvaluators',
          self._valueOf(value),
      )

    @boolEvaluators.SET
    def _setBoolEvaluators(self, value: QHash[int, str]) -> None:
      """
      Writes Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::boolEvaluators'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QHash[int, str](value)
      if not isinstance(value, QHash[int, str]):
        raise TypeException('boolEvaluators', value, QHash[int, str])
      #  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      boolEvaluators
      self.uglySide.call(
          'ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo14'
          'boolEvaluators',
          self._valueOf(value),
      )

    @variantEvaluators.SET
    def _setVariantEvaluators(self, value: QHash[int, str]) -> None:
      """
      Writes Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::variantEvaluators'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QHash[int, str](value)
      if not isinstance(value, QHash[int, str]):
        raise TypeException('variantEvaluators', value, QHash[int, str])
      #  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      variantEvaluators
      self.uglySide.call(
          'ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo17'
          'variantEvaluators',
          self._valueOf(value),
      )

    @voidEvaluators.SET
    def _setVoidEvaluators(self, value: QHash[int, str]) -> None:
      """
      Writes Qt's data member 'QHash<QScxmlExecutableContent::EvaluatorId,
      QString>
      QScxmlInternal::GeneratedTableData::DataModelInfo::voidEvaluators'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QHash[int, str](value)
      if not isinstance(value, QHash[int, str]):
        raise TypeException('voidEvaluators', value, QHash[int, str])
      #  writes the data member QHash<QScxmlExecutableContent::EvaluatorId,
      #      QString> QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      voidEvaluators
      self.uglySide.call(
          'ritual_set_14QScxmlInternal18GeneratedTableData13DataModelInfo14'
          'voidEvaluators',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DataModelInfo:
      """
      Gives a new QScxmlInternal::GeneratedTableData::DataModelInfo made by
      Qt's copy constructor: a C++
      QScxmlInternal::GeneratedTableData::DataModelInfo of its own, which
      Python owns, holding what this one holds.
      """
      return GeneratedTableData.DataModelInfo(self)

    def __deepcopy__(self, memo: dict) -> DataModelInfo:
      """As '__copy__': C++ copies a QScxmlInternal::GeneratedTableData::DataModelInfo whole."""
      return GeneratedTableData.DataModelInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlInternal::GeneratedTableData::DataModelInfo::DataModelInfo()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata-datamodelinfo.html
      """
      #  QScxmlInternal::GeneratedTableData::DataModelInfo::DataModelInfo()
      self._noteCreation(
          GeneratedTableData.DataModelInfo, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN14QScxmlInternal18GeneratedTableData13DataModelInfo'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: GeneratedTableData.DataModelInfo) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlInternal::GeneratedTableData::DataModelInfo::DataModelInfo(const
      QScxmlInternal::GeneratedTableData::DataModelInfo &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata-datamodelinfo.html

      Parameters
      ----------

      other : GeneratedTableData.DataModelInfo
        Passed on as a value: Qt reads the C++
        QScxmlInternal::GeneratedTableData::DataModelInfo, which stays
        Python's own.
      """
      #  QScxmlInternal::GeneratedTableData::DataModelInfo::
      #      DataModelInfo(const
      #      QScxmlInternal::GeneratedTableData::DataModelInfo &other)
      self._noteCreation(
          GeneratedTableData.DataModelInfo, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN14QScxmlInternal18GeneratedTableData13DataModelInfo'
              'C1ERKS1_',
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

  class MetaDataInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlInternal::GeneratedTableData::MetaDataInfo: a
    plain Python object standing in front of one C++
    QScxmlInternal::GeneratedTableData::MetaDataInfo.

    C++ hands a QScxmlInternal::GeneratedTableData::MetaDataInfo around as a
    copy, so every C++ QScxmlInternal::GeneratedTableData::MetaDataInfo
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QScxmlInternal::GeneratedTableData::MetaDataInfo yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QScxmlInternal::GeneratedTableData::MetaDataInfo that Python can
    read are attributes, 1 in all: 'stateNames'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QScxmlInternal::GeneratedTableData::MetaDataInfo::~MetaDataInfo()':
      the destructor: Python removes its C++
      QScxmlInternal::GeneratedTableData::MetaDataInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QScxmlInternal::GeneratedTableData::MetaDataInfo is created at
      the first use, not by
      'QScxmlInternal::GeneratedTableData::MetaDataInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlInternal::GeneratedTableData::MetaDataInfo
      back gives a copy the ritual made for Python, in a new cute
      QScxmlInternal::GeneratedTableData::MetaDataInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlInternal::GeneratedTableData::MetaDataInfo'

    #  Qt's '~QScxmlInternal::GeneratedTableData::MetaDataInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QScxmlInternal::GeneratedTableData::MetaDataInfo behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN14QScxmlInternal18GeneratedTableData12MetaDataInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QScxmlInternal::GeneratedTableData::MetaDataInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    stateNames = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stateNames.GET
    def _getStateNames(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QScxmlInternal::GeneratedTableData::MetaDataInfo::stateNames' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QScxmlInternal::GeneratedTableData::MetaDataInfo. It
      keeps this object alive while it is held.
      """
      #  reads the data member QStringList
      #      QScxmlInternal::GeneratedTableData::MetaDataInfo::stateNames
      address = self.uglySide.call(
          'ritual_get_14QScxmlInternal18GeneratedTableData12MetaDataInfo10s'
          'tateNames',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stateNames.SET
    def _setStateNames(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QScxmlInternal::GeneratedTableData::MetaDataInfo::stateNames'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('stateNames', value, QStringList)
      #  writes the data member QStringList
      #      QScxmlInternal::GeneratedTableData::MetaDataInfo::stateNames
      self.uglySide.call(
          'ritual_set_14QScxmlInternal18GeneratedTableData12MetaDataInfo10s'
          'tateNames',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MetaDataInfo:
      """
      Gives a new QScxmlInternal::GeneratedTableData::MetaDataInfo made by
      Qt's copy constructor: a C++
      QScxmlInternal::GeneratedTableData::MetaDataInfo of its own, which
      Python owns, holding what this one holds.
      """
      return GeneratedTableData.MetaDataInfo(self)

    def __deepcopy__(self, memo: dict) -> MetaDataInfo:
      """As '__copy__': C++ copies a QScxmlInternal::GeneratedTableData::MetaDataInfo whole."""
      return GeneratedTableData.MetaDataInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlInternal::GeneratedTableData::MetaDataInfo::MetaDataInfo()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata-metadatainfo.html
      """
      #  QScxmlInternal::GeneratedTableData::MetaDataInfo::MetaDataInfo()
      self._noteCreation(
          GeneratedTableData.MetaDataInfo, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN14QScxmlInternal18GeneratedTableData12MetaDataInfoC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: GeneratedTableData.MetaDataInfo) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlInternal::GeneratedTableData::MetaDataInfo::MetaDataInfo(const
      QScxmlInternal::GeneratedTableData::MetaDataInfo &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata-metadatainfo.html

      Parameters
      ----------

      other : GeneratedTableData.MetaDataInfo
        Passed on as a value: Qt reads the C++
        QScxmlInternal::GeneratedTableData::MetaDataInfo, which stays
        Python's own.
      """
      #  QScxmlInternal::GeneratedTableData::MetaDataInfo::MetaDataInfo(const
      #      QScxmlInternal::GeneratedTableData::MetaDataInfo &other)
      self._noteCreation(
          GeneratedTableData.MetaDataInfo, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN14QScxmlInternal18GeneratedTableData12MetaDataInfoC'
              '1ERKS1_',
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
  @overload(object)
  def toString(stateMachineTable: object) -> str:
    """
    Calls Qt's 'QString QScxmlInternal::GeneratedTableData::toString(const
    int *stateMachineTable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html#toString

    Parameters
    ----------

    stateMachineTable : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlInternal::GeneratedTableData::toString(const int
    #      *stateMachineTable)
    stateMachineTable = CuteMixin._memoryOf(
        stateMachineTable, ctypes.c_int, False)
    return Rituals.callFrom(
        'QtScxml',
        'ritual_ZN14QScxmlInternal18GeneratedTableData8toStringEPKi',
        stateMachineTable[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlInternal::GeneratedTableData'

  #  A C++ QScxmlInternal::GeneratedTableData Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlInternal_GeneratedTableData'

  #  Qt's '~QScxmlInternal::GeneratedTableData()'. Naming it makes this a
  #  value class: Python owns every C++ QScxmlInternal::GeneratedTableData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN14QScxmlInternal18GeneratedTableDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlInternal::GeneratedTableData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  theStateMachineTable = Field()
  theStrings = Field()
  theInstructions = Field()
  theEvaluators = Field()
  theAssignments = Field()
  theForeaches = Field()
  theDataNameIds = Field()
  theInitialSetup = Field()
  theName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @theStateMachineTable.GET
  def _getTheStateMachineTable(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<qint32>
    QScxmlInternal::GeneratedTableData::theStateMachineTable' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QScxmlInternal::GeneratedTableData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<qint32>
    #      QScxmlInternal::GeneratedTableData::theStateMachineTable
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData20theStateMachineTa'
        'ble',
    )
    return QList[int]._cuteInside(address, self)

  @theStrings.GET
  def _getTheStrings(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QScxmlInternal::GeneratedTableData::theStrings' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScxmlInternal::GeneratedTableData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList
    #      QScxmlInternal::GeneratedTableData::theStrings
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData10theStrings',
    )
    return QStringList._cuteInside(address, self)

  @theInstructions.GET
  def _getTheInstructions(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<qint32>
    QScxmlInternal::GeneratedTableData::theInstructions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScxmlInternal::GeneratedTableData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<qint32>
    #      QScxmlInternal::GeneratedTableData::theInstructions
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData15theInstructions',
    )
    return QList[int]._cuteInside(address, self)

  @theEvaluators.GET
  def _getTheEvaluators(
      self,
  ) -> QList[QScxmlExecutableContent.EvaluatorInfo]:
    """
    Reads Qt's data member 'QList<QScxmlExecutableContent::EvaluatorInfo>
    QScxmlInternal::GeneratedTableData::theEvaluators' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScxmlInternal::GeneratedTableData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QScxmlExecutableContent::EvaluatorInfo>
    #      QScxmlInternal::GeneratedTableData::theEvaluators
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData13theEvaluators',
    )
    return QList[QScxmlExecutableContent.EvaluatorInfo]._cuteInside(address, self)

  @theAssignments.GET
  def _getTheAssignments(
      self,
  ) -> QList[QScxmlExecutableContent.AssignmentInfo]:
    """
    Reads Qt's data member 'QList<QScxmlExecutableContent::AssignmentInfo>
    QScxmlInternal::GeneratedTableData::theAssignments' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScxmlInternal::GeneratedTableData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QScxmlExecutableContent::AssignmentInfo>
    #      QScxmlInternal::GeneratedTableData::theAssignments
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData14theAssignments',
    )
    return QList[QScxmlExecutableContent.AssignmentInfo]._cuteInside(address, self)

  @theForeaches.GET
  def _getTheForeaches(self) -> QList[QScxmlExecutableContent.ForeachInfo]:
    """
    Reads Qt's data member 'QList<QScxmlExecutableContent::ForeachInfo>
    QScxmlInternal::GeneratedTableData::theForeaches' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QScxmlInternal::GeneratedTableData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QScxmlExecutableContent::ForeachInfo>
    #      QScxmlInternal::GeneratedTableData::theForeaches
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData12theForeaches',
    )
    return QList[QScxmlExecutableContent.ForeachInfo]._cuteInside(address, self)

  @theDataNameIds.GET
  def _getTheDataNameIds(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<QScxmlExecutableContent::StringId>
    QScxmlInternal::GeneratedTableData::theDataNameIds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QScxmlInternal::GeneratedTableData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QScxmlExecutableContent::StringId>
    #      QScxmlInternal::GeneratedTableData::theDataNameIds
    address = self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData14theDataNameIds',
    )
    return QList[int]._cuteInside(address, self)

  @theInitialSetup.GET
  def _getTheInitialSetup(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::ContainerId
    QScxmlInternal::GeneratedTableData::theInitialSetup'.
    """
    #  reads the data member QScxmlExecutableContent::ContainerId
    #      QScxmlInternal::GeneratedTableData::theInitialSetup
    return self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData15theInitialSetup',
    )

  @theName.GET
  def _getTheName(self) -> int:
    """
    Reads Qt's data member 'int QScxmlInternal::GeneratedTableData::theName'.
    """
    #  reads the data member int QScxmlInternal::GeneratedTableData::theName
    return self.uglySide.call(
        'ritual_get_14QScxmlInternal18GeneratedTableData7theName',
    )

  @overload(int)
  def string(self, id: int) -> str:
    """
    Calls Qt's 'QString
    QScxmlInternal::GeneratedTableData::string(QScxmlExecutableContent::
    StringId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html#string

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlInternal::GeneratedTableData::string(
    #      QScxmlExecutableContent::StringId id) const
    return self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData6stringEi', id,
    )

  @overload(int)
  def evaluatorInfo(
      self,
      evaluatorId: int,
  ) -> QScxmlExecutableContent.EvaluatorInfo:
    """
    Calls Qt's 'QScxmlExecutableContent::EvaluatorInfo
    QScxmlInternal::GeneratedTableData::evaluatorInfo(
    QScxmlExecutableContent::EvaluatorId evaluatorId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html

    Parameters
    ----------

    evaluatorId : int
      Passed on as it is.

    Returns
    -------

    QScxmlExecutableContent.EvaluatorInfo
      A new cute QScxmlExecutableContent::EvaluatorInfo around the copy Qt
      gave back. Python owns it.
    """
    #  QScxmlExecutableContent::EvaluatorInfo
    #      QScxmlInternal::GeneratedTableData::evaluatorInfo(
    #      QScxmlExecutableContent::EvaluatorId evaluatorId) const
    address = self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData13evaluatorInfoEi',
        evaluatorId,
    )
    return QScxmlExecutableContent.EvaluatorInfo._cuteOwning(address)

  @overload(int)
  def assignmentInfo(
      self,
      assignmentId: int,
  ) -> QScxmlExecutableContent.AssignmentInfo:
    """
    Calls Qt's 'QScxmlExecutableContent::AssignmentInfo
    QScxmlInternal::GeneratedTableData::assignmentInfo(
    QScxmlExecutableContent::EvaluatorId assignmentId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html

    Parameters
    ----------

    assignmentId : int
      Passed on as it is.

    Returns
    -------

    QScxmlExecutableContent.AssignmentInfo
      A new cute QScxmlExecutableContent::AssignmentInfo around the copy Qt
      gave back. Python owns it.
    """
    #  QScxmlExecutableContent::AssignmentInfo
    #      QScxmlInternal::GeneratedTableData::assignmentInfo(
    #      QScxmlExecutableContent::EvaluatorId assignmentId) const
    address = self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData14assignmentInfoEi',
        assignmentId,
    )
    return QScxmlExecutableContent.AssignmentInfo._cuteOwning(address)

  @overload(int)
  def foreachInfo(
      self,
      foreachId: int,
  ) -> QScxmlExecutableContent.ForeachInfo:
    """
    Calls Qt's 'QScxmlExecutableContent::ForeachInfo
    QScxmlInternal::GeneratedTableData::foreachInfo(
    QScxmlExecutableContent::EvaluatorId foreachId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html#foreachInfo

    Parameters
    ----------

    foreachId : int
      Passed on as it is.

    Returns
    -------

    QScxmlExecutableContent.ForeachInfo
      A new cute QScxmlExecutableContent::ForeachInfo around the copy Qt gave
      back. Python owns it.
    """
    #  QScxmlExecutableContent::ForeachInfo
    #      QScxmlInternal::GeneratedTableData::foreachInfo(
    #      QScxmlExecutableContent::EvaluatorId foreachId) const
    address = self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData11foreachInfoEi',
        foreachId,
    )
    return QScxmlExecutableContent.ForeachInfo._cuteOwning(address)

  def initialSetup(self) -> int:
    """
    Calls Qt's 'QScxmlExecutableContent::ContainerId
    QScxmlInternal::GeneratedTableData::initialSetup() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html
    """
    #  QScxmlExecutableContent::ContainerId
    #      QScxmlInternal::GeneratedTableData::initialSetup() const
    return self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData12initialSetupEv',
    )

  def name(self) -> str:
    """
    Calls Qt's 'QString QScxmlInternal::GeneratedTableData::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlInternal::GeneratedTableData::name() const
    return self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData4nameEv',
    )

  def stateMachineTable(self) -> Optional[int]:
    """
    Calls Qt's 'const qint32
    *QScxmlInternal::GeneratedTableData::stateMachineTable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const qint32 *', as a number; None when Qt
      gave back no address.
    """
    #  const qint32 *QScxmlInternal::GeneratedTableData::stateMachineTable()
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QScxmlInternal18GeneratedTableData17stateMachineTableE'
        'v',
    )

  @overload(int)
  def serviceFactory(
      self,
      id: int,
  ) -> Optional[QScxmlInvokableServiceFactory]:
    """
    Calls Qt's 'QScxmlInvokableServiceFactory
    *QScxmlInternal::GeneratedTableData::serviceFactory(int id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[QScxmlInvokableServiceFactory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlInvokableServiceFactory
    #      *QScxmlInternal::GeneratedTableData::serviceFactory(int id) const
    ritual = (
        'ritual_ZNK14QScxmlInternal18GeneratedTableData14serviceFactoryEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QScxmlInternal18GeneratedTableData14serviceFacto'
          'ryEi')
    address = self.uglySide.call(ritual, id)
    from . import QScxmlInvokableServiceFactory
    return QScxmlInvokableServiceFactory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @theStateMachineTable.SET
  def _setTheStateMachineTable(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<qint32>
    QScxmlInternal::GeneratedTableData::theStateMachineTable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('theStateMachineTable', value, QList[int])
    #  writes the data member QList<qint32>
    #      QScxmlInternal::GeneratedTableData::theStateMachineTable
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData20theStateMachineTa'
        'ble',
        self._valueOf(value),
    )

  @theStrings.SET
  def _setTheStrings(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QScxmlInternal::GeneratedTableData::theStrings'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('theStrings', value, QStringList)
    #  writes the data member QStringList
    #      QScxmlInternal::GeneratedTableData::theStrings
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData10theStrings',
        self._valueOf(value),
    )

  @theInstructions.SET
  def _setTheInstructions(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<qint32>
    QScxmlInternal::GeneratedTableData::theInstructions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('theInstructions', value, QList[int])
    #  writes the data member QList<qint32>
    #      QScxmlInternal::GeneratedTableData::theInstructions
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData15theInstructions',
        self._valueOf(value),
    )

  @theEvaluators.SET
  def _setTheEvaluators(
      self,
      value: QList[QScxmlExecutableContent.EvaluatorInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QScxmlExecutableContent::EvaluatorInfo>
    QScxmlInternal::GeneratedTableData::theEvaluators'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QScxmlExecutableContent.EvaluatorInfo](value)
    if not isinstance(value, QList[QScxmlExecutableContent.EvaluatorInfo]):
      raise TypeException(
          'theEvaluators', value, QList[QScxmlExecutableContent.EvaluatorInfo])
    #  writes the data member QList<QScxmlExecutableContent::EvaluatorInfo>
    #      QScxmlInternal::GeneratedTableData::theEvaluators
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData13theEvaluators',
        self._valueOf(value),
    )

  @theAssignments.SET
  def _setTheAssignments(
      self,
      value: QList[QScxmlExecutableContent.AssignmentInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QScxmlExecutableContent::AssignmentInfo>
    QScxmlInternal::GeneratedTableData::theAssignments'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QScxmlExecutableContent.AssignmentInfo](value)
    if not isinstance(value, QList[QScxmlExecutableContent.AssignmentInfo]):
      raise TypeException(
          'theAssignments', value, QList[QScxmlExecutableContent.AssignmentInfo])
    #  writes the data member QList<QScxmlExecutableContent::AssignmentInfo>
    #      QScxmlInternal::GeneratedTableData::theAssignments
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData14theAssignments',
        self._valueOf(value),
    )

  @theForeaches.SET
  def _setTheForeaches(
      self,
      value: QList[QScxmlExecutableContent.ForeachInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QScxmlExecutableContent::ForeachInfo>
    QScxmlInternal::GeneratedTableData::theForeaches'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QScxmlExecutableContent.ForeachInfo](value)
    if not isinstance(value, QList[QScxmlExecutableContent.ForeachInfo]):
      raise TypeException(
          'theForeaches', value, QList[QScxmlExecutableContent.ForeachInfo])
    #  writes the data member QList<QScxmlExecutableContent::ForeachInfo>
    #      QScxmlInternal::GeneratedTableData::theForeaches
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData12theForeaches',
        self._valueOf(value),
    )

  @theDataNameIds.SET
  def _setTheDataNameIds(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<QScxmlExecutableContent::StringId>
    QScxmlInternal::GeneratedTableData::theDataNameIds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('theDataNameIds', value, QList[int])
    #  writes the data member QList<QScxmlExecutableContent::StringId>
    #      QScxmlInternal::GeneratedTableData::theDataNameIds
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData14theDataNameIds',
        self._valueOf(value),
    )

  @theInitialSetup.SET
  def _setTheInitialSetup(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::ContainerId
    QScxmlInternal::GeneratedTableData::theInitialSetup'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('theInitialSetup', value, int)
    #  writes the data member QScxmlExecutableContent::ContainerId
    #      QScxmlInternal::GeneratedTableData::theInitialSetup
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData15theInitialSetup',
        value,
    )

  @theName.SET
  def _setTheName(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QScxmlInternal::GeneratedTableData::theName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('theName', value, int)
    #  writes the data member int QScxmlInternal::GeneratedTableData::theName
    self.uglySide.call(
        'ritual_set_14QScxmlInternal18GeneratedTableData7theName', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GeneratedTableData:
    """
    Gives a new QScxmlInternal::GeneratedTableData made by Qt's copy
    constructor: a C++ QScxmlInternal::GeneratedTableData of its own, which
    Python owns, holding what this one holds.
    """
    return GeneratedTableData(self)

  def __deepcopy__(self, memo: dict) -> GeneratedTableData:
    """As '__copy__': C++ copies a QScxmlInternal::GeneratedTableData whole."""
    return GeneratedTableData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlInternal::GeneratedTableData::GeneratedTableData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html
    """
    #  QScxmlInternal::GeneratedTableData::GeneratedTableData()
    self._noteCreation(GeneratedTableData, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN14QScxmlInternal18GeneratedTableDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GeneratedTableData) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlInternal::GeneratedTableData::GeneratedTableData(const
    QScxmlInternal::GeneratedTableData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-generatedtabledata.html

    Parameters
    ----------

    other : GeneratedTableData
      Passed on as a value: Qt reads the C++
      QScxmlInternal::GeneratedTableData, which stays Python's own.
    """
    #  QScxmlInternal::GeneratedTableData::GeneratedTableData(const
    #      QScxmlInternal::GeneratedTableData &other)
    self._noteCreation(GeneratedTableData, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN14QScxmlInternal18GeneratedTableDataC1ERKS0_',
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
  def build(*__, **_) -> Never:
    """
    Qt's 'void
    QScxmlInternal::GeneratedTableData::build(DocumentModel::ScxmlDocument
    *doc, GeneratedTableData *table, MetaDataInfo *metaDataInfo,
    DataModelInfo *dataModelInfo, CreateFactoryId func)': takes a type Python
    has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QScxmlInternal.GeneratedTableData.build' has no cute function "
        "yet. Qt's 'void "
        "QScxmlInternal::GeneratedTableData::build(DocumentModel::ScxmlDocum"
        "ent *doc, GeneratedTableData *table, MetaDataInfo *metaDataInfo, "
        "DataModelInfo *dataModelInfo, CreateFactoryId func)': takes a type "
        "Python has no way to hand over yet.")
